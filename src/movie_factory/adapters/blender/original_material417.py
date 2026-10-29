"""Closed original-coat visibility control; no geometry/material/normal authoring."""
from pathlib import Path
import hashlib,json
import numpy as np
SOURCE=('.runtime/factory-native/sikh373-motion-c80-contact/scene.blend','204eea24a877219a30c7405bba178ddcff9655c30036d0c5ab218b603fc0fb44')

def validate(e):
 if not isinstance(e,dict) or e!={'kind':'mounted_original_material417','target':'horse'}:raise ValueError('MATERIAL417_FIELDS')

def run(bpy,out,e):
 validate(e);root=Path(__file__).resolve().parents[4];source=root/SOURCE[0]
 if Path(bpy.data.filepath).resolve()!=source.resolve() or hashlib.sha256(source.read_bytes()).hexdigest()!=SOURCE[1]:raise ValueError('MATERIAL417_SOURCE')
 h=bpy.data.objects['horse'];rig=bpy.data.objects['horse.rig'];mesh=h.data
 if len(mesh.vertices)!=22514 or h.get('anatomy386_clay'):raise ValueError('MATERIAL417_NOT_ORIGINAL_COAT')
 def coordinates():return np.array([[v.co[:] for v in k.data] for k in mesh.shape_keys.key_blocks],np.float32)
 def matrices():return np.array([h.matrix_world[:],rig.matrix_world[:]]+[p.matrix[:] for p in rig.pose.bones],np.float32)
 def normals():return np.array([n.vector[:] for n in mesh.corner_normals],np.float32)
 def evaluated():
  ev=h.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ev.to_mesh()
  try:
   a=np.empty(len(m.vertices)*3,np.float32);m.vertices.foreach_get('co',a);return a.reshape(-1,3)
  finally:ev.to_mesh_clear()
 def values():return [k.value for k in mesh.shape_keys.key_blocks]
 def slots():return ([m.name if m else None for m in mesh.materials],[p.material_index for p in mesh.polygons])
 posed=evaluated();key_values=values();before=coordinates();state=matrices();normal=normals();materials=slots();custom=bool(mesh.has_custom_normals);mods=[(m.name,m.type,m.show_viewport,m.show_render) for m in h.modifiers];hidden=[]
 for ob in bpy.data.objects:
  if ob!=h and ob.type in {'MESH','CURVE','CURVES','POINTCLOUD','VOLUME'} and not ob.hide_render:ob.hide_render=True;hidden.append(ob.name)
 bpy.context.view_layer.update()
 if not np.array_equal(posed,evaluated()) or key_values!=values() or not np.array_equal(before,coordinates()) or not np.array_equal(state,matrices()) or not np.array_equal(normal,normals()) or materials!=slots() or custom!=bool(mesh.has_custom_normals) or mods!=[(m.name,m.type,m.show_viewport,m.show_render) for m in h.modifiers]:raise ValueError('MATERIAL417_SOURCE_DRIFT')
 report=dict(scope='Originalcoat/native-normal visibility control only; no anatomy/finish/AV approval.',original_geometry_rig_material_slots_indices_normals_modifiers_preserved=True,custom_normals=custom,evaluated_vertex_count=len(posed),hidden_other_objects=len(hidden),materials=materials[0],normal_policy='original unchanged',field_mode=h.get('manual412','no field'))
 (out/'original-material417.json').write_text(json.dumps(report,indent=2)+'\n');return report
