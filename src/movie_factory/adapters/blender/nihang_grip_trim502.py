"""Bounded evaluated-surface wrist trim; never original mesh/rig mutation."""
import numpy as np

def coordinates(points,wrist,direction):
 d=np.asarray(points,float)-wrist;n=np.asarray(direction,float);n=n/np.linalg.norm(n);z=d@n;r=np.linalg.norm(d-z[:,None]*n,axis=1);return z,r

def inside(points,wrist,direction,margin=0):
 z,r=coordinates(points,wrist,direction);return (z>-.052+margin)&(z<.003-margin)&(r<.032-margin)

def trim(bpy,body,wrist,direction,out=None,render_operand=False):
 from mathutils import Vector
 from mathutils.kdtree import KDTree
 from mathutils.bvhtree import BVHTree
 groups={g.index:g.name for g in body.vertex_groups}
 def sample():
  dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);mesh=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
  try:
   mesh.calc_loop_triangles();faces=[tuple(t.vertices) for t in mesh.loop_triangles];points=np.array([list(ob.matrix_world@v.co) for v in mesh.vertices]);left=np.array([sum(g.weight for g in v.groups if groups.get(g.group,'').endswith('.L') and groups.get(g.group,'').startswith(('wrist','finger','metacarpal','lowerarm')))>.01 for v in mesh.vertices]);centroids=np.array([points[list(f)].mean(0) for f in faces if not any(left[i] for i in f)])
   return points,left,centroids,faces
  finally:ob.to_mesh_clear()
 before,left,centroids,before_faces=sample();baseline=BVHTree.FromPolygons(before.tolist(),before_faces,all_triangles=True);baseline_error=max(baseline.find_nearest(Vector(p))[3] for p in centroids)
 if baseline_error>1e-5:raise ValueError('GRIP502_TRIM_INVALID_BASELINE '+str(baseline_error))
 other=np.concatenate([before[~left],centroids]);
 if inside(other,wrist,direction).any():raise ValueError('GRIP502_TRIM_OTHER_BODY_IN_VOLUME')
 bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=.032,depth=.055,location=Vector(wrist)-Vector(direction)*.0245);cut=bpy.context.object;cut.name='502 static wrist trim volume';cut.rotation_euler=Vector(direction).to_track_quat('Z','Y').to_euler();cut.display_type='WIRE';cut.hide_render=True;cut.hide_set(True)
 if render_operand:
  cut.hide_render=False;cut.hide_viewport=False;cut.hide_set(False);material=bpy.data.materials.new('502 invisible live Boolean operand');material.use_nodes=True;nodes=material.node_tree.nodes;nodes.clear();shader=nodes.new('ShaderNodeBsdfTransparent');output=nodes.new('ShaderNodeOutputMaterial');material.node_tree.links.new(shader.outputs[0],output.inputs['Surface'])
  if hasattr(material,'surface_render_method'):material.surface_render_method='DITHERED'
  cut.data.materials.append(material)
 mod=body.modifiers.new('502 exact evaluated wrist exclusion','BOOLEAN');mod.operation='DIFFERENCE';mod.solver='EXACT';mod.object=cut;mod.show_render=True;mod.show_viewport=True;bpy.context.view_layer.update();after,_,_,after_faces=sample();frozen=before[(~left)|(np.linalg.norm(before-wrist,axis=1)>.12)];tree=KDTree(len(after))
 for i,p in enumerate(after):tree.insert(Vector(p),i)
 tree.balance();vertex_error=max(tree.find(Vector(p))[2] for p in frozen);surface=BVHTree.FromPolygons(after.tolist(),after_faces,all_triangles=True);surface_error=max(surface.find_nearest(Vector(p))[3] for p in centroids);error=max(vertex_error,surface_error);violation=int(inside(after,wrist,direction,margin=.00005).sum())
 if out is not None:
  import json
  (out/'trim502-diagnostic.json').write_text(json.dumps(dict(unchanged_source_surface_baseline_error=baseline_error,frozen_vertex_error=vertex_error,other_body_surface_error=surface_error,remaining_inside=violation),indent=2)+'\n')
 if error>1e-5 or violation:raise ValueError('GRIP502_TRIM_PRESERVATION '+str((vertex_error,surface_error,violation)))
 return dict(render_operand=render_operand,operand_flags=dict(hide_render=cut.hide_render,hide_viewport=cut.hide_viewport,hide_set=cut.hide_get(),modifier_render=mod.show_render),linked_body_users=[dict(name=o.name,hide_render=o.hide_render,location=list(o.matrix_world.translation)) for o in bpy.data.objects if o.type=='MESH' and o.data==body.data],unchanged_source_surface_baseline_error=baseline_error,frozen_vertex_error=vertex_error,other_body_surface_error=surface_error,radius_m=.032,length_m=.055,upper_plane_proximal_m=.003,after_deformation=True,other_body_preflight_clear=True,frozen_samples=len(frozen),outside_left_wrist_max_displacement=error,remaining_interior_vertices=violation,original_body_data_unchanged=True,static_cutter=True,scope='Same intended wrist plane, precisely imposed after deformation. Local left-wrist exclusion only; other hand/body guarded. New cutter and hand remain unbound static targets, not moving production.')
