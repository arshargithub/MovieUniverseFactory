"""Install the fitted whole crown while preserving the cloth released at the shoulder."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'60c7974092a55fd5fefb1788f7f5370dac9b6ed4f3bac4bec932794b153bf50f')
    guide=root/'results/sikh567-wrap-and-twirl/new-crest-volume.npz';h.checked(guide,'0e896afcd8f3338fc8b4f84e438d74f2e1db162492a4955c348b6cd02b96e6a6')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    mesh=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'].data;keys=mesh.shape_keys.key_blocks;N=175*321
    src=np.array([v.co[:] for v in keys[0].data]);old=src[:N].reshape(175,321,3)[:,:320]
    grid=np.load(guide,allow_pickle=False)['grid']
    shift=grid-old
    full=np.concatenate([shift,shift[:,:1]],axis=1)
    tail=src[N:].reshape(77,11,3).copy()
    atlas=root/'results/sikh567-wrap-and-twirl/volume-indigo.png'
    h.checked(atlas,'35cf8fe5ff322b6de98f6e9b95d8e3cd61e15a5c9b98e5f7e4825b78b80a7472')
    material=mesh.materials[0]
    nodes=[node for node in material.node_tree.nodes if node.type=='TEX_IMAGE' and node.image and 'visible-warp' in (node.image.name+node.image.filepath)]
    if len(nodes)!=1:raise ValueError('EXPECTED_ONE_EXISTING_COTTON_IMAGE')
    dye=bpy.data.images.load(str(atlas),check_existing=False);dye.colorspace_settings.name='sRGB';dye.pack();nodes[0].image=dye
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:N]+=full.reshape(N,3)
        if key==keys[0] or np.max(abs(arr[N:]-src[N:]))<.0001:arr[N:]=tail.reshape(-1,3)
        key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data;aa=np.array([v.co[:] for v in strip.vertices]).reshape(175,320,3)
    aa+=shift
    tuck=np.clip((np.arange(175)-78)/38,0,1)[:,None,None]
    inward=grid-np.array([0,-.1,.65])
    inward/=np.maximum(.01,np.linalg.norm(inward,axis=2,keepdims=True))
    aa=aa*(1-tuck)+(grid-.015*inward)*tuck
    strip.vertices.foreach_set('co',aa.astype('f').ravel());strip.update()
    cap=bpy.data.objects['Pagg | folded top return'].data
    cap.vertices.foreach_set('co',np.vstack([grid[-1],grid[-1].mean(axis=0)+[0,0,.003]]).astype('f').ravel());cap.update()
    np.savez_compressed(out/'worn-surface.npz',grid=grid.astype('f'),released=tail.astype('f'))
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,upper_volume_from_two_outlines=True,reconstructed_upper_stations=True,preserved_released_shoulder=True)
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
