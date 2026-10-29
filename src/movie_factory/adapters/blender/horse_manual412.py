"""Closed explicit per-frame post-skin brushes for the Director's manual trial."""
import hashlib,json
from pathlib import Path
import numpy as np
SOURCE=('.runtime/factory-native/sikh373-motion-c80-contact/scene.blend','204eea24a877219a30c7405bba178ddcff9655c30036d0c5ab218b603fc0fb44')
CASE=('results/horse412/cases/nano336-smooth-final.json','26eb10e779611b1b416edd173d6e5d58cedbd8f0443326b5847456c56036b79a')

def validate(e):
 if not isinstance(e,dict) or set(e)!={'kind','target','mode'} or e['kind']!='mounted_manual412_field' or e['target']!='horse' or e['mode'] not in ['zero','apply']:raise ValueError('MANUAL412_FIELDS')

def read_fields(root):
 q=root/CASE[0]
 if q.is_symlink() or hashlib.sha256(q.read_bytes()).hexdigest()!=CASE[1]:raise ValueError('MANUAL412_CASE_HASH')
 d=json.loads(q.read_text());items=d.get('fields')
 if not isinstance(items,list) or not 1<=len(items)<=8:raise ValueError('MANUAL412_FIELD_COUNT')
 fields=[]
 for item in items:
  ids=np.array(item['vertex_ids'],int);v=np.array(item['vectors_m'],float);knots=np.array(item['knots'],float)
  if ids.ndim!=1 or not 1<=len(ids)<=800 or len(set(ids.tolist()))!=len(ids) or ids.min()<0 or ids.max()>=22514:raise ValueError('MANUAL412_IDS')
  if v.shape!=(len(ids),3) or not np.isfinite(v).all() or np.linalg.norm(v,axis=1).max()>.140001:raise ValueError('MANUAL412_VECTOR_BOUND')
  if knots.ndim!=2 or knots.shape[1]!=2 or not 2<=len(knots)<=12 or not np.isfinite(knots).all() or not np.all(np.diff(knots[:,0])>0) or knots[:,0].min()<252 or knots[:,0].max()>441 or knots[:,1].min()<0 or knots[:,1].max()>1:raise ValueError('MANUAL412_KNOTS')
  fields.append((ids,v,knots))
 if len(set(int(i) for ids,_,_ in fields for i in ids))>800:raise ValueError('MANUAL412_UNION_BOUND')
 return d,fields

def expected_field(times,fields,zero=False):
 result=np.zeros((len(times),22514,3),np.float32)
 if not zero:
  for ids,v,k in fields:result[:,ids,:]+=np.interp(times,k[:,0],k[:,1])[:,None,None]*v[None,:,:]
 if np.linalg.norm(result,axis=2).max()>.140001:raise ValueError('MANUAL412_SUM_BOUND')
 return result

def arrays(h):return np.array([[p.co[:] for p in k.data] for k in h.data.shape_keys.key_blocks],np.float32)
def weights(h,count):
 result=np.zeros((22514,count),np.float32)
 for p in h.data.vertices:
  for g in p.groups:
   if g.group<count:result[p.index,g.group]=g.weight
 return result

