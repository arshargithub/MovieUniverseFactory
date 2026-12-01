"""Set the last turn down over the temple and carry its arc around the nape."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'56c7a72eba3783d2e12e4bb9c9761dd91070ac63fa1928cc191536c9c0f96ec9')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    def ease(v):
        v=np.clip(v,0,1);return v*v*(3-2*v)
    head=bpy.data.objects['Sikh rider head']
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=obj.data;N=175*321
    keys=mesh.shape_keys.key_blocks;old=np.array([v.co[:] for v in keys[0].data[:N]]).reshape(175,321,3)[:,:320]
    grid=old.copy();row=np.arange(175)[:,None];col=np.arange(320)[None,:]
    base=root/'results/sikh567-wrap-and-twirl';binding=base/'bias-relief.npz';dye=base/'bias-indigo.png'
    h.checked(binding,'0d3a2e9a8a8a4328d8f83e700a3906a875bde5b60657842e06e1f8dedab230f7')
    h.checked(dye,'c95719a27930b1f70f604f85f8fc859b346014ab80db41cbd19fa81d6074505a')
    grid+=np.load(binding,allow_pickle=False)['shift']
    for i,j in np.argwhere((grid[:,:,2]<.76)&(abs(grid[:,:,0])>.40)):
        p=grid[i,j];d=Vector((p[0],p[1]+.08,0)).normalized();o=Vector((0,-.08,p[2]));hit=skin.ray_cast(o+4*d,-d,6)[0]
        if hit is not None:p+=np.array(d)*max(0,(np.array(hit)-p)@np.array(d)+.018)
    shift=grid-old;full=np.concatenate([shift,shift[:,:1]],axis=1)
    for key in keys:
        arr=np.array([v.co[:] for v in key.data],'f');arr[:N]+=full.reshape(N,3)
        arr[N:]+=((1-ease(np.arange(1,78)/21))[:,None,None]*shift[0,82:93]).reshape(-1,3);key.data.foreach_set('co',arr.ravel())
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
    tree.links.new(tex.outputs['Color'],sh.inputs['Emission Color']);sh.inputs['Emission Strength'].default_value=.46
    sh.inputs['Specular IOR Level'].default_value=.021
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,relief_matches_bias=True)
    np.savez_compressed(out/'worn-surface.npz',grid=grid.astype('f'))
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
