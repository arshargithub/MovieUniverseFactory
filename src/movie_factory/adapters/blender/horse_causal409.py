"""Closed four-cell diagnostic: exact pre113/flat shapes under old42/new80 pose.

Source files are pinned; transient evaluation changes are restored. No repair,
caller code/path, installation, provider, motion authoring or artistic PASS.
"""
import hashlib
import json
from pathlib import Path
import numpy as np

SOURCES={
 'old42':('.runtime/factory-native/sikh363-motion-c42-save/scene.blend','81118d986a418ca0f7d3496b00f7984db23e9655d76b4ccd9e3624139945c68a',326),
 'new80':('.runtime/factory-native/sikh373-motion-c80-contact/scene.blend','204eea24a877219a30c7405bba178ddcff9655c30036d0c5ab218b603fc0fb44',339)}
PRE113=('.runtime/factory-native/sikh363-appearance-c110-save/scene.blend','7e7a297d732aded63d27a0062ea503aaa7d5ad9790a41724be8f019a8e00c4e2')

def validate(e):
 if not isinstance(e,dict) or set(e)!={'kind','target','source'} or e['kind']!='mounted_causal409_export' or e['target']!='horse' or e['source'] not in SOURCES:raise ValueError('CAUSAL409_FIELDS')

def pinned(root,binding):
 p=root/binding[0]
 if p.is_symlink() or hashlib.sha256(p.read_bytes()).hexdigest()!=binding[1]:raise ValueError('CAUSAL409_SOURCE_HASH')
 return p

def shape_arrays(mesh):return np.array([[v.co[:] for v in k.data] for k in mesh.shape_keys.key_blocks],np.float32)
def weights(ob):
 names=[g.name for g in ob.vertex_groups];w=np.zeros((len(ob.data.vertices),len(names)),np.float32)
 for v in ob.data.vertices:
  for g in v.groups:w[v.index,g.group]=g.weight
 return names,w

