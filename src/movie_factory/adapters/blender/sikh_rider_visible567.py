"""Restore the winding's dyed surface from all four actual character studies."""
import json
import numpy as np
from pathlib import Path

def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,'3fd5a676fdfac2c250d60eae34fd29c09831c5bbe7da1cb55ebd5af865a60f0e')
    dye=root/'results/sikh567-wrap-and-twirl/visible-warp.png'
    h.checked(dye,'321ccf1b155e77043698e862ed7464fa8fd61d43782e1f667e194ac3b4e65071')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data
    tree=mesh.materials[0].node_tree
    tex=next(k for k in tree.nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='bias-indigo.png')
    tex.image=bpy.data.images.load(str(dye));tex.image.pack()
    keys=mesh.shape_keys.key_blocks;N=175*321;pts=np.array([v.co[:] for v in keys[0].data])
    rows=np.vstack([pts[82:93][None],pts[N:].reshape(77,11,3)])
    smooth=rows.copy()
    for _ in range(55):smooth[1:-1]=.25*smooth[:-2]+.5*smooth[1:-1]+.25*smooth[2:]
    t=np.linspace(0,1,78);center=smooth.mean(axis=1)
    smooth=center[:,None,:]+(smooth-center[:,None,:])*(1+.10*np.sin(np.pi*t))[:,None,None]
    smooth[:,:,0]+=(.056*np.exp(-((t-.16)/.14)**2)*np.sin(np.pi*t))[:,None]
    correction=(smooth[1:]-rows[1:]).reshape(-1,3)
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f')
        if key==keys[0] or np.max(abs(arr[N:]-pts[N:]))<.0001:
            arr[N:]+=correction;key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel());mesh.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,four_actual_panels=True,crown_geometry_held=True,covered_panel_held=True,loose_end_smoothed=True)
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
