"""Replace the upper beard edge with skin-rooted follicles on the retained rider."""
from hashlib import sha256
import json
from math import atan2, cos, hypot, pi, sin
from random import Random

SOURCE = '.runtime/factory-native/sikh552-rider-face-turban-c19-jaw-dress/scene.blend'
C19 = '001865229f18ea796a869d866eb4ad4f3a2a057db4c71e3e51d7dcf1c481f586'
CROWN = 'Pagg | continuous wrapped cloth and tucked end'
BASE = 'Beard | cheek, jaw and moustache growth'


def smooth(x):
    x = min(1., max(0., x))
    return x*x*(3.-2.*x)


def cheek_line(angle):
    f = min(1., max(0., (angle-.45)/1.07))
    return -.49+.54*f**1.20+.018*sin(angle*13)


def roots(bpy, skin, beard, vector, bvh):
    rng = Random(55321)
    # Fade the old solid cap where individual follicles need to meet skin.
    mesh = beard.data
    coverage = mesh.attributes.new('Cheek coverage', 'FLOAT', 'POINT')
    for v, value in zip(mesh.vertices, coverage.data):
        x,y,z = v.co
        a = abs(atan2(x,-y))
        side = smooth((a-.30)/.28)*smooth((2.-a)/.25)
        weight = smooth((cheek_line(a)-.085-z)/.21)
        value.value = 1.-side*(1.-weight)
    tree = mesh.materials[0].node_tree
    attr = tree.nodes.new('ShaderNodeAttribute')
    attr.attribute_name = coverage.name
    alpha = tree.nodes.get('Principled BSDF').inputs['Alpha']
    base = alpha.links[0].from_socket
    mult = tree.nodes.new('ShaderNodeMath')
    mult.operation = 'MULTIPLY'
    tree.links.new(base, mult.inputs[0])
    tree.links.new(attr.outputs['Fac'], mult.inputs[1])
    tree.links.new(mult.outputs[0], alpha)

    old = bpy.data.objects['Beard | loose curl ends'].data
    for spline in old.splines:
        x,y,z,_ = spline.points[0].co
        a = abs(atan2(x,-y))
        if .36 < a < 1.82 and z>cheek_line(a)-.24:
            for pt in spline.points:
                pt.radius *= .24
    coat = bvh.FromObject(beard,bpy.context.evaluated_depsgraph_get())
    hair = bpy.data.curves.new('Cheek follicles flowing into jaw', 'CURVE')
    hair.dimensions='3D'
    hair.bevel_depth=.0021
    hair.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | follicle-rooted cheek growth',hair)
    bpy.context.scene.collection.objects.link(obj)
    obj.parent=beard
    for m in old.materials:hair.materials.append(m)
    roots_checked=0
    for side in (-1,1):
        for _ in range(135):
            center=rng.uniform(.45,1.64)
            top=cheek_line(center)+rng.gauss(0,.034) - .14*rng.random()
            amp=rng.uniform(.008,.036)
            phase=rng.uniform(-pi,pi)
            flow=rng.uniform(.035,.145)
            length=rng.uniform(.17,.38)
            for _ in range(18):
                a0=center+rng.gauss(0,.023)
                z0=top+rng.gauss(0,.034)
                length_i=length*rng.uniform(.80,1.2)
                points=[]
                for j in range(13):
                    t=j/12
                    a=side*(a0-flow*t+amp*(sin(phase+6*t)-sin(phase))*t)
                    z=z0-length_i*t
                    d=vector((sin(a),-cos(a),0))
                    origin=vector((0,0,z))+d*3
                    contact=skin.ray_cast(origin,-d,5)[0]
                    if contact is None:break
                    outer=coat.ray_cast(origin,-d,5)[0]
                    gain=max(0.,outer.dot(d)-contact.dot(d)) if outer is not None else 0.
                    points.append(contact+d*(.0015+(.007+gain)*smooth(t*1.25)))
                if len(points)!=13:continue
                sp=hair.splines.new('POLY')
                sp.points.add(12)
                sp.material_index=rng.choices((0,1,2),(.63,.34,.03))[0]
                for j,(p,co) in enumerate(zip(sp.points,points)):
                    t=j/12
                    p.co=(*co,1)
                    p.radius=(.28+.73*sin(pi*.78*min(1,t*2.2)))*(1-.91*t**3)
                roots_checked+=1
    if roots_checked<4000:raise ValueError('INSUFFICIENT_FOLLICLES')
    return dict(rooted_fibres=roots_checked)


