"""Set the last turn down over the temple and carry its arc around the nape."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent,'8ae5af851fb94aa9d58f14a628552e1662b882e507e7ab1bac40155c84ea46fb')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    def ease(v):
        v=np.clip(v,0,1);return v*v*(3-2*v)
    head=bpy.data.objects['Sikh rider head']
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    obj=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end'];mesh=obj.data;N=175*321
    keys=mesh.shape_keys.key_blocks;old=np.array([v.co[:] for v in keys[0].data[:N]]).reshape(175,321,3)[:,:320]
    grid=old.copy();row=np.arange(175)[:,None];col=np.arange(320)[None,:]
    # Spread the tiny corrugations at the silhouette into broad cloth planes.
    # The crossed winding and forward crest are preserved in the upper rows.
    weight=(1-ease(row/108))*ease((np.abs(np.arctan2(old[:,:,0],-(old[:,:,1]+.08)))-.72)/.50)
    for _ in range(34):
        pad=np.pad(grid,((1,1),(0,0),(0,0)),mode='edge')
        blur=(np.roll(grid,1,axis=1)+np.roll(grid,-1,axis=1)+pad[:-2]+pad[2:])*.25
        grid+=.86*weight[:,:,None]*(blur-grid)
    # Sweep the square lower side into a course descending behind the ear.
    l=np.exp(-((col-71)/23)**2);r=np.exp(-((col-228)/18)**2)
    hem=1-ease(row/57)
    grid[:,:,2]+=hem*(.069*l-.078*r)
    grid[:,:,0]+=hem*(-.017*l+.073*r)
    grid[:,:,1]-=hem*(.038*l+.074*r)
    # Seat the bottom of the side winding onto the outer surface of the ear.
    # Use an outside-in ray, including where a deep crease defeats nearest-point tests.
    for i,j in np.argwhere((weight>.04)&(row<67)):
        p=grid[i,j];d=Vector((p[0],p[1]+.08,0.)).normalized()
        o=Vector((0,-.08,p[2]))+3*d
        hit=skin.ray_cast(o,-d,5)[0]
        if hit is None:continue
        delta=(np.array(hit)-p)@np.array(d)+.019
        if delta>0:grid[i,j]+=np.array(d)*min(delta,.22)*weight[i,j]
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
    tree.links.new(tex.outputs['Color'],sh.inputs['Emission Color']);sh.inputs['Emission Strength'].default_value=.54
    sh.inputs['Specular IOR Level'].default_value=.021
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(parent=parent.parent.name,temple_curve_fitted=True)
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
