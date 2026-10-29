"""Closed original-horse chronological inspection; no authoring or caller paths."""
import hashlib,json
from pathlib import Path
import numpy as np
SOURCE=('.runtime/factory-native/sikh373-motion-c80-contact/scene.blend','204eea24a877219a30c7405bba178ddcff9655c30036d0c5ab218b603fc0fb44')

def validate(e):
 if not isinstance(e,dict) or set(e)!={'kind','target'} or e!={'kind':'mounted_forward412_inspect','target':'horse'}:raise ValueError('FORWARD412_FIELDS')

def inspect(bpy,out,e):
 validate(e);root=Path(__file__).resolve().parents[4];source=root/SOURCE[0]
 if Path(bpy.data.filepath).resolve()!=source.resolve() or hashlib.sha256(source.read_bytes()).hexdigest()!=SOURCE[1]:raise ValueError('FORWARD412_SOURCE')
 horse=bpy.data.objects['horse'];rig=bpy.data.objects['horse.rig'];scene=bpy.context.scene
 if len(horse.data.vertices)!=22514:raise ValueError('FORWARD412_TOPOLOGY')
 if any(horse.get(k) for k in ['cache376','weights386','bind_preserve386','articulation387','support386']):raise ValueError('FORWARD412_NOT_ORIGINAL')
 saved=(scene.frame_current,scene.frame_subframe);mods=[(m,m.show_viewport) for m in horse.modifiers if m.type=='SUBSURF'];keys=horse.data.shape_keys.key_blocks
 shapes=np.array([[v.co[:] for v in k.data] for k in keys],np.float32);raw=np.array([v.co[:] for v in horse.data.vertices],np.float32);groups=[g.name for g in horse.vertex_groups];weights=np.zeros((22514,len(groups)),np.float32)
 for v in horse.data.vertices:
  for g in v.groups:weights[v.index,g.group]=g.weight
 edges=np.array([tuple(x.vertices) for x in horse.data.edges],np.int32);horse.data.calc_loop_triangles();triangles=np.array([tuple(t.vertices) for t in horse.data.loop_triangles],np.int32)
 times=np.arange(276,367.01,.5);cages=[];matrices=[];worlds=[];values=[];bones=list(rig.pose.bones)
 try:
  for m,_ in mods:m.show_viewport=False
  for t in times:
   scene.frame_set(int(t),subframe=float(t%1));bpy.context.view_layer.update();ev=horse.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=ev.to_mesh()
   try:
    if len(mesh.vertices)!=22514:raise ValueError('FORWARD412_INDEX_DRIFT')
    co=np.empty(22514*3,np.float32);mesh.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    if not np.isfinite(co).all():raise ValueError('FORWARD412_NONFINITE')
    cages.append(co.copy())
   finally:ev.to_mesh_clear()
   matrices.append(np.array([p.matrix[:] for p in bones],np.float32));worlds.append(np.array(horse.matrix_world,np.float32));values.append([float(k.value) for k in keys])
 finally:
  for m,v in mods:m.show_viewport=v
  scene.frame_set(saved[0],subframe=saved[1]);bpy.context.view_layer.update()
 if not np.array_equal(shapes,np.array([[v.co[:] for v in k.data] for k in keys],np.float32)):raise ValueError('FORWARD412_SOURCE_DRIFT')
 dest=out/'forward412.npz';np.savez_compressed(dest,times=times,posed=np.asarray(cages),pose_matrices=np.asarray(matrices),horse_world=np.asarray(worlds),shape_values=np.asarray(values),shape_names=np.array([k.name for k in keys]),bone_names=np.array([p.name for p in bones]),weights=weights,group_names=np.array(groups),raw=raw,basis=shapes[0],shapes=shapes,edges=edges,triangles=triangles)
 report=dict(scope='Read-only chronological source qualification, no repaired model/pose/appearance/AV pass.',source=dict(path=SOURCE[0],sha256=SOURCE[1]),frames=[276,367],half_frame_samples=len(times),vertices=22514,source_shapes_restored=True,modifier_order=[dict(name=m.name,type=m.type) for m in horse.modifiers],data=dict(path=str(dest),sha256=hashlib.sha256(dest.read_bytes()).hexdigest()))
 (out/'forward412.json').write_text(json.dumps(report,indent=2)+'\n');return report