def run(bpy,out,e):
 validate(e);root=Path(__file__).resolve().parents[4];source=root/SOURCE[0]
 if Path(bpy.data.filepath).resolve()!=source.resolve() or hashlib.sha256(source.read_bytes()).hexdigest()!=SOURCE[1]:raise ValueError('MANUAL412_SOURCE')
 d,fields=read_fields(root);h=bpy.data.objects['horse'];rig=bpy.data.objects['horse.rig'];scene=bpy.context.scene
 if len(h.data.vertices)!=22514 or h.get('manual412'):raise ValueError('MANUAL412_PARENT')
 if any(m.type not in {'ARMATURE','SUBSURF'} for m in h.modifiers):raise ValueError('MANUAL412_UNEXPECTED_MODIFIER')
 original=arrays(h);count=len(h.vertex_groups);w0=weights(h,count);saved=(scene.frame_current,scene.frame_subframe);mods=[(m,m.show_viewport) for m in h.modifiers if m.type=='SUBSURF'];times=np.arange(276,367.01,.5);expected=expected_field(times,fields,e['mode']=='zero');before=[];states=[]
 def at(t):scene.frame_set(int(t),subframe=float(t%1));bpy.context.view_layer.update()
 def state():return np.array([h.matrix_world[:],rig.matrix_world[:]]+[p.matrix[:] for p in rig.pose.bones],np.float32)
 def cage():
  ev=h.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=ev.to_mesh()
  try:
   if len(mesh.vertices)!=22514:raise ValueError('MANUAL412_INDEX')
   a=np.empty(22514*3,np.float32);mesh.vertices.foreach_get('co',a);return a.reshape(-1,3).copy()
  finally:ev.to_mesh_clear()
 created=[]
 try:
  for m,_ in mods:m.show_viewport=False
  for t in times:at(t);before.append(cage());states.append(state())
  for index,(ids,v,knots) in enumerate(fields):
   for axis,letter in enumerate('XYZ'):
    for sign in [-1,1]:
     component=v[:,axis]*sign;active=component>1e-9
     if not active.any():continue
     scale=float(component[active].max());group=h.vertex_groups.new(name=f'MF412 field {index} {letter}{sign:+d}')
     for vid,value in zip(ids[active],component[active]/scale):group.add([int(vid)],float(value),'REPLACE')
     m=h.modifiers.new(group.name,'DISPLACE');m.direction=letter;m.space='LOCAL';m.texture=None;m.mid_level=0;m.vertex_group=group.name
     first=min((list(h.modifiers).index(x) for x,_ in mods),default=len(h.modifiers)-1)
     with bpy.context.temp_override(object=h,active_object=h,selected_objects=[h],selected_editable_objects=[h]):bpy.ops.object.modifier_move_to_index(modifier=m.name,index=first)
     for frame,value in knots:m.strength=0 if e['mode']=='zero' else sign*scale*float(value);m.keyframe_insert('strength',frame=float(frame))
     created.append(m.name)
  if h.animation_data and h.animation_data.action:
   for layer in h.animation_data.action.layers:
    for strip in layer.strips:
     for bag in strip.channelbags:
      for fc in bag.fcurves:
       if any(fc.data_path==f'modifiers["{n}"].strength' for n in created):
        for key in fc.keyframe_points:key.interpolation='LINEAR'
        fc.extrapolation='CONSTANT';fc.update()
  before=np.array(before);after=[];rig_error=0
  for i,t in enumerate(times):at(t);after.append(cage());rig_error=max(rig_error,float(abs(state()-states[i]).max()))
  after=np.array(after);ids=np.array(sorted(set(int(i) for a,_,_ in fields for i in a)),int);outside=np.ones(22514,bool);outside[ids]=False;error=float(abs(after-before-expected).max());outside_error=float(abs(after[:,outside]-before[:,outside]).max())
  if error>3e-6 or outside_error>3e-6 or rig_error>1e-7 or not np.array_equal(arrays(h),original) or not np.array_equal(weights(h,count),w0):raise ValueError('MANUAL412_RESPONSE:'+str((error,outside_error,rig_error)))
  np.savez_compressed(out/'manual412.npz',times=times,before=before,after=after,expected_delta=expected,ids=ids)
 finally:
  for m,value in mods:m.show_viewport=value
  scene.frame_set(saved[0],subframe=saved[1]);bpy.context.view_layer.update()
 h['manual412']=e['mode'];report=dict(mode=e['mode'],case=d,source=SOURCE[0],changed_vertices=len(ids),field_count=len(fields),max_vector_m=float(np.linalg.norm(expected,axis=2).max()),evaluated_error_m=error,outside_mask_error_m=outside_error,rig_matrix_error=rig_error,world_matrices_included=True,original_shapes_weights_preserved=True,new_non_deforming_masks=created,modifier_order=[(m.name,m.type) for m in h.modifiers],scope='Explicit chronological per-frame skin brushes. Only declared targetframe qualified if actualallviewreviewpasses; followingframes retain known unresolved defects, no fullanatomy/motion/AVpass.')
 (out/'manual412.json').write_text(json.dumps(report,indent=2)+'\n');return report