def run(bpy,out,e):
 validate(e);root=Path(__file__).resolve().parents[4];path,sha,frame=SOURCES[e['source']];native=pinned(root,(path,sha))
 if Path(bpy.data.filepath).resolve()!=native.resolve():raise ValueError('CAUSAL409_WRONG_PARENT')
 horse=bpy.data.objects['horse'];rig=bpy.data.objects['horse.rig'];scene=bpy.context.scene
 if len(horse.data.vertices)!=22514 or any(horse.get(n) for n in ['cache376','weights386','bind_preserve386','articulation387','support386']):raise ValueError('CAUSAL409_NOT_ORIGINAL_SKIN')
 original=shape_arrays(horse.data);key_names=[k.name for k in horse.data.shape_keys.key_blocks]
 if key_names!=['Basis','corr.neck','corr.chin','corr.neck.2']:raise ValueError('CAUSAL409_KEYS')
 names,w=weights(horse);prepath=pinned(root,PRE113)
 # Import only the historical object as inert datablocks, never its scene or code.
 before_ids={idblock.as_pointer() for collection in [bpy.data.objects,bpy.data.meshes,bpy.data.armatures,bpy.data.shape_keys,bpy.data.materials,bpy.data.images,bpy.data.actions,bpy.data.texts,bpy.data.collections,bpy.data.node_groups] for idblock in collection}
 with bpy.data.libraries.load(str(prepath),link=False) as (src,dst):
  if 'horse' not in src.objects:raise ValueError('CAUSAL409_PRE_OBJECT')
  dst.objects=['horse']
 imported=dst.objects[0];pre=shape_arrays(imported.data);pn,pw=weights(imported)
 if pn!=names or not np.array_equal(pw,w):raise ValueError('CAUSAL409_PRE_WEIGHT_DIFFERENCE')
 if [k.name for k in imported.data.shape_keys.key_blocks]!=key_names:raise ValueError('CAUSAL409_PRE_KEYS')
 from importlib.util import spec_from_file_location,module_from_spec
 spec=spec_from_file_location('causal409_fair',Path(__file__).with_name('nihang_chest363.py'));fair=module_from_spec(spec);spec.loader.exec_module(fair)
 breast=w[:,[i for i,n in enumerate(names) if n.startswith('DEF-breast.')]].sum(1);limb=w[:,[i for i,n in enumerate(names) if n.startswith(('DEF-upper_arm.','DEF-forearm.','DEF-shoulder.'))]].sum(1)
 edges=np.array([tuple(x.vertices) for x in horse.data.edges],np.int32);replay=(pre.astype(float)+fair.fair_delta(pre[0],edges,breast,limb)[None,:,:]).astype(np.float32)
 replay_error=float(np.abs(replay-original).max())
 if replay_error>2e-6:raise ValueError('CAUSAL409_PRE_POST_NOT_SAME_LINEAGE')
 # Delete only the datablocks appended for this read. Existing source IDs stay.
 added=[idblock for collection in [bpy.data.objects,bpy.data.meshes,bpy.data.armatures,bpy.data.shape_keys,bpy.data.materials,bpy.data.images,bpy.data.actions,bpy.data.texts,bpy.data.collections,bpy.data.node_groups] for idblock in collection if idblock.as_pointer() not in before_ids]
 if added:bpy.data.batch_remove(ids=added)
 saved=(scene.frame_current,scene.frame_subframe);levels=[(m,m.show_viewport) for m in horse.modifiers if m.type=='SUBSURF'];keys=horse.data.shape_keys.key_blocks
 arrays=dict(pre113=pre,flat113=original,weights=w,group_names=np.array(names),raw=np.array([v.co[:] for v in horse.data.vertices],np.float32),edges=edges)
 horse.data.calc_loop_triangles();arrays['triangles']=np.array([tuple(t.vertices) for t in horse.data.loop_triangles],np.int32)
 report=dict(source=e['source'],frame=frame,parent=dict(path=path,sha256=sha),pre_source=dict(path=PRE113[0],sha256=PRE113[1]),pre_post_replay_max_error_m=replay_error,cells={},scope='Four-cell shape/pose diagnostic only; original data restored; no repaired horse or motion/appearance qualification.')
 def put(co):
  for k,points in zip(keys,co):k.data.foreach_set('co',points.ravel())
  horse.data.shape_keys.update_tag();horse.data.update();horse.update_tag(refresh={'DATA'});bpy.context.view_layer.update()
 try:
  for m,_ in levels:m.show_viewport=False
  scene.frame_set(frame);bpy.context.view_layer.update()
  allbones=list(rig.pose.bones);arrays['bone_names']=np.array([pb.name for pb in allbones]);arrays['rest_matrices']=np.array([pb.bone.matrix_local[:] for pb in allbones]);arrays['rig_world']=np.array(rig.matrix_world);arrays['horse_world']=np.array(horse.matrix_world)
  for label,co in [('flat113',original),('pre113',pre)]:
   put(co);ev=horse.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
   try:
    if len(me.vertices)!=22514:raise ValueError('CAUSAL409_VERTEX_IDENTITY')
    p=np.empty(22514*3,np.float32);me.vertices.foreach_get('co',p);arrays[label+'_posed']=p.reshape(-1,3).copy()
   finally:ev.to_mesh_clear()
   matrices=np.array([pb.matrix[:] for pb in allbones]);arrays[label+'_pose_matrices']=matrices
   report['cells'][label]=dict(shape_values={k.name:float(k.value) for k in keys},posed_sha256=hashlib.sha256(arrays[label+'_posed'].tobytes()).hexdigest())
  report['shape_change_rig_matrix_error']=float(abs(arrays['flat113_pose_matrices']-arrays['pre113_pose_matrices']).max())
  if report['shape_change_rig_matrix_error']>1e-7:raise ValueError('CAUSAL409_SHAPE_DRIVES_RIG')
  # Record actual bendy-bone segment transforms for weighted bones, no inference
  # that pb.matrix alone reproduces segmented deformation.
  sn=[];sr=[];sp=[];counts={}
  for pb in allbones:
   if pb.name not in names or not pb.bone.use_deform:continue
   count=pb.bone.bbone_segments;counts[pb.name]=count
   if count>1:
    for i in range(count+1):sn.append(pb.name+':'+str(i));sr.append(np.array(pb.bbone_segment_matrix(i,rest=True)));sp.append(np.array(pb.bbone_segment_matrix(i,rest=False)))
  arrays['segment_names']=np.array(sn);arrays['segment_rest']=np.array(sr);arrays['segment_pose']=np.array(sp);report['weighted_bone_segments']=counts
 finally:
  put(original)
  for m,value in levels:m.show_viewport=value
  scene.frame_set(saved[0],subframe=saved[1]);bpy.context.view_layer.update()
 if not np.array_equal(shape_arrays(horse.data),original) or not np.array_equal(weights(horse)[1],w):raise ValueError('CAUSAL409_SOURCE_NOT_RESTORED')
 dest=out/'causal409.npz';np.savez_compressed(dest,**arrays);report['source_shapes_weights_restored']=True;report['data']=dict(path=str(dest),sha256=hashlib.sha256(dest.read_bytes()).hexdigest());(out/'causal409.json').write_text(json.dumps(report,indent=2)+'\n');return report
