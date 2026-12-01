"""Export the exact fitted crown, rim and skin for a registered multiview fit."""
import json
from pathlib import Path
import numpy as np

def build(out,root,parent,control,h):
    import bpy
    h.checked(parent,'ed8b71dc1429b108cb005d75dd0ef7bfe81a045f33731d84721fc3d266051b5b')
    bpy.ops.wm.open_mainfile(filepath=str(parent),load_ui=False,use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:raise ValueError('UNTRUSTED_DRIVER')
    graph=bpy.context.evaluated_depsgraph_get()
    head=bpy.data.objects['Sikh rider head'];crown=bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    evaluated=head.evaluated_get(graph);body=evaluated.to_mesh();body.calc_loop_triangles()
    m=np.array(head.matrix_world);skin=np.array([v.co[:] for v in body.vertices])@m[:3,:3].T+m[:3,3]
    faces=np.array([f.vertices[:] for f in body.loop_triangles]);evaluated.to_mesh_clear()
    old=np.array([v.co[:] for v in crown.data.shape_keys.key_blocks[0].data]);cm=np.array(crown.matrix_world)
    grid=old[:175*321].reshape(175,321,3);grid=grid@cm[:3,:3].T+cm[:3,3]
    lap=bpy.data.objects['Pagg | registered upper rear fold']
    other=[dict(name=o.name,material=[v.name if v else '' for v in o.data.materials]) for o in bpy.context.scene.objects if not o.hide_render and (o.name.startswith(('Pagg','Crown lining','Forehead undercloth')))]
    np.savez_compressed(out/'fit-readback.npz',skin=skin.astype('f'),faces=faces.astype('i'),grid=grid.astype('f'),crown_transform=cm,lap=np.array([v.co[:] for v in lap.data.vertices],'f'))
    proof=json.loads((parent.parent/'patch-evidence.json').read_text());proof.update(readback_parent=parent.parent.name,visible_wrap_objects=other)
    h.report(out,'patch-evidence.json',proof);h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
