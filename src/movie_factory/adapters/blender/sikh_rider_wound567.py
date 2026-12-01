"""Fit the standing crown to the registered front and lay supported rear courses."""
from pathlib import Path
import json
import numpy as np

PANELS=('Pagg | long upper rear lap','Pagg | opposite diagonal rear lap')
CROWN='Pagg | continuous wrapped cloth and tucked end'
PIECES=('Pagg | folded top return','Pagg | laid outer turn with folded selvage','Pagg | undercrossing rear turn')

def ease(v):
    t=np.clip(v,0.,1.)
    return t*t*(3.-2.*t)

def displace(coords, guide):
    scale=174.82
    dx=scale*(coords[:,0]+.000445)
    dy=384-guide['origin'][1]-scale*(.01666*(coords[:,1]+.1712)+.999861*(coords[:,2]-.06))
    radius=np.maximum(.001,np.hypot(dx,dy))
    theta=np.degrees(np.arctan2(dx,-dy))
    old=np.interp(theta,guide['angles'],guide['native'])
    new=np.interp(theta,guide['angles'],guide['target'])
    influence=ease((radius/old-.50)/.47)*(1-ease((abs(theta)-93)/27))
    shift=(new-old)*influence/scale
    return np.column_stack([shift*dx/radius,np.zeros(len(coords)),-shift*dy/radius/.999861])

def set_vertices(mesh,xyz):
    mesh.vertices.foreach_set('co',np.asarray(xyz,dtype='f').ravel())
    mesh.update()

def finish(out,root,control,h,proof):
    import bpy
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']

def lay_panel(crown,tree,grid,i,root):
    import bpy
    from mathutils import Vector
    org=np.array([0.,-.08,.57]);n,m=301,25
    verts=[];faces=[];uvs=[]
    u=np.linspace(0,1,m);phi=np.linspace(-np.pi,np.pi,n)
    for theta in phi:
        center=(.69+.38*np.cos(theta)-.23*np.sin(theta)) if i==0 else (.98+.14*np.cos(theta)+.18*np.sin(theta))
        half_width=.22 if i==0 else .17
        lat=center+(u-.5)*half_width*2
        directions=np.column_stack([np.sin(theta)*np.cos(lat),-np.cos(theta)*np.cos(lat),np.sin(lat)])
        dist=[]
        for v in directions:
            hit=tree.ray_cast(Vector(org+v*4),Vector(-v),4.45)[0]
            if hit is None:
                raise ValueError('Missing support for the wrapped rear course')
            dist.append(np.dot(np.array(hit)-org,v))
        rad=np.array(dist)
        flank=ease((abs(theta)-.43)/.72)
        if i==1: flank*=.78
        # A taut face with an asymmetric leading hem. The opposite edge and
        # the ends taper under the support. No exposed transverse cut edge.
        profile=(.015+.074*u+.015*np.exp(-((u-.89)/.068)**2))*ease(u/.12)*(1-ease((u-.89)/.11))
        inset=.025*(1-ease(u/.16))+.025*ease((u-.92)/.08)
        depth=rad+flank*profile-inset-(1-flank)*.045
        verts.extend((org+depth[:,None]*directions).tolist())
    for j in range(n-1):
        for k in range(m-1):
            a=j*m+k;face=(a,a+m,a+m+1,a+1)
            faces.append(face)
            for v in face:
                row,col=divmod(v,m)
                uvs.append((col/(m-1),row/(n-1)))
    mesh=bpy.data.meshes.new(PANELS[i]);mesh.from_pydata(verts,[],faces);mesh.update()
    mesh.polygons.foreach_set('use_smooth',np.ones(len(faces),dtype=bool))
    uv=mesh.uv_layers.new(name='Fold and warp direction');uv.data.foreach_set('uv',np.array(uvs,dtype='f').ravel())
    mat=bpy.data.materials.new(PANELS[i]+' indigo broadcloth');mat.use_nodes=True
    nodes=mat.node_tree.nodes;bs=nodes.get('Principled BSDF')
    bs.inputs['Roughness'].default_value=.95;bs.inputs['Specular IOR Level'].default_value=.035
    tex=nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(root/'results/sikh565-crown/laid-indigo.png'),check_existing=True);tex.image.pack()
    mat.node_tree.links.new(tex.outputs[0],bs.inputs['Base Color']);mesh.materials.append(mat)
    obj=bpy.data.objects.new(PANELS[i],mesh);bpy.context.scene.collection.objects.link(obj);obj.parent=crown
    return obj

def build(out,root,parent,control,h):
    import bpy
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'72a1606a2ad10fa5f11dd2ae5b4c0f235e6ff87ca5496d548bf4233a25a1c407')
    f=root/'results/sikh567-wrap-and-twirl/frontal-fit.npz'
    h.checked(f,'6208f242d04dc932eecb505e973935486a6f6e0b9b5e6892e4f4112e9029033d')
    h.checked(root/'results/sikh565-crown/laid-indigo.png','a579059cff0a631e496ecc181623f6abfb0dbc32f10e70cac13ae7663669d8d2')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    crown=bpy.data.objects[CROWN];keys=crown.data.shape_keys.key_blocks;n=175*321
    grid=np.array([v.co[:] for v in keys[0].data[:n]]);guide=np.load(f,allow_pickle=False)
    delta=displace(grid,guide)*ease(np.repeat(np.arange(175),321)[:,None]/18)
    for key in keys:
        xyz=np.array([v.co[:] for v in key.data],dtype='f')
        xyz[:n]+=delta;key.data.foreach_set('co',xyz.ravel())
    set_vertices(crown.data,[v.co[:] for v in keys[0].data])
    for name in PIECES:
        mesh=bpy.data.objects[name].data
        xyz=np.array([v.co[:] for v in mesh.vertices]);set_vertices(mesh,xyz+displace(xyz,guide))
    grid+=delta
    tree=BVHTree.FromPolygons(grid.tolist(),[tuple(p.vertices) for p in crown.data.polygons[:174*320]])
    added=[lay_panel(crown,tree,grid,i,root) for i in range(2)]
    matte=bpy.data.materials.new('Diagnostic | matte blue cotton');matte.use_nodes=True
    bs=matte.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(.085,.12,.205,1);bs.inputs['Roughness'].default_value=.94
    # Keep all packed production materials alive in the scene for the next
    # admitted render. The uniform shader tests the folds without painted grain.
    for obj in [crown,*[bpy.data.objects[name] for name in PIECES],*added]:
        originals=[mat.name for mat in obj.data.materials]
        obj['mf567_materials']=json.dumps(originals)
        for j,name in enumerate(originals):
            bpy.data.materials[name].use_fake_user=True;obj.data.materials[j]=matte
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(parent=parent.parent.name,flat_colour_diagnostic=True,front_fit_max=float(np.max(np.linalg.norm(delta,axis=1))),new_rear_courses=list(PANELS),forehead_seam_displacement=float(np.abs(delta[:321]).max()))
    return finish(out,root,control,h,proof)
