"""Closed right rein grasp from native rest; frozen wrist makes static-to-transfer safe.

Right palm independently grounded by donor mirrored landmarks/native precurve;
not the historically incorrect hardcoded363normal. No old action restoration.
"""
import json, math, importlib.util, hashlib
from pathlib import Path
import numpy as np
KIND='mounted_rein441_pose'
GUARD_DEFINITION=dict(pose=1e-5,frozen=1e-5,pole=1e-5,horse=0,rein_prefix=1e-5)
def load(name):
 spec=importlib.util.spec_from_file_location('rein441_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def validate(e):
 if set(e)!={'kind','target','phase','angles','thumb','adduction'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'static','transfer'}:raise ValueError('REIN441_SCOPE')
 q=dict(e,kind='mounted_grasp439_pose',shift=[0,0]);load('nihang_grasp439').validate(q)
 return e

def unit(v):return load('nihang_grasp439').unit(v)

def pose(old, bones, e):
    from mathutils import Matrix, Quaternion, Vector
    across = (bones['finger2-1.R'].head_local - bones['finger5-1.R'].head_local).normalized()
    long = bones['finger3-1.R'].head_local - bones['wrist.R'].head_local
    long = (long - across * long.dot(across)).normalized()
    palm = across.cross(long).normalized()
    hand = old['wrist.R'] @ bones['wrist.R'].matrix_local.inverted()
    rot = hand.to_3x3()
    ax, lo, pa = [(rot @ x).normalized() for x in (across, long, palm)]
    mats = {n: m.copy() for n, m in old.items()}
    changed = [n for n in bones.keys() if n.endswith('.R') and n.startswith(('wrist', 'finger', 'metacarpal'))]
    # Reset all digit/metacarpal pose assumptions to verified native rest, mapped
    # through the retained wrist, rather than preserving the failed thumb base.
    for n in changed:
        mats[n] = hand @ bones[n].matrix_local
    for digit, angles in zip(range(2, 6), e['angles']):
        previous = None
        total = 0.
        for j, angle in enumerate(angles, 1):
            n = f'finger{digit}-{j}.R'
            b = bones[n]
            total += angle
            rest = rot @ b.matrix_local.to_3x3()
            direction = rest.col[1].normalized()
            adducted = (direction - ax * direction.dot(ax) * e['adduction']).normalized()
            rotation = direction.rotation_difference(adducted).to_matrix() @ rest
            sign = 1 if ax.cross(adducted).dot(pa) > 0 else -1
            rotation = Quaternion(ax, sign * total).to_matrix() @ rotation
            m = rotation.to_4x4()
            m.translation = hand @ b.head_local if previous is None else previous
            mats[n] = m
            previous = m.translation + rotation.col[1].normalized() * b.length
    previous = None
    for j, v in enumerate(e['thumb'], 1):
        n = f'finger1-{j}.R'
        b = bones[n]
        direction = Vector(unit(v))
        desired = (ax * direction.x + lo * direction.y + pa * direction.z).normalized()
        rest = rot @ b.matrix_local.to_3x3()
        rotation = rest.col[1].normalized().rotation_difference(desired).to_matrix() @ rest
        m = rotation.to_4x4()
        m.translation = hand @ b.head_local if previous is None else previous
        mats[n] = m
        previous = m.translation + desired * b.length
    return mats, [n for n in changed if n != 'wrist.R']

def run(bpy,out,e):
 validate(e)
 from mathutils import Matrix,Vector
 scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];bones=rig.data.bones;names=list(bones.keys())
 marker=rig.get('rein441_phase')
 if marker and not (marker=='static' and e['phase']=='transfer'):raise ValueError('REIN441_REAPPLY')
 failure=load('nihang_spear436').failure_tools();context=failure.native_context(out,__file__)
 # Validate this donor's actual native bilateral correspondence and palmar
 # precurve independently of the failed right posed fingers.
 across=(bones['finger2-1.R'].head_local-bones['finger5-1.R'].head_local).normalized();long=(bones['finger3-1.R'].head_local-bones['wrist.R'].head_local).normalized();palm=across.cross(long).normalized()
 native_cues=[]
 for digit in range(2,6):
  a=bones[f'finger{digit}-1.R'];b=bones[f'finger{digit}-2.R'];cue=((b.tail_local-b.head_local).normalized()-(a.tail_local-a.head_local).normalized()).dot(palm);native_cues.append(cue)
  if cue<.05:raise ValueError('REIN441_NATIVE_PALM_CUE')
 reins=sorted([o for o in bpy.data.objects if o.name.startswith('leader supported rein292')],key=lambda x:x.name)
 if len(reins)!=2 or any(o.type!='CURVE' or len(o.data.splines)!=1 or len(o.data.splines[0].points)<10 for o in reins):raise ValueError('REIN441_REIN_TOPOLOGY')
 def sig():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
 frames=list(range(252,392));editframes=frames if e['phase']=='transfer' else [333];saved={};desired={}
 for f in frames:
  scene.frame_set(f);bpy.context.view_layer.update();old={n:rig.pose.bones[n].matrix.copy() for n in names};paths=[[o.matrix_world@Vector(p.co[:3]) for p in o.data.splines[0].points] for o in reins]
  saved[f]=dict(bones=old,horse=sig(),pole=pole.matrix_world.copy(),paths=paths)
  if f in editframes:desired[f],changed=pose(old,bones,e)
 if marker=='static':
  incoming=saved[333]['bones'];error=max(abs(incoming[n][i][j]-desired[333][n][i][j]) for n in changed for i in range(4) for j in range(4))
  failure.write_guard(out,context,'REIN441_SOURCE_FORM','before_transfer',dict(pose=dict(value=error,threshold=1e-5,frame=333,entity='qualified right hand',expected='incoming static target',actual='same reset-rest target from frozen wrist',space='matrix entries')))
  if error>1e-5:raise ValueError('REIN441_SOURCE_FORM_MISMATCH')
 failure.atomic_json(out/'rein441-target.json',dict(schema=1,context=context,recipe=e,native_palmar_cues=native_cues,desired={str(f):{n:[list(r) for r in desired[f][n]] for n in changed} for f in editframes}))
 rows,prediction=load('nihang_spear436').bake_channels(bones,desired,editframes,changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
 for n in changed:
  pb=rig.pose.bones[n];pb.rotation_mode='QUATERNION'
  for i,prop in enumerate(('location','rotation_quaternion','scale')):
   if e['phase']=='transfer':replace(rig,pb.path_from_id()+'.'+prop,[row[i] for row in rows[n]],editframes,bpy)
   else:setattr(pb,prop,rows[n][0][i]);pb.keyframe_insert(prop,frame=333)
 # Regenerate only the hand-end third of each rein from the untouched prefix.
 # Both straps enter between ring/little fingers and emerge under thumb/index.
 newpaths={o.name:[] for o in reins};prefix_starts=[]
 for f in editframes:
  scene.frame_set(f);bpy.context.view_layer.update();mapping=rig.matrix_world@rig.pose.bones['wrist.R'].matrix@bones['wrist.R'].matrix_local.inverted();ax=(mapping.to_3x3()@across).normalized();pa=(mapping.to_3x3()@palm).normalized()
  world=lambda n:rig.matrix_world@rig.pose.bones[n+'.R'].head
  entry=(world('finger4-2')+world('finger5-2'))*.5+pa*.003
  exit=(world('finger2-2')+world('finger1-3'))*.5
  for sign,o,path in zip((-1,1),reins,saved[f]['paths']):
   start=max(len(path)-6,math.ceil(len(path)*.65));prefix_starts.append(start);new=[p.copy() for p in path];anchor=path[start-1];count=len(path)-start
   for j in range(count):
    u=(j+1)/count
    if u<.6:new[start+j]=anchor.lerp(entry+ax*(sign*.002),u/.6)
    else:new[start+j]=(entry+ax*(sign*.002)).lerp(exit+ax*(sign*.002),(u-.6)/.4)
   inv=o.matrix_world.inverted();newpaths[o.name].append([[*(inv@p),1.] for p in new])
 for o in reins:
  if e['phase']=='static':
   for p,co in zip(o.data.splines[0].points,newpaths[o.name][0]):p.co=co;p.keyframe_insert('co',frame=333)
  else:
   for i in range(len(o.data.splines[0].points)):
    replace(o.data,f'splines[0].points[{i}].co',[row[i] for row in newpaths[o.name]],editframes,bpy)
 worst={k:None for k in ('pose','frozen','pole')};prefix_worst=0.;horse_bad=None
 for f in frames:
  scene.frame_set(f);bpy.context.view_layer.update()
  if sig()!=saved[f]['horse']:horse_bad=f
  for n in names:
   actual=rig.pose.bones[n].matrix
   if f in editframes:worst['pose']=failure.maximum(worst['pose'],failure.matrix_error(actual,desired[f][n],f,n))
   if n not in changed:worst['frozen']=failure.maximum(worst['frozen'],failure.matrix_error(actual,saved[f]['bones'][n],f,n))
  worst['pole']=failure.maximum(worst['pole'],failure.matrix_error(pole.matrix_world,saved[f]['pole'],f,pole.name))
  for o,path in zip(reins,saved[f]['paths']):
   start=max(len(path)-6,math.ceil(len(path)*.65))
   for i in range(start):prefix_worst=max(prefix_worst,(o.matrix_world@Vector(o.data.splines[0].points[i].co[:3])-path[i]).length)
 metrics={k:dict(v,threshold=1e-5,space='native matrix entries') for k,v in worst.items()};metrics['horse']=dict(value=int(horse_bad is not None),threshold=0,frame=horse_bad or frames[-1],entity='horse.rig',expected='exact source float32 signatures',actual='mismatch' if horse_bad else 'exact source signatures',space='matrices across140frames');metrics['rein_prefix']=dict(value=prefix_worst,threshold=1e-5,frame=333,entity='rein bit-end prefix',expected='unchanged',actual=prefix_worst,space='world meters; maximum all140frames')
 failure.write_guard(out,context,'REIN441_PRESERVATION','post_bake',metrics)
 if horse_bad or prefix_worst>1e-5 or any(x['value']>1e-5 for x in worst.values()):raise ValueError('REIN441_PRESERVATION')
 rig['rein441_phase']=e['phase'];scene.frame_set(333);bpy.context.view_layer.update();load('nihang_hand433').run(bpy,out,dict(kind='mounted_hand433_control',target='mounted leader',state='inspect',side='BOTH'))
 failure.atomic_json(out/'rein441.json',dict(schema=1,context=context,recipe=e,changed=changed,prediction=prediction,guard=metrics,frames=frames,editframes=editframes,scope='Actual target/guards; whole grasp/contact skin and source-visible defects require independent image review. No motion/whole leader acceptance.'))
 return dict(report='rein441.json',phase=e['phase'])

VIEWS={'rein441_R_A','rein441_R_B','rein441_R_edge','rein441_R_chain','rein441_R_reverse_chain'}
def camera(bpy,view):
 if view not in VIEWS:raise ValueError('REIN441_VIEW')
 if not view.endswith('_chain'):
  hand=load('nihang_hand433');cam=hand.camera(bpy,view.replace('rein441_','hand433_'))
  # Re-link the two actual evaluated reins beside the isolated actual hand.
  # The unchanged hand433cleanup restores every original membership afterwards.
  for ob in bpy.data.objects:
   if ob.name.startswith('leader supported rein292'):bpy.context.scene.collection.objects.link(ob)
  return cam
 from mathutils import Vector
 rig=bpy.data.objects['MF coherent Nihang rig'];root=bpy.data.objects['mounted leader'];s=rig.matrix_world@rig.pose.bones['upperarm01.R'].head;w=rig.matrix_world@rig.pose.bones['wrist.R'].head;target=(s+w)*.5
 data=bpy.data.cameras.new('441 right supported arm control');data.type='ORTHO';data.ortho_scale=.9;cam=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(cam);cam.location=target+root.matrix_world.to_quaternion()@Vector((-1.4,.9 if view=='rein441_R_reverse_chain' else -.9,.4));cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();return cam
