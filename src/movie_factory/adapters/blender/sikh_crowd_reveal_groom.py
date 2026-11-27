"""Grow the swept moustache from the registered philtrum and tuck its ends into the cheeks."""
import numpy as np


def stroke(sign, root, v, tuft):
    # Coordinates measured on the same man's source painting. Some roots
    # finish early inside the wing; the longest hairs leave a fine lower tip.
    t=root
    x0=447.5+sign*(.40+3.55*t)
    y0=712.5+.7*t+tuft*.44
    width=(1.0-v)*.48
    x=x0+sign*((3.7+2.0*t)*v+.7*np.sin(np.pi*v)+tuft*width)
    y=y0+(.45+1.35*t)*v+(3.9+2.75*t)*v**1.8
    return x,y


def apply(bpy,scene):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    from .sikh_crowd_volumetric_head import attach
    from .sikh_crowd_physical_face import uniform
    frame=scene.frame_current
    scene.frame_set(458)
    face=scene.objects['Lit guard face 8']
    beard=scene.objects['Guard 8 registered dimensional portrait']
    mount=face.parent
    first=scene.objects['Guard 8 swept moustache from upper lip']
    first.hide_render=True
    shell=next(x for x in scene.objects['FOOT WARRIOR 8'].children_recursive if x.name.startswith('Fitted head, jaw and tied turban'))
    eye=shell.matrix_world@Vector((0,-.094,.023))
    aim=shell.matrix_world.to_3x3()@Vector((0,-1,0));aim.z=0
    origin=eye+aim.normalized()*1.55+Vector((0,0,.02))
    rot=(eye+Vector((0,0,-.115))-origin).to_track_quat('-Z','Y').to_matrix()
    inverse=mount.matrix_world.inverted()
    viewlocal=inverse@origin
    def uv(world):
        q=rot.transposed()@(world-origin)
        return np.array([q.x/-q.z,q.y/-q.z])
    eyes=sorted((o for o in mount.children if o.name.startswith('Guard sclera')),key=lambda o:o.location.x)
    p0,p1=[uv(mount.matrix_world@o.location) for o in eyes]
    mid=(p0+p1)*.5;size=(p1[0]-p0[0])/18
    def ray(x,y):
        aim=rot@Vector((mid[0]+(x-447)*size,mid[1]-(y-702)*size,-1))
        return (inverse.to_3x3()@aim).normalized()
    def tree(ob):
        mat=inverse@ob.matrix_world
        return BVHTree.FromPolygons([mat@v.co for v in ob.data.vertices],[tuple(p.vertices) for p in ob.data.polygons])
    trees=(tree(face),tree(beard))
    hair=bpy.data.curves.new('Swept whiskers seated at the philtrum 8','CURVE')
    hair.dimensions='3D';hair.bevel_depth=.00068;hair.bevel_resolution=1
    for j,val in enumerate((.010,.017,.024,.034)):
        hair.materials.append(uniform(bpy,f'Guard eight rooted moustache {j}',(val,val*.78,val*.63),.96,.05))
    rng=np.random.default_rng(89412)
    for sign in (-1,1):
        for k in range(730):
            root=rng.uniform();tuft=rng.normal(0,.7)
            end=rng.uniform(.67,1.15)
            pts=[]
            for v in np.linspace(0,end,8):
                x,y=stroke(sign,root,v,tuft)
                d=ray(x,y)
                hits=[t.ray_cast(viewlocal,d)[0] for t in trees]
                hits=[pt for pt in hits if pt is not None]
                if not hits:break
                surface=min(hits,key=lambda p:(p-viewlocal).length_squared)
                pts.append(surface-d*(.0008+.0016*np.sin(np.pi*v/end)))
            if len(pts)!=8:continue
            sp=hair.splines.new('POLY');sp.points.add(7);sp.material_index=int(rng.choice(4,p=(.45,.38,.14,.03)))
            for j,pt in enumerate(pts):
                fraction=j/7
                sp.points[j].co=(*pt,1)
                sp.points[j].radius=(.65+.24*np.sin(np.pi*fraction))*(1-.85*fraction**1.55)
    if len(hair.splines)<1050:raise ValueError('Whiskers insufficiently supported')
    attach(bpy,scene,mount,'Guard 8 rooted tapered moustache',hair)
    # Blend broad painted facial planes only onto the underlying surface of
    # this man. Keep the actual lit skin, groom, eyes and strong torch side.
    img=next(n.image for n in beard.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE' and n.image and tuple(n.image.size)==(941,1671))
    pixels=np.empty(941*1671*4,dtype='f');img.pixels.foreach_get(pixels);pixels=pixels.reshape(1671,941,4)[::-1,:,:3]
    def colour_surface(ob,is_skin):
        me=ob.data
        if me.users>1:ob.data=me=me.copy()
        colour=me.color_attributes.new(name='Low frequency registered face',type='FLOAT_COLOR',domain='POINT')
        mask=me.attributes.new(name='Portrait front coverage',type='FLOAT',domain='POINT')
        colour=me.color_attributes['Low frequency registered face']
        mask=me.attributes['Portrait front coverage']
        pts=np.array([v.co[:] for v in me.vertices])
        mat=np.array(ob.matrix_world)
        # Use smoothly varying painted colour in the direction of the actual
        # face at the proof pose. The values travel with the native vertices.
        vworld=pts@mat[:3,:3].T+mat[:3,3]
        vc=(vworld-np.array(origin))@np.array(rot)
        uv=vc[:,:2]/-vc[:,2,None]
        x=447+(uv[:,0]-mid[0])/size;y=702-(uv[:,1]-mid[1])/size
        xx=np.clip(x.astype(int),428,465);yy=np.clip(y.astype(int),690,740)
        dx=(x-np.floor(x))[:,None];dy=(y-np.floor(y))[:,None]
        col=(pixels[yy,xx]*(1-dx)+pixels[yy,xx+1]*dx)*(1-dy)+(pixels[yy+1,xx]*(1-dx)+pixels[yy+1,xx+1]*dx)*dy
        norms=np.array([v.normal[:] for v in me.vertices])@np.linalg.inv(mat[:3,:3])
        norms/=np.maximum(1e-9,np.linalg.norm(norms,axis=1,keepdims=True))
        to_eye=np.array(origin)-vworld;to_eye/=np.linalg.norm(to_eye,axis=1,keepdims=True)
        facing=np.clip(((norms*to_eye).sum(axis=1)-.02)/.6,0,1)
        alpha=facing*np.clip((19-abs(x-447))/3,0,1)*np.clip((y-693)/4,0,1)*np.clip((744-y)/4,0,1)
        if is_skin:
            alpha*=np.clip((np.minimum(abs(x-438),abs(x-456))+abs(y-702)*1.6-2.8)/4,0,1)
        # Retain directional lighting and real surface detail; mix a softer
        # fill from the corresponding pigment in the design into deep shadows.
        colour.data.foreach_set('color',np.column_stack((np.clip(col*1.32,0,1),np.ones(len(col)))).astype('f').ravel())
        mask.data.foreach_set('value',(alpha*(.44 if is_skin else .53)).astype('f'))
        for i,material in enumerate(list(me.materials)):
            if not material or not material.use_nodes:continue
            mat=material.copy();me.materials[i]=mat
            nt=mat.node_tree;out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output)
            dest=out.inputs['Surface']
            gate=dest.links[0].from_node
            if not is_skin:
                if gate.type!='MIX_SHADER' or gate.inputs[1].links[0].from_node.type!='BSDF_TRANSPARENT':
                    raise ValueError('Expected the physical beard coverage gate')
                dest=gate.inputs[2]
            old=dest.links[0].from_socket
            c=nt.nodes.new('ShaderNodeAttribute');c.attribute_name=colour.name
            m=nt.nodes.new('ShaderNodeAttribute');m.attribute_name=mask.name
            emission=nt.nodes.new('ShaderNodeEmission')
            nt.links.new(c.outputs['Color'],emission.inputs['Color'])
            mix=nt.nodes.new('ShaderNodeMixShader')
            nt.links.new(m.outputs['Fac'],mix.inputs[0]);nt.links.new(old,mix.inputs[1]);nt.links.new(emission.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],dest)
        return int(np.count_nonzero(alpha>.15))
    visible=[colour_surface(face,True),colour_surface(beard,False)]
    scene.frame_set(frame)
    return dict(actor=8,rooted_whiskers=len(hair.splines),painted_surface_vertices=visible)
