"""Identify which rendered cloth surface owns the apparent kink, and test the extra lap."""
import json
import numpy as np


def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,'304af8034581556c0d78cc73dd58d3c0fa6f17cfb1684d26407c15c9a3c74345')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:
        raise ValueError('UNTRUSTED_DRIVER')
    scene=bpy.context.scene;scene.frame_set(310)
    deps=bpy.context.evaluated_depsgraph_get();parts={};labels=[]
    for obj in sorted(scene.objects,key=lambda o:o.name):
        if obj.hide_render or obj.type!='MESH' or (not obj.name.startswith('Pagg |') and obj.name!='Sikh rider head'):
            continue
        evaluated=obj.evaluated_get(deps);mesh=evaluated.to_mesh()
        mesh.calc_loop_triangles();index=len(labels);labels.append(obj.name)
        points=np.array([v.co[:] for v in mesh.vertices],dtype=float)
        matrix=np.array(evaluated.matrix_world)
        parts[f'p{index}']=(points@matrix[:3,:3].T+matrix[:3,3]).astype('f')
        parts[f'f{index}']=np.array([t.vertices[:] for t in mesh.loop_triangles],'i')
        evaluated.to_mesh_clear()
    parts['labels']=np.array(labels)
    np.savez_compressed(out/'visible-surfaces.npz',**parts)
    lap=bpy.data.objects['Pagg | registered upper rear fold']
    assert not lap.hide_render
    lap.hide_render=True;lap.hide_viewport=True
    bpy.context.view_layer.update()
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof['visibility_control']={'single_hidden_object':lap.name,'pre_control_owners':labels}
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
