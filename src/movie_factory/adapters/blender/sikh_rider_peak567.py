"""Fit the upper folds to the measured crest in depth, and clear the real shoulder."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'dae9db28f9879379de128ff8d2781c4477e085be59d71a979e484a01598d3e49')
    guide=root/'results/sikh567-wrap-and-twirl/traced-crest-volume.npz';h.checked(guide,'e2b15ecc9fa6cfa8fc6c9aa32e8b1074fef4485fdbc11e654bd74883704ae94d')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data;keys=mesh.shape_keys.key_blocks;N=175*321
    src=np.array([v.co[:] for v in keys[0].data]);old=src[:N].reshape(175,321,3)[:,:320];delta=np.load(guide,allow_pickle=False)['delta']
    grid=old+delta;full=np.concatenate([delta,delta[:,:1]],axis=1)
    cam=np.array(json.loads((root/'.runtime/factory-native/sikh552-rider-face-turban-c270-crestfall567-left/frames.json').read_text())['frames'][0]['camera_matrix'])
    eye=cam[:3,2];ray=Vector(-eye);skin=BVHTree.FromObject(bpy.data.objects['Sikh rider head'],bpy.context.evaluated_depsgraph_get())
    tail=src[N:].reshape(77,11,3).copy();spans=np.zeros(77)
    for i in range(16,77):
        for p in tail[i]:
            hit=skin.ray_cast(Vector(p+5*eye),ray,9)[0]
            if hit is not None:spans[i]=max(spans[i],(np.array(hit)-p)@eye+.025)
    for _ in range(18):
        a=np.pad(spans,1,mode='edge');spans=np.maximum.reduce([spans,a[:-2]-.009,a[2:]-.009])
    tail+=spans[:,None,None]*eye
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:N]+=full.reshape(N,3)
        if key==keys[0] or np.max(abs(arr[N:]-src[N:]))<.0001:arr[N:]=tail.reshape(-1,3)
        key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data;aa=np.array([v.co[:] for v in strip.vertices]).reshape(175,320,3)
    aa+=delta;strip.vertices.foreach_set('co',aa.astype('f').ravel());strip.update()
    cap=bpy.data.objects['Pagg | folded top return'].data
    cap.vertices.foreach_set('co',np.vstack([grid[-1],grid[-1].mean(axis=0)+[0,0,.003]]).astype('f').ravel());cap.update()
    np.savez_compressed(out/'worn-surface.npz',grid=grid.astype('f'),released=tail.astype('f'))
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,upper_volume_from_two_outlines=True,maximum_shoulder_depth_correction=float(spans.max()))
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