def inspect_tail(crown, np):
    # Test actual edge incidence. Coincident vertices would not satisfy this.
    edges=set()
    for p in crown.data.polygons:
        ids=list(p.vertices)
        for i,u in enumerate(ids):
            v=ids[(i+1)%len(ids)]
            if (u<56175)!=(v<56175):
                edges.add((min(u,v),max(u,v)))
    first=321*175
    anchors=sorted({u for u,v in edges})
    if len(anchors)!=11 or len(edges)!=11:raise ValueError('DETACHED_TAIL')
    frames={}
    for key in crown.data.shape_keys.key_blocks:
        coords=np.empty(3*len(key.data),np.float32)
        key.data.foreach_get('co',coords)
        p=coords.reshape(-1,3)
        tail=p[first:].reshape(77,11,3)
        centres=np.vstack((p[anchors].mean(0),tail.mean(1)))
        frames[key.name]=dict(length_along_center=float(np.linalg.norm(np.diff(centres,axis=0),axis=1).sum()),
            crown_and_tail_sha256=sha256(coords.tobytes()).hexdigest(),
            root=p[anchors].mean(0).tolist(),mid=tail[38].mean(0).tolist(),tip=tail[-1].mean(0).tolist(),
            span_at_mid=float(np.linalg.norm(tail[38,-1]-tail[38,0])))
    return dict(shared_root=anchors,rows=77,columns=11,states=frames)


def clearance(bpy, crown, objects, vector, bvh, np,require_clear=True):
    surfaces=[bvh.FromObject(o,bpy.context.evaluated_depsgraph_get()) for o in objects]
    cover=crown.data.shape_keys.key_blocks['Cover tucked above left ear']
    panel=np.array([p.co[:] for p in list(cover.data)[321*175:]]).reshape(77,11,3)
    low=10.
    for j in range(12,65):
        for k in range(10):
            for t,u in ((.25,.25),(.5,.5),(.75,.75),(.25,.75),(.75,.25)):
                p=(1-t)*((1-u)*panel[j,k]+u*panel[j,k+1])+t*((1-u)*panel[j+1,k]+u*panel[j+1,k+1])
                x,y,z=p
                r=hypot(x,y)
                d=vector((x/r,y/r,0))
                origin=vector((0,0,z))+d*3
                for surface in surfaces:
                    hit=surface.ray_cast(origin,-d,5)[0]
                    if hit is not None and r-hit.dot(d)<low:
                        low=r-hit.dot(d);worst=(objects[surfaces.index(surface)].name,j,k,tuple(p),tuple(hit))
    if require_clear and low<.012:raise ValueError('GROOM_INSIDE_COVER:'+str((low,worst)))
    return low


def build(out,root,parent,control,h,phase):
    import bpy,numpy as np
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    if phase=='rooted_cheek_and_jaw_guides':
        if parent!=(root/SOURCE).resolve(strict=True):raise ValueError('GROOM_PARENT')
        h.checked(parent,C19)
    elif phase=='irregular_wavy_lower_locks':
        expected=root/'.runtime/factory-native/sikh552-rider-face-turban-c21-cheek-dress/scene.blend'
        if parent!=expected.resolve(strict=True):raise ValueError('LOCKS_PARENT')
        h.checked(parent,'447a5175f08148379295378e8f2d23dfca4cd41746884a123954493aaa1c15eb')
    else:raise ValueError('UNADMITTED_GROOM_PHASE')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('GROOM_DRIVER')
    head=bpy.data.objects['Sikh rider head']
    beard=bpy.data.objects[BASE]
    crown=bpy.data.objects[CROWN]
    before=inspect_tail(crown,np)
    if phase=='rooted_cheek_and_jaw_guides':
        info=roots(bpy,BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get()),beard,Vector,BVHTree)
    else:
        info=lower_locks(bpy,beard,root,h,np)
    bpy.context.view_layer.update()
    if inspect_tail(crown,np)!=before:raise ValueError('CLOTH_CHANGED_DURING_GROOM')
    visible=[o for o in bpy.context.scene.objects if (o==head or o.name.startswith(('Beard |','Moustache |'))) and not o.hide_render]
    safe=clearance(bpy,crown,visible,Vector,BVHTree,np)
    previous=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof={k:previous[k] for k in ('section','terminal','probe','plane_y')}
    proof.update(info,phase=phase,tail=before,central_hair_clearance=safe,registered_samples=2650)
    h.report(out,'patch-evidence.json',proof)
    h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root))
    h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']


