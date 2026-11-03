"""Prepared continuous grasp field; inspect preserves form, transfer consumes it."""
import hashlib,importlib.util,json,math
from pathlib import Path
import numpy as np
KIND='mounted_grip475_field';SOURCE_SHA='2f13b4c76e107bd314e94876912861f942058ba3e5276e83c197ed540f6db279';FRAMES=tuple(range(252,392));TEXT='475 prepared numeric grasp field DATA.json'
SOURCE_GUARD='FIELD475_SOURCE';SOURCE_DEFINITION=dict(source_valid=0)
GUARD='FIELD475_PRESERVATION';DEFINITION=dict(pose=1e-5,frozen=1e-5,horse=0,reins=1e-5,segments=1e-5,pole_pose=1e-5,arm_lengths=1e-5)
QUALITY='FIELD475_CONTACT';QUALITY_DEFINITION=dict(shaft_penetration=.003,hand_horse_inside=0,ground_penetration=.003,wrist_bend=1.05)
def validate(e):
 if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'inspect','transfer'}:raise ValueError('FIELD475_SCOPE')
 return e
def load(n):
 sp=importlib.util.spec_from_file_location('field475_'+n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def elbow_support(s,e,w,nw,h,maximum=.08):
 s,e,w,nw,h=map(lambda x:np.asarray(x,float),(s,e,w,nw,h));l1=np.linalg.norm(e-s);l2=np.linalg.norm(w-e);d=np.linalg.norm(nw-s)
 if d>l1+l2+1e-6 or d<abs(l1-l2)-1e-6 or d<1e-7:raise ValueError('FIELD475_SUPPORT_UNREACHABLE')
 u=(nw-s)/d;a=(l1*l1-l2*l2+d*d)/(2*d);c=s+a*u;r=math.sqrt(max(0,l1*l1-a*a));v=e-c;v-=u*np.dot(v,u)
 if r<1e-6 or np.linalg.norm(v)<1e-7:return c
 v/=np.linalg.norm(v);q=nw-h/np.linalg.norm(h)*l2-c;q-=u*np.dot(q,u)
 if np.linalg.norm(q)<1e-7:return c+r*v
 q/=np.linalg.norm(q);angle=math.atan2(float(u@np.cross(v,q)),float(v@q));bound=2*math.asin(min(1,maximum/(2*r)));angle=bound*math.tanh(angle/max(bound,1e-7));rot=v*math.cos(angle)+np.cross(u,v)*math.sin(angle);return c+r*rot

def twist_angle(A,B,axis):
 D=np.asarray(axis,float);D/=np.linalg.norm(D);A=np.asarray(A,float);B=np.asarray(B,float);s=c=0.
 for i in range(3):
  a=A[:,i]-D*(D@A[:,i]);b=B[:,i]-D*(D@B[:,i]);s+=D@np.cross(a,b);c+=a@b
 return math.atan2(float(s),float(c))

def run(bpy,out,e):
 validate(e)
 from mathutils import Matrix,Vector
 fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];B=rig.data.bones;horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];body=bpy.data.objects['MF coherent Nihang body'];shaft=bpy.data.objects['leader spear shaft'];valid=rig.get('thumb475_static')==1 and not rig.get('field475_applied') and (ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect' else rig.get('field475_origin')==SOURCE_SHA)
 fail.write_guard(out,ctx,SOURCE_GUARD,'source',dict(source_valid=dict(value=int(not valid),threshold=0,frame=303,entity='Exact thumb423form or unchanged field inspection',expected=SOURCE_SHA,actual=ctx['source']['sha256'],space='source')))
 if not valid:raise ValueError('FIELD475_SOURCE')
 names=list(B.keys());hand=[n for n in names if n.endswith('.L') and n.startswith(('wrist','finger','metacarpal'))];arm=['upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L'];changed=arm+hand;reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')];old={}
 def hs():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update();old[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},world=rig.matrix_world.copy(),horse=hs(),pole=pole.matrix_world.copy(),reins={o.name:np.asarray([list(o.matrix_world@Vector(p.co[:3])) for p in o.data.splines[0].points]) for o in reins})
 if e['phase']=='inspect':
  t=old[303];H=t['world']@t['bones']['wrist.L'];relative={n:H.inverted()@t['world']@t['bones'][n] for n in hand};poleRel=H.inverted()@t['pole'];poleRot=t['pole'].to_quaternion();handRot=H.to_quaternion();handScale=H.to_scale();hdir=(H.inverted()@(t['world']@t['bones']['finger3-1.L'].translation)).normalized();field={};records=[]
  scene.frame_set(303);bpy.context.view_layer.update();ob=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ob.to_mesh()
  try:points=[t['pole'].inverted()@ob.matrix_world@v.co for v in me.vertices];zmin=min(p.z for p in points);butt=[p for p in points if p.z<zmin+.002]
  finally:ob.to_mesh_clear()
  for f in FRAMES:
   scene.frame_set(f);bpy.context.view_layer.update();r=old[f];M=r['world'];base=r['bones'];q=r['pole'].to_quaternion()@poleRot.inverted()@handRot;W=M@base['wrist.L'].translation;HH=Matrix.LocRotScale(W,q,handScale);PP=HH@poleRel;p=min((PP@v for v in butt),key=lambda x:x.z);g=load('nihang_spear471').ground(bpy,scene,p);lift=max(0,g+.004-p.z);W.z+=lift;HH.translation=W;PP=HH@poleRel;nw=M.inverted()@W;s=base['upperarm01.L'].translation;oe=base['lowerarm01.L'].translation;ow=base['wrist.L'].translation;hd=(M.inverted().to_3x3()@HH.to_3x3()@hdir).normalized();
   try:ne=Vector(elbow_support(s,oe,ow,nw,hd))
   except ValueError as ex:
    fail.atomic_json(out/'field475.json',dict(context=ctx,phase='inspect',failed_frame=f,error=str(ex),records=records,source_shoulder=list(s),source_elbow=list(oe),source_wrist=list(ow),requested_wrist=list(nw)));raise
   mats={n:m.copy() for n,m in base.items()}
   for stems,a,z,na,nz in [(arm[:2],s,oe,s,ne),(arm[2:],oe,ow,ne,nw)]:
    delta=Matrix.Translation(na)@(z-a).normalized().rotation_difference((nz-na).normalized()).to_matrix().to_4x4()@Matrix.Translation(-a)
    for n in stems:mats[n]=delta@base[n]
   neutral=mats['lowerarm01.L']@B['lowerarm01.L'].matrix_local.inverted()@B['wrist.L'].matrix_local;desiredW=M.inverted()@HH;D=(nw-ne).normalized();roll=twist_angle(np.array(neutral.to_quaternion().to_matrix()),np.array(desiredW.to_quaternion().to_matrix()),np.array(D));A=Matrix.Translation(ne)@Matrix.Rotation(roll,4,D)@Matrix.Translation(-ne)
   for n in arm[2:]:mats[n]=A@mats[n]
   for n in hand:mats[n]=M.inverted()@HH@relative[n]
   neutral=mats['lowerarm01.L']@B['lowerarm01.L'].matrix_local.inverted()@B['wrist.L'].matrix_local;bend=neutral.to_quaternion().rotation_difference(mats['wrist.L'].to_quaternion()).angle
   field[str(f)]=dict(bones={n:[list(a) for a in mats[n]] for n in changed},pole=[list(a) for a in PP]);records.append(dict(frame=f,lift=lift,wrist_bend=bend,forearm_roll_degrees=math.degrees(roll),elbow_displacement=(ne-oe).length))
  ready=max(x['lift'] for x in records)<=.04 and max(x['wrist_bend'] for x in records)<=1.05 and max(abs(x['forearm_roll_degrees']) for x in records)<=110
  data=dict(source_sha=SOURCE_SHA,frames=list(FRAMES),changed=changed,field=field,records=records,numeric_admissible=ready,scope='Prepared numeric field only; no posed motion/art approval. Bounded8cm elbow support,4cm ground correction; original clocks retained.');raw=json.dumps(data,separators=(',',':'));text=bpy.data.texts.get(TEXT) or bpy.data.texts.new(TEXT);text.clear();text.write(raw);rig['field475_origin']=SOURCE_SHA;rig['field475_digest']=hashlib.sha256(raw.encode()).hexdigest();scene.frame_set(303);bpy.context.view_layer.update();fail.atomic_json(out/'field475.json',dict(context=ctx,phase='inspect',numeric_admissible=ready,records=records,max_lift=max(x['lift'] for x in records),max_wrist_degrees=math.degrees(max(x['wrist_bend'] for x in records)),max_forearm_correction=max(abs(x['forearm_roll_degrees']) for x in records),scope=data['scope']));return dict(report='field475.json')
 raw=bpy.data.texts[TEXT].as_string()
 if hashlib.sha256(raw.encode()).hexdigest()!=rig.get('field475_digest'):raise ValueError('FIELD475_DATA_CHANGED')
 data=json.loads(raw)
 if data.get('source_sha')!=SOURCE_SHA or data.get('frames')!=list(FRAMES) or data.get('changed')!=changed or data.get('numeric_admissible') is not True:raise ValueError('FIELD475_UNQUALIFIED_FIELD')
 desired={f:{n:m.copy() for n,m in old[f]['bones'].items()} for f in FRAMES}
 for f in FRAMES:
  for n in changed:desired[f][n]=Matrix(data['field'][str(f)]['bones'][n])
 rows,prediction=load('nihang_spear436').bake_channels(B,desired,list(FRAMES),changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
 for n in changed:
  rig.pose.bones[n].rotation_mode='QUATERNION'
  for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,rig.pose.bones[n].path_from_id()+'.'+prop,[a[j] for a in rows[n]],list(FRAMES),bpy)
 poses=[];prev=None
 for f in FRAMES:
  l,q,scale=Matrix(data['field'][str(f)]['pole']).decompose()
  if prev is not None and q.dot(prev)<0:q.negate()
  prev=q.copy();poses.append((l,q,scale))
 pole.rotation_mode='QUATERNION'
 for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(pole,prop,[x[j] for x in poses],list(FRAMES),bpy)
 worst={k:None for k in DEFINITION}
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update()
  for n in names:
   k='pose' if n in changed else 'frozen';worst[k]=fail.maximum(worst[k],fail.matrix_error(rig.pose.bones[n].matrix,desired[f][n],f,n))
  worst['pole_pose']=fail.maximum(worst['pole_pose'],fail.matrix_error(pole.matrix_world,Matrix(data['field'][str(f)]['pole']),f,'Authored shaft field'))
  for a,z in [('upperarm01.L','lowerarm01.L'),('lowerarm01.L','wrist.L')]:
   expected=(old[f]['bones'][z].translation-old[f]['bones'][a].translation).length;actual=(rig.pose.bones[z].head-rig.pose.bones[a].head).length;worst['arm_lengths']=fail.maximum(worst['arm_lengths'],dict(value=abs(actual-expected),frame=f,entity=a+' to '+z,expected=expected,actual=actual))
  worst['horse']=fail.maximum(worst['horse'],dict(value=int(hs()!=old[f]['horse']),frame=f,entity='Accepted horse',expected=0,actual=0))
  for ob in reins:
   p=np.asarray([list(ob.matrix_world@Vector(v.co[:3])) for v in ob.data.splines[0].points]);v=float(np.max(np.abs(p-old[f]['reins'][ob.name])));worst['reins']=fail.maximum(worst['reins'],dict(value=v,frame=f,entity=ob.name,expected=0,actual=v))
  for j in range(1,6):
   for i in [2,3]:
    n=f'finger{j}-{i}.L';parent=B[n].parent.name;v=abs((rig.pose.bones[n].head-rig.pose.bones[parent].head).length-(B[n].head_local-B[parent].head_local).length);worst['segments']=fail.maximum(worst['segments'],dict(value=v,frame=f,entity=n,expected=0,actual=v))
 vals={k:dict(v,threshold=DEFINITION[k],space='Actual native pose/frozen/segment or world curve') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'post_bake',vals)
 if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('FIELD475_PRESERVATION')
 # Real evaluated hand/shaft and horse controls across every authored frame.
 groups={g.index for g in body.vertex_groups if g.name.endswith('.L') and g.name.startswith(('wrist','finger','metacarpal'))};contacts=[];maxpen=0.;maxground=0.
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();ob=shaft.evaluated_get(dg);me=ob.to_mesh()
  try:pts=np.asarray([list(ob.matrix_world@v.co) for v in me.vertices])
  finally:ob.to_mesh_clear()
  c=pts.mean(0);_,_,vt=np.linalg.svd(pts-c,full_matrices=False);ax=vt[0];d=pts-c;rad=float(np.median(np.linalg.norm(d-(d@ax)[:,None]*ax,axis=1)));ev=body.evaluated_get(dg);me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
  try:hp=np.asarray([list(ev.matrix_world@v.co) for v in me.vertices if sum(g.weight for g in v.groups if g.group in groups)>.3])
  finally:ev.to_mesh_clear()
  d=hp-c;sdf=np.linalg.norm(d-(d@ax)[:,None]*ax,axis=1)-rad;pen=max(0,float(-sdf.min()));p=Vector(pts[np.argmin(pts[:,2])]);g=load('nihang_spear471').ground(bpy,scene,p);gp=max(0,g-p.z);maxpen=max(maxpen,pen);maxground=max(maxground,gp);contacts.append(dict(frame=f,shaft_penetration=pen,ground_penetration=gp))
 clearance=load('nihang_hand433').horse_clearance454(bpy,scene,FRAMES,side='L',resolve_winding=True);inside=sum(x['consistent_inside_over_3mm']+x.get('unresolved_after_winding',0) for x in clearance['rows']);maxbend=max(x['wrist_bend'] for x in data['records']);qm={k:dict(value=v,threshold=QUALITY_DEFINITION[k],frame=max(contacts,key=lambda x:x['shaft_penetration'])['frame'],entity=k,expected=QUALITY_DEFINITION[k],actual=v,space='World metres or native radians; geometry not motion/art acceptance') for k,v in dict(shaft_penetration=maxpen,hand_horse_inside=inside,ground_penetration=maxground,wrist_bend=maxbend).items()};fail.atomic_json(out/'field475.json',dict(context=ctx,phase='transfer',guard=vals,quality=qm,contacts=contacts,clearance=clearance,records=data['records'],scope='Applied field; biological fluidity, thumb/self-contact and cloth require actual source-paired images/movie.'))
 fail.write_guard(out,ctx,QUALITY,'actual_contacts',qm)
 if any(v['value']>v['threshold'] for v in qm.values()):raise ValueError('FIELD475_CONTACT')
 flag,provenance=load('nihang_spear469').refresh_flag(bpy,scene,rig,horse,pole,out)
 if any(flag[k] for k in ['flag_actor','flag_horse','flag_pole','new_cache']) or flag['pins']>.006 or flag['stretch']>1.7:raise ValueError('FIELD475_FLAG')
 rig['field475_applied']=1;scene['flag463_refreshed']=1;scene['flag463_valid_end']=391;scene.frame_set(303);bpy.context.view_layer.update();fail.atomic_json(out/'field475-cloth.json',dict(values=flag,provenance=provenance));return dict(report='field475.json',cloth='field475-cloth.json')
