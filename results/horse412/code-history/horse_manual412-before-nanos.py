"""Closed tiny explicit post-skin vector brush, not a muscle/weight solver."""
import hashlib,json
from pathlib import Path
import numpy as np
SOURCE=('.runtime/factory-native/sikh373-motion-c80-contact/scene.blend','204eea24a877219a30c7405bba178ddcff9655c30036d0c5ab218b603fc0fb44')
CASE=('results/horse412/cases/case3.json','b71aa39880cfd45220dfa2cbfdc3b177a69608c21227ca371288eb78ad1560c7')

def validate(e):
 if not isinstance(e,dict) or set(e)!={'kind','target','mode'} or e['kind']!='mounted_manual412_field' or e['target']!='horse' or e['mode'] not in ['zero','apply']:raise ValueError('MANUAL412_FIELDS')

def read_case(root):
 q=root/CASE[0]
 if q.is_symlink() or hashlib.sha256(q.read_bytes()).hexdigest()!=CASE[1]:raise ValueError('MANUAL412_CASE_HASH')
 d=json.loads(q.read_text());ids=np.array(d['vertex_ids'],int);v=np.array(d['vectors_m'],float);knots=np.array(d['knots'],float)
 if ids.ndim!=1 or not 1<=len(ids)<=800 or len(set(ids.tolist()))!=len(ids) or ids.min()<0 or ids.max()>=22514:raise ValueError('MANUAL412_IDS')
 if v.shape!=(len(ids),3) or not np.isfinite(v).all() or np.linalg.norm(v,axis=1).max()>.140001:raise ValueError('MANUAL412_VECTOR_BOUND')
 if knots.ndim!=2 or knots.shape[1]!=2 or not 2<=len(knots)<=12 or not np.isfinite(knots).all() or not np.all(np.diff(knots[:,0])>0) or knots[:,0].min()<252 or knots[:,0].max()>441 or knots[:,1].min()<0 or knots[:,1].max()>1:raise ValueError('MANUAL412_KNOTS')
 return d,ids,v,knots

def arrays(horse):return np.array([[p.co[:] for p in k.data] for k in horse.data.shape_keys.key_blocks],np.float32)
def weights(horse,count):
 result=np.zeros((22514,count),np.float32)
 for p in horse.data.vertices:
  for g in p.groups:
   if g.group<count:result[p.index,g.group]=g.weight
 return result

def run(bpy,out,e):
 validate(e);root=Path(__file__).resolve().parents[4];source=root/SOURCE[0]
 if Path(bpy.data.filepath).resolve()!=source.resolve() or hashlib.sha256(source.read_bytes()).hexdigest()!=SOURCE[1]:raise ValueError('MANUAL412_SOURCE')
 d,ids,v,knots=read_case(root);horse=bpy.data.objects['horse'];rig=bpy.data.objects['horse.rig'];scene=bpy.context.scene
 if len(horse.data.vertices)!=22514 or horse.get('manual412'):raise ValueError('MANUAL412_PARENT')
 original=arrays(horse);count=len(horse.vertex_groups);original_weights=weights(horse,count);saved=(scene.frame_current,scene.frame_subframe);oldmods=[(m,m.show_viewport) for m in horse.modifiers if m.type=='SUBSURF'];times=np.arange(276,367.01,.5);before=[];rig_before=[]
 def cage():
  ev=horse.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=ev.to_mesh()
  try:
   if len(mesh.vertices)!=22514:raise ValueError('MANUAL412_INDEX')
   p=np.empty(22514*3,np.float32);mesh.vertices.foreach_get('co',p);return p.reshape(-1,3).copy()
  finally:ev.to_mesh_clear()
 def at(t):scene.frame_set(int(t),subframe=float(t%1));bpy.context.view_layer.update()
 try:
  for m,_ in oldmods:m.show_viewport=False
  for t in times:at(t);before.append(cage());rig_before.append(np.array([p.matrix[:] for p in rig.pose.bones],np.float32))
  # Each explicit vector component gets a nondeforming mask and native local-axis
  # offset. New strength curves are additive; no primary skeleton curve is edited.
  created=[]
  for axis,letter in enumerate('XYZ'):
   for sign in [-1,1]:
    component=v[:,axis]*sign;active=component>1e-9
    if not active.any():continue
    scale=float(component[active].max());group=horse.vertex_groups.new(name=f'MF412 vector {letter}{sign:+d}')
    for vid,value in zip(ids[active],component[active]/scale):group.add([int(vid)],float(value),'REPLACE')
    m=horse.modifiers.new(group.name,'DISPLACE');m.direction=letter;m.space='LOCAL';m.texture=None;m.mid_level=0;m.vertex_group=group.name
    first_sub=min((list(horse.modifiers).index(x) for x,_ in oldmods),default=len(horse.modifiers)-1);
    with bpy.context.temp_override(object=horse,active_object=horse,selected_objects=[horse],selected_editable_objects=[horse]):bpy.ops.object.modifier_move_to_index(modifier=m.name,index=first_sub)
    for frame,value in knots:
     m.strength=0 if e['mode']=='zero' else sign*scale*float(value);m.keyframe_insert('strength',frame=float(frame))
    created.append(m.name)
  if horse.animation_data and horse.animation_data.action:
   action=horse.animation_data.action
   for layer in action.layers:
    for strip in layer.strips:
     for bag in strip.channelbags:
      for fc in bag.fcurves:
       if any(fc.data_path==f'modifiers["{n}"].strength' for n in created):
        for key in fc.keyframe_points:key.interpolation='LINEAR'
        fc.extrapolation='CONSTANT';fc.update()
  before=np.array(before);after=[];rig_error=0
  for i,t in enumerate(times):
   at(t);after.append(cage());rig_error=max(rig_error,float(abs(np.array([p.matrix[:] for p in rig.pose.bones],np.float32)-rig_before[i]).max()))
  after=np.array(after);expected=np.zeros_like(before);strength=np.interp(times,knots[:,0],knots[:,1]) if e['mode']=='apply' else np.zeros(len(times));expected[:,ids,:]=strength[:,None,None]*v[None,:,:]
  error=float(abs(after-before-expected).max());outside=np.ones(22514,bool);outside[ids]=False;outside_error=float(abs(after[:,outside]-before[:,outside]).max())
  if error>3e-6 or outside_error>3e-6 or rig_error>1e-7 or not np.array_equal(arrays(horse),original) or not np.array_equal(weights(horse,count),original_weights):raise ValueError('MANUAL412_RESPONSE:'+str((error,outside_error,rig_error)))
  np.savez_compressed(out/'manual412.npz',times=times,before=before,after=after,expected_delta=expected,ids=ids)
 finally:
  for m,value in oldmods:m.show_viewport=value
  scene.frame_set(saved[0],subframe=saved[1]);bpy.context.view_layer.update()
 horse['manual412']=e['mode'];report=dict(mode=e['mode'],case=d,source=SOURCE[0],changed_vertices=len(ids),max_vector_m=float(np.linalg.norm(v,axis=1).max()),evaluated_error_m=error,outside_mask_error_m=outside_error,rig_matrix_error=rig_error,original_shapes_weights_preserved=True,new_non_deforming_masks=created,modifier_order=[(m.name,m.type) for m in horse.modifiers],scope='Shot-specific tiny manual correction. Claimed form window only; future held correction remains dirty/unqualified, no universal rig or artisticpass.')
 (out/'manual412.json').write_text(json.dumps(report,indent=2)+'\n');return report
