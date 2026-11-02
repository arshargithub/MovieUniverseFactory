"""Low-arm longitudinal guiding clasp; pose first, not a frozen transverse fist."""
import importlib.util,math
from pathlib import Path
import numpy as np
KIND='mounted_grip474'
SOURCE_SHA='498fb6b097f9fda12636a538611dc944b2a75659802d3e280e82f00432c85d9b'
SOURCE_GUARD='GRIP474_SOURCE';SOURCE_DEFINITION={'source_valid':0}
GUARD='GRIP474_PRESERVATION';DEFINITION=dict(pose=1e-5,frozen=1e-5,horse=0,reins=1e-5,segments=1e-5,wrist_position=1e-5,neutral_wrist=1e-5,pole_tilt=.174,ground_error=.01)
QUALITY='GRIP474_CONTACT';QUALITY_DEFINITION=dict(penetration=.003,index_contact=.015,thumb_contact=.015)
FRAMES=tuple(range(252,392))

def validate(e):
 if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'inspect','static'}:raise ValueError('GRIP474_SCOPE')
 return e

def load(n):
 s=importlib.util.spec_from_file_location('grip474_'+n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def turn_about(axis,a,b):
 """Signed roll between projected directions; not a wrist bend."""
 d=np.asarray(axis,float);d/=np.linalg.norm(d);x=np.asarray(a,float);x=x-d*np.dot(x,d);y=np.asarray(b,float);y=y-d*np.dot(y,d)
 if min(np.linalg.norm(x),np.linalg.norm(y))<1e-8:raise ValueError('GRIP474_ROLL_AMBIGUOUS')
 x/=np.linalg.norm(x);y/=np.linalg.norm(y)
 return math.atan2(float(np.dot(d,np.cross(x,y))),float(np.dot(x,y)))

def run(bpy,out,e):
 validate(e)
 from mathutils import Matrix,Vector,Quaternion
 fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];body=bpy.data.objects['MF coherent Nihang body'];shaft=bpy.data.objects['leader spear shaft']
 valid=rig.get('spear471_drop')==1 and not rig.get('grip474_static') and (ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect' else rig.get('grip474_origin')==SOURCE_SHA)
 fail.write_guard(out,ctx,SOURCE_GUARD,'source',dict(source_valid=dict(value=int(not valid),threshold=0,frame=303,entity='Exact416source or admitted474inspection',expected=SOURCE_SHA,actual=ctx['source']['sha256'],space='source')))
 if not valid:raise ValueError('GRIP474_SOURCE')
 names=list(rig.data.bones.keys());hand=[n for n in names if n.endswith('.L') and n.startswith(('wrist','finger','metacarpal'))];changed=hand+['lowerarm01.L','lowerarm02.L'];bones=rig.data.bones
 def hs():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
 reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')]
 if len(reins)!=2:raise ValueError('GRIP474_REIN_OWNERS')
 old={}
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update();old[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},horse=hs(),pole=pole.matrix_world.copy(),world=rig.matrix_world.copy(),reins={o.name:np.asarray([list(o.matrix_world@Vector(p.co[:3])) for p in o.data.splines[0].points]) for o in reins})
 scene.frame_set(303);bpy.context.view_layer.update();M=rig.matrix_world.copy();base=old[303]['bones'];B=bones
 neutral=base['lowerarm01.L']@B['lowerarm01.L'].matrix_local.inverted()@B['wrist.L'].matrix_local;neutral.translation=base['wrist.L'].translation
 handmap=neutral@B['wrist.L'].matrix_local.inverted();across=(B['finger2-1.L'].head_local-B['finger5-1.L'].head_local).normalized();long=(B['finger3-1.L'].head_local-B['wrist.L'].head_local).normalized();long=(long-across*long.dot(across)).normalized()
 # Left-hand chirality: index-to-little across axis x distal axis is palmar.
 # Source433 A/B silhouettes plus original whole-body.L ownership corroborate;
 # actual digit/cuff/skin images still veto the construction.
 palm=across.cross(long).normalized();D=(M.to_3x3()@(base['wrist.L'].translation-base['lowerarm01.L'].translation)).normalized();P=(M.to_3x3()@handmap.to_3x3()@palm).normalized();roll=turn_about(D,P,Vector((0,0,-1)))
 W=M@base['wrist.L'].translation;E=M@base['lowerarm01.L'].translation;Tw=Matrix.Translation(E)@Matrix.Rotation(roll,4,D)@Matrix.Translation(-E);A=M.inverted()@Tw@M
 target={n:m.copy() for n,m in base.items()}
 for n in ['lowerarm01.L','lowerarm02.L']:target[n]=A@base[n]
 neutral=A@neutral;neutral.translation=base['wrist.L'].translation;handmap=neutral@B['wrist.L'].matrix_local.inverted()
 for n in hand:target[n]=handmap@B[n].matrix_local
 wm=M@handmap;ph=(wm.to_3x3()@palm);ph.z=0
 if ph.length<.1:raise ValueError('GRIP474_PALM_PLANE')
 ph.normalize();up=Vector((0,0,1));tangent=up.cross(ph).normalized();indexroot=M@target['finger2-1.L'].translation;thumbroot=M@target['finger1-1.L'].translation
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
 def orient(n,head,direction):
  rest=handmap.to_3x3()@B[n].matrix_local.to_3x3();r=rest.col[1].normalized().rotation_difference(direction.normalized()).to_matrix()@rest;m=r.to_4x4();m.translation=head;return m
 def build(angle,pad,thumbz):
  mats={n:m.copy() for n,m in target.items()};anchor=indexroot+(ph*math.cos(angle)+tangent*math.sin(angle))*(radius+pad);C=Vector((anchor.x,anchor.y,0))
  Pole=Matrix.LocRotScale(C,poleRot,propScale);offset=Pole.to_3x3()@Vector((localCenter.x,localCenter.y,0));Pole.translation-=offset;p=min((Pole@v for v in butt),key=lambda v:v.z);ground=load('nihang_spear471').ground(bpy,scene,p);Pole.translation.z+=ground+.004-p.z;C.z=Pole.translation.z
  # Extended index guides the longitudinal shaft, like reference plate1.
  previous=None
  for j in range(1,4):
   n=f'finger2-{j}.L';root=handmap@B[n].head_local if previous is None else previous;d=(M.inverted().to_3x3()@(-up)).normalized();m=orient(n,root,d);mats[n]=m;previous=root+d*B[n].length
  # Other fingers gather palmar, not the historical backward curl.
  aw=(handmap.to_3x3()@across).normalized();pw=(handmap.to_3x3()@palm).normalized()
  for digit,angles in [(3,(1.05,1.35,.7)),(4,(1.15,1.45,.7)),(5,(1.25,1.5,.75))]:
   prev=None;total=0
   for j,angle in enumerate(angles,1):
    n=f'finger{digit}-{j}.L';rest=handmap.to_3x3()@B[n].matrix_local.to_3x3();direction=rest.col[1].normalized();ad=(direction+aw*.22).normalized();axis=ad.cross(pw).normalized();total+=angle;rot=Quaternion(axis,total).to_matrix()@ad.rotation_difference(direction).inverted().to_matrix()@rest;m=rot.to_4x4();m.translation=handmap@B[n].head_local if prev is None else prev;mats[n]=m;prev=m.translation+rot.col[1].normalized()*B[n].length
  # Thumb opposes the guiding index via exact-length links around the pole.
  root=M@mats['finger1-1.L'].translation;lengths=[(wm.to_3x3()@(B[f'finger1-{j}.L'].tail_local-B[f'finger1-{j}.L'].head_local)).length for j in range(1,4)];sign=1 if (root-C).dot(tangent)>=0 else -1
  way=C+tangent*sign*(radius+.022);way.z=indexroot.z+.035;d=(way-root).normalized();p1=root+d*lengths[0];tip=C+ph*(radius+.009);tip.z=indexroot.z+thumbz
  dist=(tip-p1).length;lo=abs(lengths[1]-lengths[2])+.001;hi=lengths[1]+lengths[2]-.001
  if not lo<dist<hi:tip=p1+(tip-p1).normalized()*float(np.clip(dist,lo+1e-5,hi-1e-5))
  p2=Vector(load('nihang_support').bend_joint(p1,tip,lengths[1],lengths[2],tangent*sign))
  pts=[root,p1,p2,tip]
  for j in range(1,4):mats[f'finger1-{j}.L']=orient(f'finger1-{j}.L',M.inverted()@pts[j-1],M.inverted().to_3x3()@(pts[j]-pts[j-1]))
  return mats,Pole
 if e['phase']=='inspect':
  rig['grip474_origin']=SOURCE_SHA;fail.atomic_json(out/'grip474.json',dict(context=ctx,phase='inspect',neutral_wrist=[list(r) for r in neutral],source_wrist=[list(r) for r in base['wrist.L']],forearm_roll_degrees=math.degrees(roll),actual_shaft_radius=radius,index_root_world=list(indexroot),thumb_root_world=list(thumbroot),palmar_direction_world=list(ph),rest={n:dict(head=list(B[n].head_local),tail=list(B[n].tail_local),matrix=[list(r) for r in B[n].matrix_local]) for n in hand},scope='Native structural/reference feasibility; no posed hand or artist result.'))
  scene.frame_set(303);return dict(report='grip474.json')
 trials=[];best=None
 for angle in [math.radians(a) for a in [-90,-60,-30,0,30,60,90,180]]:
  for pad in [.008,.015]:
   for tz in [-.006,.014]:
    mats,Pole=build(angle,pad,tz);setpose(mats,Pole);samples=skin();c=np.asarray(Pole@localCenter);metrics={}
    for k,pts in samples.items():
     sd=np.linalg.norm((pts-c)[:,:2],axis=1)-radius;metrics[k]=dict(penetration=max(0.,float(-sd.min())),contact=float(np.abs(sd).min()),vertices=len(pts))
    penetration=max(v['penetration'] for v in metrics.values());quality=dict(penetration=penetration,index_contact=metrics['2']['contact'],thumb_contact=metrics['1']['contact']);score=1000*max(0,penetration-.002)**2+quality['index_contact']**2+quality['thumb_contact']**2
    row=dict(params=[angle,pad,tz],metrics=metrics,quality=quality,score=score);trials.append(row)
    if best is None or score<best[0]:best=(score,mats,Pole,row)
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
 N=now['lowerarm01.L']@B['lowerarm01.L'].matrix_local.inverted()@B['wrist.L'].matrix_local;N.translation=base['wrist.L'].translation;worst['neutral_wrist']=fail.matrix_error(now['wrist.L'],N,303,'Native rest wrist relative forearm, no bend');err=(now['wrist.L'].translation-base['wrist.L'].translation).length;worst['wrist_position']=dict(value=err,frame=303,entity='Wrist endpoint',expected=0,actual=err)
 axis=(pole.matrix_world.to_3x3()@up).normalized();tilt=axis.angle(up);worst['pole_tilt']=dict(value=tilt,frame=303,entity='Shaft gravity alignment',expected=0,actual=tilt);p=min((pole.matrix_world@v for v in butt),key=lambda v:v.z);g=load('nihang_spear471').ground(bpy,scene,p);worst['ground_error']=dict(value=abs(p.z-g-.004),frame=303,entity='Shaft butt at earth',expected=.004,actual=p.z-g)
 vals={k:dict(v,threshold=DEFINITION[k],space='Source-local matrix/length or world contact') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'static_pose',vals)
 if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('GRIP474_PRESERVATION')
 # Re-evaluate contact after actual channel bake, not only the direct pose probe.
 samples=skin();c=np.asarray(pole.matrix_world@localCenter);actual={}
 for k,pts in samples.items():
  sd=np.linalg.norm((pts-c)[:,:2],axis=1)-radius;actual[k]=dict(penetration=max(0.,float(-sd.min())),contact=float(np.abs(sd).min()),vertices=len(pts))
 result['quality']=dict(penetration=max(v['penetration'] for v in actual.values()),index_contact=actual['2']['contact'],thumb_contact=actual['1']['contact']);result['final_actual_skin']=actual
 # Static construction proof: never display a stale pennant as current cloth.
 flag=bpy.data.objects.get('MF363 physically solved tied pennant')
 if flag:flag.hide_render=True
 rig['grip474_static']=1
 report=dict(context=ctx,phase='static',source=SOURCE_SHA,guard=vals,quality=result['quality'],quality_thresholds=QUALITY_DEFINITION,trials=trials,chosen=result['params'],forearm_roll_degrees=math.degrees(roll),final_actual_skin=actual,scope='Static303guiding clasp only. Flag omitted until transfer/rebake; no motion or artistic approval.')
 fail.atomic_json(out/'grip474.json',report)
 qmetrics={k:dict(value=v,threshold=QUALITY_DEFINITION[k],frame=303,entity='Actual evaluated '+k,expected=QUALITY_DEFINITION[k],actual=v,space='World metres; cylinder radial surface') for k,v in result['quality'].items()}
 # On a failed contact hypothesis preserve an explicitly unqualified revealing
 # image before the fatal veto, so the next trial has real visual diagnosis.
 if any(v['value']>v['threshold'] for v in qmetrics.values()):
  control=load('nihang_control');before=scene.camera;res=(scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.cycles.samples,scene.render.filepath);objects=set(bpy.data.objects)
  try:
   scene.camera=control.diagnostic_camera(bpy,'leader_left_chain434');scene.render.resolution_x=432;scene.render.resolution_y=432;scene.render.resolution_percentage=100;scene.cycles.samples=2;scene.render.filepath=str(out/'UNQUALIFIED-grip474.png');bpy.ops.render.render(write_still=True)
  finally:
   scene.camera=before;scene.render.resolution_x,scene.render.resolution_y,scene.render.resolution_percentage,scene.cycles.samples,scene.render.filepath=res
   for ob in set(bpy.data.objects)-objects:bpy.data.objects.remove(ob,do_unlink=True)
 fail.write_guard(out,ctx,QUALITY,'actual_skin_contact',qmetrics)
 if any(v['value']>v['threshold'] for v in qmetrics.values()):raise ValueError('GRIP474_CONTACT')
 return dict(report='grip474.json')
