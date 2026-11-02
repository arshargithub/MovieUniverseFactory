"""Reference side-drop, ground strike and entry to hoist. No artistic self-pass."""
import importlib.util,math
from pathlib import Path
import numpy as np
KIND='mounted_spear471'
SOURCE_SHA='7bb614b81720dbfa3d1ca3b3000d7421eb274f24215ed898f0cd147f79310ae0'
FRAMES=tuple(range(252,392))
SOURCE_GUARD='SPEAR471_SOURCE';SOURCE_DEFINITION={'source_valid':0}
GUARD='SPEAR471_PRESERVATION'
DEFINITION=dict(pose=1e-5,frozen=1e-5,horse=0,segments=1e-5,local_hand=1e-5,grasp=1e-5,outside=1e-5,reins=1e-5,
                forward_ratio=.2,forward_overshoot=.01,side_lateral_ratio=.55,drop_shortfall=1e-5,grip_shift_abs=.45,ground_error=.01,pole_tilt=.174,flag_actor=0,flag_horse=0,flag_pole=0,new_cache=0,pins=.006,stretch=1.7)

def validate(e):
 if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'inspect','drop'}:raise ValueError('SPEAR471_SCOPE')
 return e

def q(t):
 t=float(np.clip(t,0,1));return t*t*t*(10-15*t+6*t*t)

def sample_time(f):
 return 289+(f-276)*14/27 if 276<=f<=303 else float(f)

def forward_goal(f,initial,current):
 if f<=276 or f>=324:return current
 if f<=303:return initial*(1-q((f-276)/27))
 return current*q((f-307)/17)

def side_angle(horizontal,forward,left,goal):
 v=np.array(horizontal,float);F=np.array(forward,float);L=np.array(left,float);r=float(np.linalg.norm(v));g=float(np.clip(goal,-r,r));target=L*math.sqrt(max(0,r*r-g*g))+F*g
 return math.atan2(float(np.cross(v,target)[2]),float(np.dot(v,target)))

def forward_ratio(sh,el,wr,axis=(0,-1,0)):
 sh,el,wr=[np.array(a,float) for a in (sh,el,wr)];reach=np.linalg.norm(el-sh)+np.linalg.norm(wr-el)
 return max(0.,float(np.dot(wr-sh,np.array(axis,float))))/float(reach)

