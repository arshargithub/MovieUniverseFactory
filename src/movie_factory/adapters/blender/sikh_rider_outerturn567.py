"""Build the lower turn, its fitted return and its nape arc as one garment boundary."""
from pathlib import Path
import json
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'9ad3f641dbf13ecf1ab9f311ae37122a938f22b63699359b0bc6b312c4fa37f4')
    p=root/'results/sikh567-wrap-and-twirl/nape.npz';h.checked(p,'6ad929b8466d04b8ac693586ebfdffd424bea36650d9b0e5a02c9e8969eb063d')
    guide=np.load(p,allow_pickle=False)
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    head=bpy.data.objects['Sikh rider head'];obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=obj.data
    blocks=mesh.shape_keys.key_blocks;s=174.82;n=175*321
    old=np.array([v.co[:] for v in blocks[0].data[:n]]).reshape(175,321,3);grid=old.copy()
    def ease(v):
        t=np.clip(v,0,1);return t*t*(3-2*t)
    x,y,z=grid.transpose(2,0,1);aa=abs(np.arctan2(x,-(y+.08)));row=np.arange(175)[:,None]
    py=384-s*(.999861*(z-.06)+.01666*(y+.1712))
    # The lower back follows the nape, with the ends of the course climbing
    # towards the sides. The separate facing is seated afterwards on this same edge.
    rear_weight=ease((aa[0]-1.5)/1.01)
    x0,y0,z0=grid[0].T;projected_y=384-s*(.999861*(z0-.06)-.01666*(y0+.1712))
    desired=np.interp(384-s*x0,guide['x'],guide['y'])
    dz=np.clip((projected_y-desired)/s,-.28,.39)*rear_weight
    grid[:,:,2]+=(1-ease(row/70))*dz
    # Subdivide the folded outer plane by distance to its long oblique selvage.
    # Its relief tapers at the crest and continues to the sideburn and ear.
    hx=384+s*(.848048*(-abs(x)+.000445)-.529919*(y+.1712))
    dist=hx-(512-.75*(py-68));weight=ease((aa-.54)/.46)*(1-ease((aa-2.48)/.55))*ease((py-56)/47)*(1-ease((py-438)/45))
    fold=weight*(.040*np.exp(-((dist-6)/17)**2)-.065*np.exp(-((dist+8)/8.5)**2))
    radial=grid-np.array([0,-.08,.65]);radial/=np.maximum(.0001,np.linalg.norm(radial,axis=2,keepdims=True))
    grid+=fold[:,:,None]*radial
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    def contact(point):
        ray=Vector((float(point[0]),float(point[1]),0)).normalized()
        hit=skin.ray_cast(Vector((0,0,float(point[2])))+ray*3,-ray,5)[0]
        return (np.array(hit[:2])@np.array(ray[:2]) if hit is not None else None),np.array(ray[:2])
    before=[];after=[]
    # Gradually lose roll thickness at the hem. A local outward-only clearance
    # test cannot close a recess between the skin and an already overhanging wrap.
    reach=(1-ease(row/43))*ease((aa-.57)/.53)*ease((py-269)/86)
    for i,j in np.argwhere(reach>.001):
        pt=grid[i,j];sk,d=contact(pt)
        if sk is None:continue
        r=pt[:2]@d;gap=r-sk;allowed=.024+.13*ease(i/42)
        if i==0:before.append(gap)
        pt[:2]+=d*np.clip(allowed-gap,-.26,.14)*reach[i,j]
        if i==0:after.append(pt[:2]@d-sk)
    move=grid-old
    for key in blocks:
        a=np.array([v.co[:] for v in key.data],'f');a[:n]+=move.reshape(n,3)
        a[n:]+=((1-ease(np.arange(1,78)/22))[:,None,None]*move[0,82:93]).reshape(-1,3)
        key.data.foreach_set('co',a.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in blocks[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    a=np.array([v.co[:] for v in strip.vertices])+move[:,:320].reshape(-1,3);strip.vertices.foreach_set('co',a.astype('f').ravel());strip.update()
    # Fold a facing from the current course back to the actual skin. Use the
    # same warp UV at its outer seam so it cannot read as a separate dark brim.
    verts=[];polys=[];uvs=[]
    for i in range(10):
        t=i/9
        for j,edge in enumerate(grid[0,:320]):
            a=edge.copy();a[2]+=.008+.055*t-.022*np.sin(np.pi*t)
            sk,d=contact(a);r=edge[:2]@d
            dest=sk+.012 if sk is not None else r-.03
            a[:2]=d*(r-.004+(dest-r)*ease(t));verts.append(a)
            if i==9:continue
            k=(j+1)%320;polys.append((i*320+j,i*320+k,(i+1)*320+k,(i+1)*320+j))
            uvs.extend(((.8*j/320,.010+.017*t),(.8*(j+1)/320,.010+.017*t),(.8*(j+1)/320,.012+.017*t),(.8*j/320,.012+.017*t)))
    face=bpy.data.meshes.new('Joined inner turn of indigo cloth');face.from_pydata(verts,[],polys);face.update()
    face.materials.append(mesh.materials[0]);face.polygons.foreach_set('use_smooth',np.ones(len(polys),bool))
    face.uv_layers.new(name='Returned warp').data.foreach_set('uv',np.array(uvs,'f').ravel())
    facing=bpy.data.objects.new('Pagg | returned close outer edge',face);bpy.context.scene.collection.objects.link(facing);facing.parent=obj
    # The current colour comes from the bound indigo cotton atlas. Remove old
    # additive studio fill from this garment; let the actual fold normals light it.
    tree=mesh.materials[0].node_tree
    tex=next(k for k in tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='hanging-cotton.png')
    sh=tree.nodes.new('ShaderNodeBsdfPrincipled');sh.inputs['Roughness'].default_value=.91;sh.inputs['Specular IOR Level'].default_value=.065
    tree.links.new(tex.outputs['Color'],sh.inputs['Base Color'])
    target=next(node for node in tree.nodes if node.type=='OUTPUT_MATERIAL' and node.is_active_output)
    tree.links.new(sh.outputs[0],target.inputs['Surface'])
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,hem_median_gap_before=float(np.median(before)),hem_median_gap_after=float(np.median(after)),new_facing_quads=len(polys),nape_shift_range=[float(dz.min()),float(dz.max())])
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
