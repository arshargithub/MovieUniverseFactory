"""Clear the ear cartilage under the turned cloth and finish the matte dye."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,'16349358ba5000d1436e5970e04a2879477f3ba7418bd6d9f9a7eada89170f74')
    dye=root/'results/sikh567-wrap-and-twirl/finish-dye.png'
    h.checked(dye,'7e76069cb2a336fad96e64d3b2a8c0425f47864529680745fa216f04893707aa')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=obj.data
    keys=mesh.shape_keys.key_blocks;n=175*321;s=174.82
    old=np.array([v.co[:] for v in keys[0].data[:n]]).reshape(175,321,3)
    x,y,z=old.transpose(2,0,1);px=384+s*x;py=384-s*(.999861*(z-.06)+.01666*(y+.1712))
    def ease(v):
        t=np.clip(v,0,1);return t*t*(3-2*t)
    angle=np.arctan2(x,-(y+.08));side=ease((angle-.68)/.35)*(1-ease((angle-2.0)/.5))
    ear=side*np.exp(-((py-386)/34)**2)*.111
    delta=np.zeros_like(old);delta[:,:,0]=np.sin(angle)*ear;delta[:,:,1]=-np.cos(angle)*ear
    # Preserve the brow, tucked end and contiguous first eleven vertices of its hanging panel.
    delta[:,82:93]*=ease(np.arange(175)/12)[:,None,None]
    # Give the convex temple a single turning edge instead of a shelflike corner.
    delta[:,:,0]-=.026*np.exp(-((py-302)/67)**2-((px-161)/52)**2)
    delta[0,82:93]=0.
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:n]+=delta.reshape(n,3)
        key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    arr=np.array([v.co[:] for v in strip.vertices],'f')+delta[:,:320].reshape(-1,3);strip.vertices.foreach_set('co',arr.astype('f').ravel());strip.update()
    nodes=mesh.materials[0].node_tree.nodes
    tex=next(k for k in nodes if k.type=='TEX_IMAGE' and Path(k.image.filepath).name=='worn-indigo.png')
    tex.image=bpy.data.images.load(str(dye));tex.image.pack()
    for node in nodes:
        if node.type=='BSDF_PRINCIPLED':
            node.inputs['Roughness'].default_value=.96;node.inputs['Specular IOR Level'].default_value=.035
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,lateral_ear_clearance=float(ear.max()),loose_end_root_movement=float(np.abs(delta[0,82:93]).max()))
    assert proof['loose_end_root_movement']<1e-8
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