def load(name):
 s=importlib.util.spec_from_file_location('spear471_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def ground(bpy,scene,point):
 from mathutils import Vector
 origin=Vector(point)+Vector((0,0,5));dg=bpy.context.evaluated_depsgraph_get()
 for _ in range(64):
  ok,hit,normal,idx,ob,mx=scene.ray_cast(dg,origin,Vector((0,0,-1)),distance=50)
  if not ok:break
  if ob.type=='MESH' and any(k in ob.name.lower() for k in ('hill','mound','terrain','ground','plateau','packed farm track')) and sorted(ob.dimensions)[1]>2:return float(hit.z)
  origin=hit-Vector((0,0,.001))
 raise ValueError('SPEAR471_GROUND_OWNER')

def run(bpy,out,e):
 validate(e)
 from mathutils import Matrix,Vector,Quaternion
 h=load('nihang_spear469');fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__)
 scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];shaft=bpy.data.objects['leader spear shaft']
 ok=rig.get('spear469_carry')==1 and rig.get('rein467_start')=='follow-d' and not rig.get('spear471_drop')
 ok=ok and (ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect' else rig.get('spear471_origin')==SOURCE_SHA)
 fail.write_guard(out,ctx,SOURCE_GUARD,'before_authoring',dict(source_valid=dict(value=int(not ok),threshold=0,frame=303,entity='Exact412or admitted471inspection',expected=SOURCE_SHA,actual=ctx['source']['sha256'],space='source lineage')))
 if not ok:raise ValueError('SPEAR471_SOURCE')
 names=list(rig.data.bones.keys());changed=[n for n in names if n.endswith('.L') and n.startswith(('upperarm','lowerarm','wrist','finger','metacarpal'))];parent=rig.data.bones['upperarm01.L'].parent.name
 reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')]
 if len(reins)!=2:raise ValueError('SPEAR471_REIN_OWNERS')
 def sig():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
 saved={}
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update();saved[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},pole=pole.matrix_world.copy(),world=rig.matrix_world.copy(),horse=sig(),reins={o.name:np.asarray([list(o.matrix_world@Vector(p.co[:3])) for p in o.data.splines[0].points]) for o in reins})
 sampled={}
 for f in FRAMES:
  t=sample_time(f)
  if t==f:sampled[f]=dict(bones=saved[f]['bones'],pole=saved[f]['pole']);continue
  scene.frame_set(int(t),subframe=t-int(t));bpy.context.view_layer.update();D=saved[f]['bones'][parent]@rig.pose.bones[parent].matrix.inverted();mats={n:m.copy() for n,m in saved[f]['bones'].items()}
  for n in changed:mats[n]=D@rig.pose.bones[n].matrix
  sampled[f]=dict(bones=mats,pole=saved[f]['world']@D@rig.matrix_world.inverted()@pole.matrix_world)
 scene.frame_set(303);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();ev=shaft.evaluated_get(dg);mesh=ev.to_mesh()
 try:points=[saved[303]['pole'].inverted()@(ev.matrix_world@v.co) for v in mesh.vertices]
 finally:ev.to_mesh_clear()
 zmin=min(v.z for v in points);bottom=[v.copy() for v in points if v.z<=zmin+.002]
 if not bottom:raise ValueError('SPEAR471_SHAFT_BUTT')
 transforms={};previews=[]
 def axes(f):
  M=saved[f]['world'];F=M.to_3x3()@Vector((0,-1,0));F.z=0;F.normalize();L=Vector((0,0,1)).cross(F).normalized();return F,L
 for f in FRAMES:
  M=saved[f]['world'];old=sampled[f];S=M@old['bones']['upperarm01.L'].translation;W=M@old['bones']['wrist.L'].translation;F,L=axes(f)
  initial=M.to_3x3()@(saved[276]['bones']['wrist.L'].translation-saved[276]['bones']['upperarm01.L'].translation);v=W-S;v.z=0
  ang=side_angle(v,F,L,forward_goal(f,float(initial.dot(F)),float(v.dot(F)))) if 276<f<324 else 0.
  T=Matrix.Translation(S)@Matrix.Rotation(ang,4,'Z')@Matrix.Translation(-S);transforms[f]=T
 # Direct the nearly extended arm DOWN beside the hip, not merely sideways
 # at its previous elevation. A fixed lower grasp station fits the same spear
 # to this pose without sliding a closed fist or bending the wrist.
 F,L=axes(303);M=saved[303]['world'];S=M@sampled[303]['bones']['upperarm01.L'].translation
 W=transforms[303]@(M@sampled[303]['bones']['wrist.L'].translation);v=W-S
 sh,el,wr=[sampled[303]['bones'][n].translation for n in ['upperarm01.L','lowerarm01.L','wrist.L']]
 reach=((M@el)-(M@sh)).length+((M@wr)-(M@el)).length
 radial=math.hypot(v.dot(L),v.z);wanted=.4*reach
 if wanted>=radial or v.z>=0:raise ValueError('SPEAR471_SIDE_REACH')
 pitch=math.asin(wanted/radial)-math.atan2(v.dot(L),-v.z)
 fixedT=Matrix.Translation(S)@Matrix.Rotation(pitch,4,F)@Matrix.Translation(-S)@transforms[303]
 fixedW=fixedT@(M@sampled[303]['bones']['wrist.L'].translation);fixedP=fixedT@sampled[303]['pole'];up=(fixedP.to_3x3()@Vector((0,0,1))).normalized().rotation_difference(Vector((0,0,1)))
 upright=Matrix.Translation(fixedW)@up.to_matrix().to_4x4()@Matrix.Translation(-fixedW)
 def plane_error(shift):
  P=upright@fixedP@Matrix.Translation((0,0,shift));point=min((P@v for v in bottom),key=lambda v:v.z)
  return point.z-ground(bpy,scene,point)-.004
 lo,hi=-.45,.45;a,b=plane_error(lo),plane_error(hi)
 if a*b>0:
  fail.atomic_json(out/'spear471-proposal-failure.json',dict(reason='fixed station cannot meet terrain inside bound',pitch_degrees=math.degrees(pitch),bracket=[lo,hi],ground_errors=[a,b],shoulder=list(S),proposed_wrist=list(fixedT@(M@sampled[303]['bones']['wrist.L'].translation)),arm_reach=reach,scope='Inspection failure only, no arm changes'))
  raise ValueError('SPEAR471_FIXED_STATION_GROUND_BRACKET')
 for _ in range(24):
  mid=(lo+hi)/2;value=plane_error(mid)
  if a*value<=0:hi=mid;b=value
  else:lo=mid;a=value
 shift=(lo+hi)/2;desired={};poles={}

 for f in FRAMES:
  old=sampled[f];M=saved[f]['world'];F,_=axes(f);S=M@old['bones']['upperarm01.L'].translation
  w=q((f-276)/27)*(1-q((f-307)/17));T=Matrix.Translation(S)@Matrix.Rotation(pitch*w,4,F)@Matrix.Translation(-S)@transforms[f]
  A=M.inverted()@T@M;target={n:m.copy() for n,m in saved[f]['bones'].items()}
  for n in changed:target[n]=A@old['bones'][n]
  # Keep the pole upright through the planted side stroke. Reorient the
  # whole closed hand around its wrist, never the fingers or the hand position.
  # Actual cuff/wrist articulation must pass revealing views before motion.
  preP=T@old['pole'];W=M@target['wrist.L'].translation
  rot=(preP.to_3x3()@Vector((0,0,1))).normalized().rotation_difference(Vector((0,0,1)))
  rot=Quaternion((1,0,0,0)).slerp(rot,w)
  U=M.inverted()@Matrix.Translation(W)@rot.to_matrix().to_4x4()@Matrix.Translation(-W)@M
  for n in changed:
   if n.startswith(('wrist','finger','metacarpal')):target[n]=U@target[n]
  desired[f]=target
  # The retimed source's interpolated pole/grip has small frame-local drift.
  # Bind the new shaft to the ACTUAL frame's original grip, preserving its
  # relation exactly instead of inheriting a fractional source-clock mismatch.
  H=saved[f]['pole'].inverted()@M@saved[f]['bones']['wrist.L']
  poles[f]=M@target['wrist.L']@H.inverted()@Matrix.Translation((0,0,shift));sh,el,wr=[target[n].translation for n in ['upperarm01.L','lowerarm01.L','wrist.L']]
  previews.append(dict(frame=f,sample_time=sample_time(f),shoulder=list(sh),elbow=list(el),wrist=list(wr),forward_ratio=forward_ratio(sh,el,wr),pitch_weight=w,pole_axis_world=list((poles[f].to_3x3()@Vector((0,0,1))).normalized())))
 if e['phase']=='inspect':
  rig['spear471_origin']=SOURCE_SHA;scene.frame_set(303);bpy.context.view_layer.update()
  vals={k:dict(value=0,threshold=v,frame=303,entity='Read-only inspection; authored metrics not applicable',expected=0,actual=0,space='source/pose inspection only') for k,v in DEFINITION.items()}
  for key,chosen in [('pose',changed),('frozen',[n for n in names if n not in changed])]:
   z=None
   for n in chosen:z=fail.maximum(z,fail.matrix_error(rig.pose.bones[n].matrix,saved[303]['bones'][n],303,n))
   vals[key]=dict(z,threshold=DEFINITION[key],space='Actual unchanged source matrices at303')
  vals['horse'].update(value=int(sig()!=saved[303]['horse']),entity='Actual unchanged source horse at303')
  fail.write_guard(out,ctx,GUARD,'inspection_preservation',vals);fail.atomic_json(out/'spear471.json',dict(context=ctx,phase='inspect',guard=vals,source_303={n:list(saved[303]['bones'][n].translation) for n in ['upperarm01.L','lowerarm01.L','wrist.L']},source_forward_ratio=forward_ratio(*[saved[303]['bones'][n].translation for n in ['upperarm01.L','lowerarm01.L','wrist.L']]),pitch_degrees=math.degrees(pitch),fixed_grip_shift=shift,predicted=previews,scope='Proposed mathematical path/source inspection, not actual posed/native art.'));return dict(report='spear471.json')
 bake=load('nihang_spear436').bake_channels;replace=load('nihang_plant431').replace_curves;rows,prediction=bake(rig.data.bones,desired,list(FRAMES),changed,Matrix.LocRotScale)
 for n in changed:
  rig.pose.bones[n].rotation_mode='QUATERNION'
  for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,rig.pose.bones[n].path_from_id()+'.'+prop,[a[j] for a in rows[n]],list(FRAMES),bpy)
 if pole.parent or len(pole.constraints):raise ValueError('SPEAR471_POLE_OWNER')
 pr=[];prev=None
 for f in FRAMES:
  l,r,s=poles[f].decompose();r.normalize()
  if prev is not None and r.dot(prev)<0:r.negate()
  prev=r.copy();pr.append((l,r,s))
 pole.rotation_mode='QUATERNION'
 for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(pole,prop,[a[j] for a in pr],list(FRAMES),bpy)
 worst={k:None for k in DEFINITION if not k.startswith('flag_') and k not in {'new_cache','pins','stretch'}}
 def track(k,v):worst[k]=fail.maximum(worst[k],v)
 records=[]
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update();old=saved[f];now={n:rig.pose.bones[n].matrix for n in names}
  for n in names:
   track('pose' if n in changed else 'frozen',fail.matrix_error(now[n],desired[f][n],f,n))
   if f<=275 or f>=324:track('outside',fail.matrix_error(now[n],old['bones'][n],f,n))
  inv=now['wrist.L'].inverted();oi=old['bones']['wrist.L'].inverted()
  for n in changed:
   if n.startswith(('wrist','finger','metacarpal')):track('local_hand',fail.matrix_error(inv@now[n],oi@old['bones'][n],f,n))
  for a,z in [('upperarm01.L','lowerarm01.L'),('lowerarm01.L','wrist.L')]:
   before=(old['bones'][z].translation-old['bones'][a].translation).length;after=(now[z].translation-now[a].translation).length;track('segments',dict(value=abs(after-before),frame=f,entity=a,expected=before,actual=after))
  track('horse',dict(value=int(sig()!=old['horse']),frame=f,entity='horse',expected=0,actual=0))
  H0=Matrix.Translation((0,0,-shift))@old['pole'].inverted()@old['world']@old['bones']['wrist.L'];track('grasp',fail.matrix_error(pole.matrix_world.inverted()@rig.matrix_world@now['wrist.L'],H0,f,'shaft-local grasp'))
  if f<=275 or f>=324:track('outside',fail.matrix_error(pole.matrix_world,old['pole']@Matrix.Translation((0,0,shift)),f,pole.name))
  for ob in reins:
   pts=np.asarray([list(ob.matrix_world@Vector(p.co[:3])) for p in ob.data.splines[0].points]);v=float(np.max(np.abs(pts-old['reins'][ob.name])));track('reins',dict(value=v,frame=f,entity=ob.name,expected=0,actual=v))
  sh,el,wr=[now[n].translation for n in ['upperarm01.L','lowerarm01.L','wrist.L']];M=rig.matrix_world;F,_=axes(f);ratio=forward_ratio(M@sh,M@el,M@wr,F)
  if 276<=f<=303:
   initial=M.to_3x3()@(saved[276]['bones']['wrist.L'].translation-saved[276]['bones']['upperarm01.L'].translation);reach=((M@el)-(M@sh)).length+((M@wr)-(M@el)).length;over=max(0.,float(((M@wr)-(M@sh)).dot(F)-initial.dot(F)))/reach;track('forward_overshoot',dict(value=over,frame=f,entity='World horizontal forward distance beyond initial carry / reach',expected=0,actual=over))
  if 300<=f<=306:track('forward_ratio',dict(value=ratio,frame=f,entity='Actual wrist fore/aft distance / arm reach',expected='Alongside torso/hip, not forward',actual=ratio))
  if f==303:
   axis=(pole.matrix_world.to_3x3()@Vector((0,0,1))).normalized();tilt=axis.angle(Vector((0,0,1)));track('pole_tilt',dict(value=tilt,frame=f,entity='Actual planted shaft versus gravity',expected='upright, max10degrees',actual=math.degrees(tilt)))
   F,L=axes(f);reach=((M@el)-(M@sh)).length+((M@wr)-(M@el)).length;lateral=abs(float(((M@wr)-(M@sh)).dot(L)))/reach;track('side_lateral_ratio',dict(value=lateral,frame=f,entity='Hand lateral reach at side plant',expected=.4,actual=lateral));start=saved[276]['world']@saved[276]['bones']['wrist.L'].translation;drop=(start.z-(M@wr).z)/reach;track('drop_shortfall',dict(value=max(0.,.4-drop),frame=f,entity='Visible wrist lowering normalized by arm reach',expected='at least0.4reach',actual=drop));track('grip_shift_abs',dict(value=abs(shift),frame=f,entity='One fixed shaft-local grasp placement, no animated sliding',expected='at most.45world/local shaft units',actual=shift))
   p=min((pole.matrix_world@v for v in bottom),key=lambda v:v.z);err=abs(p.z-ground(bpy,scene,p)-.004);track('ground_error',dict(value=err,frame=f,entity='Actual shaft butt / supported earth',expected=.004,actual=p.z-ground(bpy,scene,p)))
  records.append(dict(frame=f,sample_time=sample_time(f),wrist=list(wr),shoulder=list(sh),elbow=list(el),forward_ratio=ratio))
 cloth,provenance=h.refresh_flag(bpy,scene,rig,horse,pole,out)
 vals={k:dict(v or dict(value=0,frame=303,entity='unchanged',expected=0,actual=0),threshold=DEFINITION[k],space='rig/world matrices; dimensionless forward ratio; radians pole tilt; native/world ground units') for k,v in worst.items()};vals.update({k:dict(value=v,threshold=DEFINITION[k],frame=303,entity='Current-input flag',expected=DEFINITION[k],actual=v,space='source signatures;metres;edge ratio') for k,v in cloth.items()})
 fail.write_guard(out,ctx,GUARD,'post_authoring',vals);clearance=load('nihang_hand433').horse_clearance454(bpy,scene,[276,289,296,300,303,307,314,318],side='L',resolve_winding=True)
 fail.atomic_json(out/'spear471.json',dict(context=ctx,phase='drop',guard=vals,records=records,pitch_degrees=math.degrees(pitch),fixed_grip_shift=shift,prediction=prediction,cloth=provenance,clearance=clearance,scope='Slower side-drop and ground plant/hoist entry only. Horse/right/reins frozen, no art/AVapproval.'))
 if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('SPEAR471_GUARD')
 if any(not r['closed_manifold'] or r['consistent_inside_over_3mm'] or r['unresolved_after_winding'] for r in clearance['rows']):raise ValueError('SPEAR471_HAND_HORSE')
 rig['spear471_drop']=1;scene.frame_set(303);bpy.context.view_layer.update();return dict(report='spear471.json')
