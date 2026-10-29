"""Closed source-bound FK shoulder-angle counterfactual; no mesh sculpting."""
import hashlib,json,math
from pathlib import Path
import numpy as np
SOURCE=('.runtime/factory-native/sikh373-motion-c80-contact/scene.blend','204eea24a877219a30c7405bba178ddcff9655c30036d0c5ab218b603fc0fb44')
DATA=('.runtime/factory-native/horse412-c271-source/forward412.npz','4b5ee20317fab47b9f2c023bc8a539fc7096db28e715ea6064abd3641ec5437e')
CASE=('results/horse416/cases/c290.json','630e7340877456e3386952b4171679b804cbebc27ba0de74ecec832530faf230')
def validate(e):
 if not isinstance(e,dict) or set(e)!={'kind','target','mode'} or e['kind']!='mounted_pivot416' or e['target']!='horse.rig' or e['mode'] not in ['zero','apply']:raise ValueError('PIVOT416_FIELDS')
def read_case(root):
 p=root/CASE[0]
 if p.is_symlink() or hashlib.sha256(p.read_bytes()).hexdigest()!=CASE[1]:raise ValueError('PIVOT416_CASE_HASH')
 d=json.loads(p.read_text());keys=d['keys'];prior=333
 if d.get('control','root_rotation') not in ['root_rotation','elbow_plane','breast_rotation']:raise ValueError('PIVOT416_CONTROL')
 if d.get('axis','X') not in ['X','Z']:raise ValueError('PIVOT416_AXIS')
 if not isinstance(keys,list) or not 1<=len(keys)<=30:raise ValueError('PIVOT416_KEYS')
 for k in keys:
  if set(k)!={'frame','L','R'} or type(k['frame']) not in [int,float] or not math.isfinite(k['frame']) or k['frame']*2!=round(k['frame']*2) or not prior<k['frame']<=367:raise ValueError('PIVOT416_KEY_FRAME')
  for s in ['L','R']:
   if type(k[s]) not in [int,float] or not math.isfinite(k[s]) or abs(k[s])>25:raise ValueError('PIVOT416_ANGLE')
  prior=k['frame']
 if type(d['target_frame']) is not int or not 334<=d['target_frame']<=363:raise ValueError('PIVOT416_TARGET')
 return d

def plane_point(shoulder,elbow,wrist,degrees):
 """Rotate elbow about shoulder-wrist axis, preserving both segment lengths."""
 s=np.asarray(shoulder,float);e=np.asarray(elbow,float);w=np.asarray(wrist,float);axis=w-s;n=np.linalg.norm(axis)
 if n<1e-6:raise ValueError('PIVOT416_DEGENERATE_AXIS')
 axis/=n;center=s+axis*np.dot(e-s,axis);v=e-center
 if np.linalg.norm(v)<1e-5:raise ValueError('PIVOT416_STRAIGHT_LIMB')
 angle=math.radians(degrees);return center+v*math.cos(angle)+np.cross(axis,v)*math.sin(angle)

def cage(bpy,h):
 ev=h.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
 try:
  a=np.empty(22514*3,np.float32);me.vertices.foreach_get('co',a)
  if len(me.vertices)!=22514:raise ValueError('PIVOT416_TOPOLOGY')
  return a.reshape(-1,3).copy()
 finally:ev.to_mesh_clear()
