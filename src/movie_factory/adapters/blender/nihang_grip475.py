"""Enclosing cylinder-contact grasp with source-calibrated palmar flexion."""
import importlib.util,math
from pathlib import Path
import numpy as np
KIND='mounted_grip475'
SOURCE_SHA='498fb6b097f9fda12636a538611dc944b2a75659802d3e280e82f00432c85d9b'
SOURCE_GUARD='GRIP475_SOURCE';SOURCE_DEFINITION={'source_valid':0}
GUARD='GRIP475_PRESERVATION';DEFINITION=dict(pose=1e-5,frozen=1e-5,horse=0,reins=1e-5,segments=1e-5,wrist_position=1e-5,wrist_deviation=1.05,pole_tilt=.174,ground_error=.01)
QUALITY='GRIP475_CONTACT';QUALITY_DEFINITION=dict(penetration=.003,distal_pad_gap=.015)
FRAMES=tuple(range(252,392))

def validate(e):
 if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'inspect','static'}:raise ValueError('GRIP475_SCOPE')
 return e

def load(n):
 s=importlib.util.spec_from_file_location('grip475_'+n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def turn_about(axis,a,b):
 """Signed roll between projected directions; not a wrist bend."""
 d=np.asarray(axis,float);d/=np.linalg.norm(d);x=np.asarray(a,float);x=x-d*np.dot(x,d);y=np.asarray(b,float);y=y-d*np.dot(y,d)
 if min(np.linalg.norm(x),np.linalg.norm(y))<1e-8:raise ValueError('GRIP475_ROLL_AMBIGUOUS')
 x/=np.linalg.norm(x);y/=np.linalg.norm(y)
 return math.atan2(float(np.dot(d,np.cross(x,y))),float(np.dot(x,y)))

def cylinder_chain(root,centre,normal,tangent,radius,lengths,sign,axial_sign):
 root=np.asarray(root,float);centre=np.asarray(centre,float);normal=np.asarray(normal,float);tangent=np.asarray(tangent,float);d=root-centre;d[2]=0;dist=np.linalg.norm(d);L=np.asarray(lengths,float)
 if radius<=0 or dist<1e-8 or np.any(L<=0) or abs(dist-radius)>L[0]:raise ValueError('GRIP475_UNREACHABLE_FIRST_CONTACT')
 angle=math.atan2(float(d@tangent),float(d@normal));cosarg=(dist*dist+radius*radius-L[0]*L[0])/(2*dist*radius);limit=math.acos(float(np.clip(cosarg,-1,1)));advance=min(.6,limit*.85);newang=angle+sign*advance;xy=centre+radius*(normal*math.cos(newang)+tangent*math.sin(newang));xy[2]=root[2];horizontal=np.linalg.norm(xy-root);dz=math.sqrt(max(0,L[0]**2-horizontal**2));xy[2]+=axial_sign*dz;pts=[root.copy(),xy.copy()];angle=newang
 for j in [1,2]:
  dz=axial_sign*L[j]*(.15 if j==1 else 0);radial=math.sqrt(L[j]*L[j]-dz*dz)
  if radial>=2*radius:raise ValueError('GRIP475_LINK_EXCEEDS_CIRCUMFERENCE')
  angle+=sign*2*math.asin(radial/(2*radius));q=centre+radius*(normal*math.cos(angle)+tangent*math.sin(angle));q[2]=pts[-1][2]+dz;pts.append(q)
 return np.asarray(pts)

def run(bpy,out,e):
 validate(e)
 from mathutils import Matrix,Vector,Quaternion
 fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];body=bpy.data.objects['MF coherent Nihang body'];shaft=bpy.data.objects['leader spear shaft']
 valid=rig.get('spear471_drop')==1 and not rig.get('grip475_static') and (ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect' else rig.get('grip475_origin')==SOURCE_SHA)
 fail.write_guard(out,ctx,SOURCE_GUARD,'source',dict(source_valid=dict(value=int(not valid),threshold=0,frame=303,entity='Exact416source or admitted475inspection',expected=SOURCE_SHA,actual=ctx['source']['sha256'],space='source')))
 if not valid:raise ValueError('GRIP475_SOURCE')
 names=list(rig.data.bones.keys());hand=[n for n in names if n.endswith('.L') and n.startswith(('wrist','finger','metacarpal'))];changed=hand+['lowerarm01.L','lowerarm02.L'];bones=rig.data.bones
 def hs():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
 reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')]
 if len(reins)!=2:raise ValueError('GRIP475_REIN_OWNERS')
 old={}
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update();old[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},horse=hs(),pole=pole.matrix_world.copy(),world=rig.matrix_world.copy(),reins={o.name:np.asarray([list(o.matrix_world@Vector(p.co[:3])) for p in o.data.splines[0].points]) for o in reins})
 scene.frame_set(303);bpy.context.view_layer.update();M=rig.matrix_world.copy();base=old[303]['bones'];B=bones
 neutral=base['lowerarm01.L']@B['lowerarm01.L'].matrix_local.inverted()@B['wrist.L'].matrix_local;neutral.translation=base['wrist.L'].translation
 handmap=neutral@B['wrist.L'].matrix_local.inverted();across=(B['finger2-1.L'].head_local-B['finger5-1.L'].head_local).normalized();long=(B['finger3-1.L'].head_local-B['wrist.L'].head_local).normalized();long=(long-across*long.dot(across)).normalized()
 # Palmar sign is calibrated from THIS native hand's relaxed PIP curvature,
 # not guessed from L/R naming or a constructed cross-product test.
 palm=-across.cross(long).normalized()
 evidence=[]
 for digit in range(2,6):
  b1,b2=B[f'finger{digit}-1.L'],B[f'finger{digit}-2.L'];curve=(b2.tail_local-b2.head_local).normalized()-(b1.tail_local-b1.head_local).normalized();evidence.append(float(curve.dot(palm)))
 if min(evidence)<.05:raise ValueError('GRIP475_UNCALIBRATED_PALMAR_FRAME')
 W=M@base['wrist.L'].translation;E=M@base['lowerarm01.L'].translation;D=(W-E).normalized();up=Vector((0,0,1))
 # Actual shaft radius from evaluated geometry, no guessed asset scale.
 dg=bpy.context.evaluated_depsgraph_get();ob=shaft.evaluated_get(dg);me=ob.to_mesh()
 try:sv=np.asarray([list(ob.matrix_world@v.co) for v in me.vertices])
 finally:ob.to_mesh_clear()
 cen=sv.mean(0);_,_,vt=np.linalg.svd(sv-cen,full_matrices=False);ax=vt[0];rad=np.linalg.norm((sv-cen)-((sv-cen)@ax)[:,None]*ax,axis=1);radius=float(np.median(rad));pinv=pole.matrix_world.inverted();local=[pinv@Vector(p) for p in sv];zmin=min(v.z for v in local);butt=[v for v in local if v.z<zmin+.002]
 propScale=old[303]['pole'].to_scale();poleRot=old[303]['pole'].to_quaternion();poleRot=(poleRot@Vector((0,0,1))).rotation_difference(up)@poleRot
 localCenter=Vector(np.mean(np.asarray([list(v) for v in local]),axis=0));groups={}
 for name,prefix in [('palm',('wrist','metacarpal'))]+[(str(i),(f'finger{i}-',)) for i in range(1,6)]:groups[name]={g.index for g in body.vertex_groups if g.name.endswith('.L') and g.name.startswith(prefix)}
 def depth(n):
  d=0;b=B[n]
  while b.parent:d+=1;b=b.parent
  return d
 order=sorted(changed,key=depth)
 def setpose(mats,Pole):
  for n in order:
   rig.pose.bones[n].matrix=mats[n];bpy.context.view_layer.update()
  pole.matrix_world=Pole;bpy.context.view_layer.update()
 def skin():
  ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
  try:return {k:np.asarray([list(ev.matrix_world@v.co) for v in me.vertices if sum(g.weight for g in v.groups if g.group in ids)>.3]) for k,ids in groups.items()}
  finally:ev.to_mesh_clear()
 def pad_samples():
  ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
  try:
   outp={}
   for i in range(1,6):
    group=body.vertex_groups[f'finger{i}-3.L'].index;pts=np.asarray([list(ev.matrix_world@v.co) for v in me.vertices if sum(g.weight for g in v.groups if g.group==group)>.45])
    if len(pts)<5:raise ValueError('GRIP475_DISTAL_REGION')
    outp[str(i)]=pts
   return outp
  finally:ev.to_mesh_clear()
 def build(oblique,pad,skinpad,shift,branch):
  # Oblique rod through a clenched palm, rather than a shaft along an extended
  # index. Forearm pronation minimises the necessary wrist accommodation.
  reference=base['lowerarm01.L']@B['lowerarm01.L'].matrix_local.inverted()@B['wrist.L'].matrix_local;reference.translation=base['wrist.L'].translation
  hm0=reference@B['wrist.L'].matrix_local.inverted();ga=(across*(branch*math.cos(oblique))+long*math.sin(oblique)).normalized();aw=(M.to_3x3()@hm0.to_3x3()@ga).normalized();u=up if aw.dot(up)>=0 else -up
  roll=load('nihang_grip474').turn_about(D,aw,u);Tw=Matrix.Translation(E)@Matrix.Rotation(roll,4,D)@Matrix.Translation(-E);A=M.inverted()@Tw@M;nr=A@reference;nr.translation=base['wrist.L'].translation;hm=nr@B['wrist.L'].matrix_local.inverted();newaxis=(M.to_3x3()@hm.to_3x3()@ga).normalized();Q=newaxis.rotation_difference(u).to_matrix().to_4x4();H=Matrix.Translation(W)@Q@Matrix.Translation(-W);hm=M.inverted()@H@M@hm
  mats={n:m.copy() for n,m in base.items()}
  for n in ['lowerarm01.L','lowerarm02.L']:mats[n]=A@base[n]
  for n in hand:mats[n]=hm@B[n].matrix_local
  wr=(M@hm);ph=(wr.to_3x3()@palm).normalized();ph.z=0;ph.normalize();ta=up.cross(ph).normalized();roots={i:wr@B[f'finger{i}-1.L'].head_local for i in range(1,6)};centre=sum((roots[i] for i in range(2,6)),Vector())/4+ph*(radius+pad)+ta*shift;C=Vector((centre.x,centre.y,0))
  Pole=Matrix.LocRotScale(C,poleRot,propScale);offset=Pole.to_3x3()@Vector((localCenter.x,localCenter.y,0));Pole.translation-=offset;p=min((Pole@v for v in butt),key=lambda v:v.z);g=load('nihang_spear471').ground(bpy,scene,p);Pole.translation.z+=g+.004-p.z
  Rout=radius+skinpad;paths={}
  for digit in range(1,6):
   root=roots[digit];localdir=(wr.to_3x3()@(B[f'finger{digit}-1.L'].tail_local-B[f'finger{digit}-1.L'].head_local)).normalized();rr=root-C;rr.z=0;d=rr.length
   if d<1e-6:raise ValueError('GRIP475_ROOT_AT_AXIS')
   ang=math.atan2(rr.dot(ta),rr.dot(ph));tangent=(-ph*math.sin(ang)+ta*math.cos(ang));sign=1 if localdir.dot(tangent)>=0 else -1
   if digit==1:sign=-sign
   lengths=[(wr.to_3x3()@(B[f'finger{digit}-{j}.L'].tail_local-B[f'finger{digit}-{j}.L'].head_local)).length for j in range(1,4)]
   points=cylinder_chain(np.asarray(root),np.asarray(C),np.asarray(ph),np.asarray(ta),Rout,lengths,sign,1 if localdir.z>=0 else -1)
   for j in range(1,4):
    n=f'finger{digit}-{j}.L';head=M.inverted()@Vector(points[j-1]);direction=M.inverted().to_3x3()@Vector(points[j]-points[j-1]);rest=hm.to_3x3()@B[n].matrix_local.to_3x3();rot=rest.col[1].normalized().rotation_difference(direction.normalized()).to_matrix()@rest;m=rot.to_4x4();m.translation=head;mats[n]=m
   paths[str(digit)]=points.tolist()
  wrist_angle=(nr.to_quaternion().rotation_difference(mats['wrist.L'].to_quaternion())).angle
  return mats,Pole,dict(across_branch=branch,forearm_roll_degrees=math.degrees(roll),wrist_deviation=wrist_angle,paths=paths)
 if e['phase']=='inspect':
  rig['grip475_origin']=SOURCE_SHA;fail.atomic_json(out/'grip475.json',dict(context=ctx,phase='inspect',palmar_native_curvature=evidence,actual_shaft_radius=radius,scope='Source-calibrated hand/shaft geometry; no posed grasp or art result.'));scene.frame_set(303);return dict(report='grip475.json')
 trials=[];best=None
 for branch in [-1,1]:
  for oblique in [math.radians(a) for a in [45,60,75]]:
   for pad in [.022,.030]:
    for skinpad in [.018,.022]:
     for shift in [-.005,.005]:
      params=[oblique,pad,skinpad,shift,branch]
      try:mats,Pole,construction=build(*params)
      except ValueError as ex:trials.append(dict(params=params,infeasible=str(ex)));continue
      setpose(mats,Pole);samples=skin();c=np.asarray(Pole@localCenter);metrics={}
      for k,pts in samples.items():
       sd=np.linalg.norm((pts-c)[:,:2],axis=1)-radius;metrics[k]=dict(penetration=max(0.,float(-sd.min())),contact=float(np.abs(sd).min()),vertices=len(pts))
      penetration=max(v['penetration'] for v in metrics.values());pads=pad_samples();gaps={k:float(np.min(np.abs(np.linalg.norm((pts-c)[:,:2],axis=1)-radius))) for k,pts in pads.items()};quality=dict(penetration=penetration,distal_pad_gap=max(gaps.values()));score=1000*max(0,penetration-.002)**2+sum(v*v for v in gaps.values())+.0001*construction['wrist_deviation']**2+.001*math.radians(construction['forearm_roll_degrees'])**2
      row=dict(params=params,metrics=metrics,distal_pad_gaps=gaps,quality=quality,score=score,construction=construction);trials.append(row)
      if best is None or score<best[0]:best=(score,mats,Pole,row)
 if best is None:
  fail.atomic_json(out/'grip475.json',dict(context=ctx,phase='static',trials=trials,scope='All enclosing chains geometrically infeasible. No source qualified.'));raise ValueError('GRIP475_NO_FEASIBLE_CHAIN')
 _,wanted,Pole,result=best;setpose(wanted,Pole)
 # Bake the single303pose with all neighbouring original keys retained.
 desired={f:({n:m.copy() for n,m in old[f]['bones'].items()} if f!=303 else wanted) for f in FRAMES};bake=load('nihang_spear436').bake_channels;replace=load('nihang_plant431').replace_curves;rows,prediction=bake(B,desired,list(FRAMES),changed,Matrix.LocRotScale)
 for n in changed:
  rig.pose.bones[n].rotation_mode='QUATERNION'
  for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,rig.pose.bones[n].path_from_id()+'.'+prop,[a[j] for a in rows[n]],list(FRAMES),bpy)
 poses=[];prev=None
 for f in FRAMES:
  l,q,s=(Pole if f==303 else old[f]['pole']).decompose()
  if prev is not None and q.dot(prev)<0:q.negate()
  prev=q.copy();poses.append((l,q,s))
 pole.rotation_mode='QUATERNION'
 for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(pole,prop,[r[j] for r in poses],list(FRAMES),bpy)
 worst={k:None for k in DEFINITION}
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update()
  for n in names:
   k='pose' if n in changed and f==303 else 'frozen';worst[k]=fail.maximum(worst[k],fail.matrix_error(rig.pose.bones[n].matrix,desired[f][n],f,n))
  for ob in reins:
   points=np.asarray([list(ob.matrix_world@Vector(p.co[:3])) for p in ob.data.splines[0].points]);v=float(np.max(np.abs(points-old[f]['reins'][ob.name])));worst['reins']=fail.maximum(worst['reins'],dict(value=v,frame=f,entity=ob.name,expected=0,actual=v))
  worst['horse']=fail.maximum(worst['horse'],dict(value=int(hs()!=old[f]['horse']),frame=f,entity='Accepted horse source',expected=0,actual=0))
 scene.frame_set(303);bpy.context.view_layer.update();now={n:rig.pose.bones[n].matrix for n in names}
 for n in hand:
  if n.startswith('finger') and '-1.' not in n:
   parent=B[n].parent.name;before=(B[n].head_local-B[parent].head_local).length;after=(now[n].translation-now[parent].translation).length;worst['segments']=fail.maximum(worst['segments'],dict(value=abs(after-before),frame=303,entity=n,expected=before,actual=after))
 worst['wrist_deviation']=dict(value=result['construction']['wrist_deviation'],frame=303,entity='Wrist accommodation, bounded search not artistic acceptance',expected=0,actual=result['construction']['wrist_deviation']);err=(now['wrist.L'].translation-base['wrist.L'].translation).length;worst['wrist_position']=dict(value=err,frame=303,entity='Wrist endpoint',expected=0,actual=err)
 axis=(pole.matrix_world.to_3x3()@up).normalized();tilt=axis.angle(up);worst['pole_tilt']=dict(value=tilt,frame=303,entity='Shaft gravity alignment',expected=0,actual=tilt);p=min((pole.matrix_world@v for v in butt),key=lambda v:v.z);g=load('nihang_spear471').ground(bpy,scene,p);worst['ground_error']=dict(value=abs(p.z-g-.004),frame=303,entity='Shaft butt at earth',expected=.004,actual=p.z-g)
 vals={k:dict(v,threshold=DEFINITION[k],space='Source-local matrix/length or world contact') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'static_pose',vals)
 if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('GRIP475_PRESERVATION')
 # Re-evaluate contact after actual channel bake, not only the direct pose probe.
 samples=skin();c=np.asarray(pole.matrix_world@localCenter);actual={}
 for k,pts in samples.items():
  sd=np.linalg.norm((pts-c)[:,:2],axis=1)-radius;actual[k]=dict(penetration=max(0.,float(-sd.min())),contact=float(np.abs(sd).min()),vertices=len(pts))
 pads=pad_samples();gaps={k:float(np.min(np.abs(np.linalg.norm((pts-c)[:,:2],axis=1)-radius))) for k,pts in pads.items()};result['quality']=dict(penetration=max(v['penetration'] for v in actual.values()),distal_pad_gap=max(gaps.values()));result['final_actual_skin']=actual
 # Static construction proof: never display a stale pennant as current cloth.
 flag=bpy.data.objects.get('MF363 physically solved tied pennant')
 if flag:flag.hide_render=True
 rig['grip475_static']=1
 report=dict(context=ctx,phase='static',source=SOURCE_SHA,guard=vals,quality=result['quality'],quality_thresholds=QUALITY_DEFINITION,trials=trials,chosen=result['params'],construction=result['construction'],palmar_native_curvature=evidence,distal_pad_gaps=gaps,final_actual_skin=actual,scope='Static303enclosing grasp target only. Flag omitted until transfer/rebake; no motion or artistic approval.')
 fail.atomic_json(out/'grip475.json',report)
 qmetrics={k:dict(value=v,threshold=QUALITY_DEFINITION[k],frame=303,entity='Actual evaluated '+k,expected=QUALITY_DEFINITION[k],actual=v,space='World metres; cylinder radial surface') for k,v in result['quality'].items()}
 # On a failed contact hypothesis preserve an explicitly unqualified revealing
 # image before the fatal veto, so the next trial has real visual diagnosis.
 if any(v['value']>v['threshold'] for v in qmetrics.values()):
  control=load('nihang_control');before=scene.camera;res=(scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.cycles.samples,scene.render.filepath);objects=set(bpy.data.objects)
  try:
   scene.camera=control.diagnostic_camera(bpy,'leader_left_chain434');scene.render.resolution_x=432;scene.render.resolution_y=432;scene.render.resolution_percentage=100;scene.cycles.samples=2;scene.render.filepath=str(out/'UNQUALIFIED-grip475.png');bpy.ops.render.render(write_still=True)
  finally:
   scene.camera=before;scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.cycles.samples,scene.render.filepath=res
   for ob in set(bpy.data.objects)-objects:bpy.data.objects.remove(ob,do_unlink=True)
 fail.write_guard(out,ctx,QUALITY,'actual_skin_contact',qmetrics)
 if any(v['value']>v['threshold'] for v in qmetrics.values()):raise ValueError('GRIP475_CONTACT')
 return dict(report='grip475.json')
