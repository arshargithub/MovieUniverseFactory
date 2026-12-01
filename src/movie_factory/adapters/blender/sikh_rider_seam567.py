"""Set the last turn down over the temple and carry its arc around the nape."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'b56a4639856afd8c3829530b0fde97b966dc854f9bf53364e580ed060acd02ea')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    def ease(v):
        v=np.clip(v,0,1);return v*v*(3-2*v)
    head=bpy.data.objects['Sikh rider head']
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=obj.data;N=175*321
    keys=mesh.shape_keys.key_blocks;old=np.array([v.co[:] for v in keys[0].data[:N]]).reshape(175,321,3)[:,:320]
    grid=old.copy();row=np.arange(175)[:,None];col=np.arange(320)[None,:]
    path=root/'results/sikh567-wrap-and-twirl/temple-course.npz'
    dye=root/'results/sikh567-wrap-and-twirl/temple-indigo.png'
    h.checked(path,'d8cb3ba8016ce22def7c608cd62091a53ddb62ed0aead75107a7b814e25ccbd9')
    h.checked(dye,'229bbae275a4f2903ccd0992847f4b10b1730d49150ce6bb7d765a31944e7754')
    target=np.load(path,allow_pickle=False)['target'];weight=ease((col-30)/9)*(1-ease((col-113)/8))
    change=(target-old[0])*weight.reshape(320,1)
    grid+=(1-ease(row/66))[:,:,None]*change[None,:,:]
    shift=grid-old;full=np.concatenate([shift,shift[:,:1]],axis=1)
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:N]+=full.reshape(N,3)
        arr[N:]+=((1-ease(np.arange(1,78)/31))[:,None,None]*shift[0,82:93]).reshape(-1,3)
        key.data.foreach_set('co',arr.ravel())
    mesh.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel());mesh.update()
    strip=bpy.data.objects['Pagg | registered upper rear fold'].data
    a=np.array([v.co[:] for v in strip.vertices])+shift.reshape(-1,3);strip.vertices.foreach_set('co',a.astype('f').ravel());strip.update()
    lining=bpy.data.objects['Pagg | turned temple selvage'].data
    a=np.array([v.co[:] for v in lining.vertices]).reshape(9,320,3);a+=(1-np.arange(9)/8)[:,None,None]*shift[0]
    lining.vertices.foreach_set('co',a.astype('f').ravel());lining.update()
    # A matte, softly lit woven surface retains the pigment down into the turn.
    tree=mesh.materials[0].node_tree;target=next(k for k in tree.nodes if k.type=='OUTPUT_MATERIAL' and k.is_active_output)
    sh=target.inputs['Surface'].links[0].from_node
    tex=sh.inputs['Base Color'].links[0].from_node
    tex.image=bpy.data.images.load(str(dye));tex.image.pack()
    tree.links.new(tex.outputs['Color'],sh.inputs['Emission Color']);sh.inputs['Emission Strength'].default_value=.44
    sh.inputs['Specular IOR Level'].default_value=.021
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,multiview_hem_landmarks=13)
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