def run(bpy,out,e):
 from mathutils import Quaternion
 validate(e);r=Path(__file__).resolve().parents[4]
 if Path(bpy.data.filepath).resolve()!=r/SOURCE[0] or hashlib.sha256((r/SOURCE[0]).read_bytes()).hexdigest()!=SOURCE[1]:raise ValueError('PIVOT416_SOURCE')
 if hashlib.sha256((r/DATA[0]).read_bytes()).hexdigest()!=DATA[1]:raise ValueError('PIVOT416_DATA')
 d=read_case(r);z=np.load(r/DATA[0]);h=bpy.data.objects['horse'];rig=bpy.data.objects['horse.rig'];sc=bpy.context.scene;saved=(sc.frame_current,sc.frame_subframe)
 shapes=lambda:np.array([[v.co[:] for v in k.data] for k in h.data.shape_keys.key_blocks],np.float32)
 original=shapes();mods=[(m,m.show_viewport) for m in h.modifiers if m.type=='SUBSURF'];names=list(z['bone_names']);before_keys={};sampled=[];matrices=[];worlds=[];preserve=[]
 if rig.get('pivot416'):raise ValueError('PIVOT416_PARENT')
 try:
  for m,_ in mods:m.show_viewport=False
  for f in [333,d['target_frame'],339]:
   sc.frame_set(f);bpy.context.view_layer.update();err=float(abs(cage(bpy,h)-z['posed'][list(z['times']).index(f)]).max())
   if err>3e-6:raise ValueError('PIVOT416_BASELINE:'+str(err))
  for k in d['keys']:
   sc.frame_set(int(k['frame']),subframe=float(k['frame']%1));bpy.context.view_layer.update()
   for s in ['L','R']:
    b=rig.pose.bones[('breast.' if d.get('control')=='breast_rotation' else 'upper_arm_fk.')+s]
    if b.rotation_mode!='QUATERNION':raise ValueError('PIVOT416_ROTATION_MODE')
    before_keys[(k['frame'],s)]=({n:rig.pose.bones[n+'.'+s].matrix.copy() for n in ['upper_arm_fk','forearm_fk','forefoot_fk','f_toe_fk','f_hoof']} if d.get('control')=='elbow_plane' else b.rotation_quaternion.copy())
  for k in d['keys']:
   sc.frame_set(int(k['frame']),subframe=float(k['frame']%1));bpy.context.view_layer.update()
   for s in ['L','R']:
    angle=0 if e['mode']=='zero' else k[s]
    b=rig.pose.bones[('breast.' if d.get('control')=='breast_rotation' else 'upper_arm_fk.')+s]
    if d.get('control')=='elbow_plane':
     if abs(angle)<1e-12:continue
     mats=before_keys[(k['frame'],s)];S=np.array(mats['upper_arm_fk'].translation);E=np.array(mats['forearm_fk'].translation);W=np.array(mats['forefoot_fk'].translation);E2=plane_point(S,E,W,angle)
     from mathutils import Vector
     for name,a0,b0 in [('upper_arm_fk',S,E2),('forearm_fk',E2,W)]:
      old=mats[name];direction=Vector((b0-a0).tolist());q=old.to_3x3().col[1].rotation_difference(direction);new=(q.to_matrix()@old.to_3x3()).to_4x4();new.translation=Vector(a0.tolist());pb=rig.pose.bones[name+'.'+s];pb.matrix=new
      for path in ['location','rotation_quaternion','scale']:pb.keyframe_insert(path,frame=k['frame'])
      bpy.context.view_layer.update()
     for name in ['forefoot_fk','f_toe_fk','f_hoof']:
      pb=rig.pose.bones[name+'.'+s];pb.matrix=mats[name]
      for path in ['location','rotation_quaternion','scale']:pb.keyframe_insert(path,frame=k['frame'])
      bpy.context.view_layer.update()
    else:
     b.rotation_quaternion=before_keys[(k['frame'],s)]@Quaternion((1,0,0) if d.get('axis','X')=='X' else (0,0,1),math.radians(angle));b.keyframe_insert('rotation_quaternion',frame=k['frame'])
  # Dense original integer keys keep unedited frames fixed; set changed tracks
  # linear, then inspect the actual half-frame prefix instead of assuming it.
  for layer in rig.animation_data.action.layers:
   for strip in layer.strips:
    for bag in strip.channelbags:
     for fc in bag.fcurves:
      if any(fc.data_path==f'pose.bones["{name}.{side}"].{path}' for name in (['upper_arm_fk','forearm_fk','forefoot_fk','f_toe_fk','f_hoof'] if d.get('control')=='elbow_plane' else ['breast'] if d.get('control')=='breast_rotation' else ['upper_arm_fk']) for side in ['L','R'] for path in ['location','rotation_quaternion','scale']):
       for k in fc.keyframe_points:
        if float(k.co.x) in [v['frame'] for v in d['keys']]:k.interpolation='LINEAR'
       fc.update()
  body=[i for i,n in enumerate(names) if n.startswith('DEF-') and not any(w in n for w in (['breast'] if d.get('control')=='breast_rotation' else ['upper_arm','forearm','forefoot','f_toe','f_hoof']))]
  body_error=world_error=0
  for i,t in enumerate(z['times']):
   sc.frame_set(int(t),subframe=float(t%1));bpy.context.view_layer.update();sampled.append(cage(bpy,h));mat=np.array([rig.pose.bones[n].matrix[:] for n in names],np.float32);matrices.append(mat);worlds.append(np.array(h.matrix_world,np.float32));body_error=max(body_error,float(abs(mat[body]-z['pose_matrices'][i,body]).max()));world_error=max(world_error,float(abs(worlds[-1]-z['horse_world'][i]).max()))
  after=np.array(sampled);delta=after-z['posed'];prefix=z['times']<=d['previous_frontier'];prefix_error=float(abs(delta[prefix]).max());weights=np.zeros_like(z['weights'])
  for v in h.data.vertices:
   for g in v.groups:weights[v.index,g.group]=g.weight
  if not np.array_equal(shapes(),original) or not np.array_equal(weights,z['weights']) or body_error>3e-5 or world_error>3e-6 or prefix_error>3e-6:raise ValueError('PIVOT416_PRESERVATION:'+str((body_error,world_error,prefix_error)))
  distal_error=0.
  if d.get('control')=='elbow_plane':
   ids=[i for i,n in enumerate(names) if n.startswith('DEF-') and any(v in n for v in ['forefoot','f_toe','f_hoof'])]
   distal_error=float(abs(np.array(matrices)[:,ids]-z['pose_matrices'][:,ids]).max())
   if distal_error>3e-5:
    differences=abs(np.array(matrices)[:,ids]-z['pose_matrices'][:,ids]);j=np.unravel_index(np.argmax(differences),differences.shape);bone=names[ids[j[1]]];frame=float(z['times'][j[0]]);row,col=int(j[2]),int(j[3]);print('PIVOT416_DISTAL_WITNESS',json.dumps(dict(frame=frame,bone=bone,row=row,col=col,value=distal_error,translation=col==3)),flush=True)
    np.savez_compressed(out/'pivot416-failed-diagnostic.npz',times=z['times'],before=z['pose_matrices'][:,ids],after=np.array(matrices)[:,ids],bone_names=np.array([names[i] for i in ids]))
    raise ValueError('PIVOT416_DISTAL_DRIFT:'+str(distal_error))
  np.savez_compressed(out/'pivot416.npz',times=z['times'],before=z['posed'],after=after,pose_matrices=np.array(matrices),horse_world=np.array(worlds))
  report=dict(case=d,mode=e['mode'],source=SOURCE[0],original_shapes_weights_preserved=True,body_bone_error=body_error,world_error=world_error,distal_error=distal_error,prefix_error=prefix_error,max_skin_delta_m=float(np.linalg.norm(delta,axis=2).max()),scope='Declared case control only; currenttargetpose and followingthree regressions. No anatomical/continuousmotion/production pass.')
  (out/'pivot416.json').write_text(json.dumps(report,indent=2)+'\n')
 finally:
  for m,v in mods:m.show_viewport=v
  sc.frame_set(saved[0],subframe=saved[1]);bpy.context.view_layer.update()
 rig['pivot416']=d['id'];return report
