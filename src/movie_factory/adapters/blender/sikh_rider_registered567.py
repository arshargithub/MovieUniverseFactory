"""Apply the joint multiview garment fit, including the seam and its turned facing."""
from pathlib import Path
import json
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'0bbd4c762c1994641f5a72e2fe49fa37906068ec11fdffa45ce259776fd049e3')
    base=root/'results/sikh567-wrap-and-twirl';delta_path=base/'registered-shell.npz';dye=base/'registered-cotton.png'
    h.checked(delta_path,'db1f1cc87a1c1bccc99ac848713efe0ce5bb9ba6cab2cf9abf0117c03ef6d024')
    h.checked(dye,'7ee05c876af1cb4d750c22f787b80ffc7318591fa9791694ba714735c404c01c')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data;head=bpy.data.objects['Sikh rider head'];N=175*321
    blocks=mesh.shape_keys.key_blocks;old=np.array([v.co[:] for v in blocks[0].data[:N]]).reshape(175,321,3)[:,:320]
    grid=old+np.load(delta_path,allow_pickle=False)['delta'];skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get());moved=0
    def smooth(v):
        t=np.clip(v,0,1);return t*t*(3-2*t)
    for i,j in np.argwhere(grid[:,:,2]<1.44):
        p=grid[i,j];hit,norm,idx,dist=skin.find_nearest(Vector(p));distance=(p-np.array(hit))@np.array(norm)
        if distance<.014 and dist<.23:
            p+=np.array(norm)*(.019-distance);moved+=1
    change=grid-old;full=np.concatenate([change,change[:,:1]],axis=1)
    for key in blocks:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:N]+=full.reshape(N,3)
        arr[N:]+=((1-smooth(np.arange(1,78)/21))[:,None,None]*change[0,82:93]).reshape(-1,3);key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in blocks[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    verts=np.array([v.co[:] for v in strip.vertices])+change.reshape(-1,3);strip.vertices.foreach_set('co',verts.astype('f').ravel());strip.update()
    cap=bpy.data.objects['Pagg | folded top return'].data
    cap.vertices.foreach_set('co',np.vstack([grid[-1],grid[-1].mean(axis=0)+[0,0,.005]]).astype('f').ravel());cap.update()
    # The old facing still belonged to a much earlier lower edge. Rebuild it
    # from the current seam and the closest skin contact; retain one return.
    extra=bpy.data.objects['Pagg | returned close outer edge'];extra.hide_render=True;extra.hide_viewport=True
    lining=bpy.data.objects['Pagg | turned temple selvage'].data
    array=np.empty((9,320,3));ring=grid[0]
    for j,p in enumerate(ring):
        hit,norm,_,_=skin.find_nearest(Vector(p));anchor=np.array(hit)+.010*np.array(norm);anchor[2]+=.016
        for i in range(9):
            t=i/8;array[i,j]=(1-t)*p+t*anchor
            array[i,j,2]+=.004+.015*t-.008*np.sin(np.pi*t)
    lining.vertices.foreach_set('co',array.astype('f').ravel());lining.update()
    tex=next(k for k in mesh.materials[0].node_tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='hanging-cotton.png')
    tex.image=bpy.data.images.load(str(dye));tex.image.pack()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,multiview_fitted=True,skin_interferences_corrected=moved,seated_facing_max_root_error=float(np.linalg.norm(array[0]-ring,axis=1).max()))
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