def lower_locks(bpy,beard,root,h,np):
    """Let overlapping curls, rather than the dense interior shell, own the hem."""
    from mathutils import Vector
    atlas=root/'.runtime/art-direction/sikh552-head/guides/jaw-locks.png'
    h.checked(atlas,'cc03bb9bb5e4cca6b0f15bafa891be24275fa4221a62746d796c0ca2e743c55d')
    grid=np.array([v.co[:] for v in beard.data.vertices]).reshape(175,321,3)
    def interior(x,y,z):
        t=smooth((-.87-z)/.81)
        return x*(1.-.16*t),y+.092*t,z+.245*t
    for v in beard.data.vertices:v.co=interior(*v.co)
    beard.data.update()
    for name in ('Beard | loose curl ends','Beard | layered jaw locks'):
        for strand in bpy.data.objects[name].data.splines:
            for p in strand.points:
                x,y,z,w=p.co
                p.co=(*interior(x,y,z),w)

    rng=Random(55322)
    verts=[];faces=[];uvs=[]
    def group(a,z0,z1,width,sway,phase,drift,curl,lift,tile):
        tangent=Vector((cos(a),sin(a)))
        d=Vector((sin(a),-cos(a),0))
        column=round(160+a*160/pi)
        meridian=grid[30:130,column,:]
        meridian=meridian[np.argsort(meridian[:,2])]
        if not meridian[0,2] <= z0 <= meridian[-1,2]:return False
        offset=len(verts)
        for j in range(25):
            t=j/24
            z=z0+(z1-z0)*t
            # The jaw is far forward of the head axis. A radial ray misses
            # valid lateral roots. Read the actual pre-inset surface meridian.
            cx=float(np.interp(z,meridian[:,2],meridian[:,0]))
            cy=float(np.interp(z,meridian[:,2],meridian[:,1]))
            end_drop=max(0.,meridian[0,2]-z)
            center=Vector((cx*(1.-.22*end_drop),cy+.11*end_drop))
            body=smooth(t*3)
            wave=sway*(sin(phase+curl*t)-sin(phase))*body + drift*t
            rad=-.014+.033*sin(pi*t)+lift*sin(pi*t*.83)*body
            # Midrib and flanks bend together but each lock turns through the light.
            twist=.48*sin(phase+5*t)+.3*sin(2*phase+2*t)
            for u in (0.,.25,.5,.75,1.):
                lateral=(u-.5)*width*(1-.26*t)
                r=rad+lateral*sin(twist)+.024*sin(pi*u)*sin(pi*t)
                p=center+d.xy*r+tangent*(wave+lateral*cos(twist))
                verts.append((p.x,p.y,z))
                uvs.append(((tile+u)/8,1-t))
            if j:
                for n in range(4):
                    b=offset+(j-1)*5+n
                    faces.append((b,b+1,b+6,b+5))
        return True
    count=0
    for level,total in enumerate((73,63,55)):
        for i in range(total):
            a=-2.01+4.02*(i+rng.uniform(-.35,.35))/total
            # Adjacent locks belong to the same flow, with irregular breaks at tips.
            basin=sin(6.7*a+.3)+.52*sin(15.2*a+1.7)
            z0=rng.uniform(-1.24,-1.08) if level==0 else rng.uniform(-1.08,-.90)
            if level==0:
                z1=-1.84+.29*(abs(a)/1.92)**2+.069*basin+rng.uniform(-.06,.047)
            else:
                z1=z0-rng.uniform(.32,.62)
            angle=1.85*sin(2.8*a)+.8*basin+rng.uniform(-.6,.6)
            count+=group(a,z0,z1,rng.uniform(.127,.228),rng.uniform(.050,.11),angle,
                        rng.uniform(-.063,.063),rng.uniform(5.,8.),rng.uniform(.018,.082),rng.randrange(8))
    if count<155:raise ValueError('INSUFFICIENT_CONNECTED_LOWER_GROOM')
    mesh=bpy.data.meshes.new('Rooted wavy hair clumps')
    mesh.from_pydata(verts,[],faces);mesh.update()
    ob=bpy.data.objects.new('Beard | free wavy lower locks',mesh)
    bpy.context.scene.collection.objects.link(ob);ob.parent=beard
    uv=mesh.uv_layers.new(name='Hair coverage')
    uv.data.foreach_set('uv',np.asarray([uvs[l.vertex_index] for l in mesh.loops],np.float32).ravel())
    mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),bool))
    mat=bpy.data.materials.new('Brown-black wavy locks | fine edges')
    mat.use_nodes=True
    tr=mat.node_tree;sh=tr.nodes['Principled BSDF']
    tex=tr.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(atlas));tex.image.pack()
    tr.links.new(tex.outputs['Alpha'],sh.inputs['Alpha']);tr.links.new(tex.outputs['Color'],sh.inputs['Base Color'])
    sh.inputs['Roughness'].default_value=.70;sh.inputs['Specular IOR Level'].default_value=.17
    sh.inputs['Sheen Weight'].default_value=.09
    mesh.materials.append(mat)
    return dict(lower_wave_clumps=count,highest_new_root_z=max(p[2] for p in verts),interior_hem_retraction=.245)
