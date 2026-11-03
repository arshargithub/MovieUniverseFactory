"""Local enclosing-fist reconstruction, calibrated to native palmar curl.

Arm/wrist position/shaft/horse are frozen; hand orientation may roll8degrees. Finger contacts are actual mesh
vetoes; a numerical success never supplies an artistic or motion qualification.
"""
import importlib.util,math,hashlib,copy,itertools
from pathlib import Path
import numpy as np
KIND='mounted_grip_fk482'
SOURCE_SHA='35780644604b2203a304851f51aea226afe25788fd24b2a0fe532094d7be8b34'
SOURCE_GUARD='GRIP482_SOURCE';SOURCE_DEFINITION=dict(source_valid=0)
GUARD='GRIP482_PRESERVATION';DEFINITION=dict(pose=1e-5,frozen=1e-5,horse=0,reins=1e-5,pole=1e-5,segments=1e-5,wrist_position=1e-5,wrist_rotation=.141)
QUALITY='GRIP482_CONTACT';QUALITY_DEFINITION=dict(shaft_penetration=.003,distal_pad_gap=.004,index_gap=.006,bone_overlap=0,backward_curl=0,erect_thumb=0,index_below_pinky=0,hand_horse_penetration=0)
FRAMES=tuple(range(252,392))
def validate(e):
 if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'inspect','static'}:raise ValueError('GRIP482_SCOPE')
 return e

def load(n):
 sp=importlib.util.spec_from_file_location('power482_'+n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m

def rotate(v,n,angles):
 v,n=np.asarray(v,float),np.asarray(n,float);n=n/np.linalg.norm(n);a=np.asarray(angles,float).reshape(-1,1)
 return v*np.cos(a)+np.cross(n,v)*np.sin(a)+n*(v@n)*(1-np.cos(a))

def segment_radius(a,b,centre,axis):
 a,b=np.asarray(a,float),np.asarray(b,float);c=np.asarray(centre,float);n=np.asarray(axis,float);n/=np.linalg.norm(n);d=b-a;r=a-c;r-=np.sum(r*n,axis=-1)[...,None]*n;d=d-np.sum(d*n,axis=-1)[...,None]*n;t=np.clip(-np.sum(r*d,axis=-1)/np.maximum(1e-15,np.sum(d*d,axis=-1)),0,1)
 return np.linalg.norm(r+t[...,None]*d,axis=-1)

def finger_fk_fit(root,centre,axis,radius,lengths,native_dir,native_axis,palm,skin_radii,closed_control=False):
 root,centre,axis=map(lambda v:np.asarray(v,float),(root,centre,axis));axis/=np.linalg.norm(axis);L=np.asarray(lengths,float);radii=np.asarray(skin_radii,float)
 if np.any(L<=0) or radius<=0:raise ValueError('GRIP482_LENGTH_OR_RADIUS')
 aa,bb,cc=np.meshgrid(np.arange(15,96,5),np.arange(25,106,5),np.arange(15,76,5),indexing='ij');angles=np.column_stack([aa.ravel(),bb.ravel(),cc.ravel()]);angles=np.asarray([[55,85,45]]) if closed_control else angles;a,b,c=angles.T # Closed control is a craft prior, not photo angle measurement.
 # Broad closed-grip posture prior, not universal anatomy or reference angles.
 # Reject isolated tip/middle hooks while retaining varied load-bearing curl.
 angles=angles[(c>=.4*b)&(c<=.9*b)&(a>=.4*b)&(a<=1.6*b)];rad=np.radians(angles);best=None
 for abduct in range(-32,33,4):
  d0=rotate(native_dir,palm,[math.radians(abduct)])[0];n=rotate(native_axis,palm,[math.radians(abduct)])[0];n/=np.linalg.norm(n);q1=root+L[0]*rotate(d0,n,rad[:,0]);q2=q1+L[1]*rotate(d0,n,rad[:,0]+rad[:,1]);q3=q2+L[2]*rotate(d0,n,rad.sum(1));p0=np.broadcast_to(root,q1.shape);mins=np.column_stack([segment_radius(a,b,centre,axis) for a,b in [(p0,q1),(q1,q2),(q2,q3)]]);bad=np.maximum(0,radius+radii-.001-mins)
  pads=np.stack([q2+(q3-q2)*t for t in [.55,.8,1]],axis=1)-centre;pr=np.linalg.norm(pads-np.sum(pads*axis,axis=2)[...,None]*axis,axis=2);gap=np.min(np.abs(pr-(radius+radii[2])),axis=1)
  d=q1-p0;v=q3-p0;t=np.clip(np.sum(v*d,axis=1)/np.sum(d*d,axis=1),0,1);selfgap=np.linalg.norm(v-t[:,None]*d,axis=1);selfbad=np.maximum(0,radii[0]+radii[2]-.002-selfgap)
  preference=np.sum((rad-np.radians([55,85,45]))**2,axis=1);scores=10000*np.sum(bad*bad,axis=1)+1000*selfbad*selfbad+gap*gap+1e-7*preference+1e-8*abduct*abduct+1e-5*(1-abs(float(n@axis)))**2;j=int(np.argmin(scores));row=dict(angles=angles[j].tolist(),abduction=abduct,skin_radii=radii.tolist(),capsule_penetration=bad[j].tolist(),pad_prediction=float(gap[j]),score=float(scores[j]))
  item=(float(scores[j]),np.asarray([root,q1[j],q2[j],q3[j]]),row)
  if best is None or item[0]<best[0]:best=item
 return best[1],best[2]

def finger_path_fixed(root,lengths,native_dir,native_axis,palm,angles,abduction):
 root=np.asarray(root,float);L=np.asarray(lengths,float);d=rotate(native_dir,palm,[math.radians(abduction)])[0];n=rotate(native_axis,palm,[math.radians(abduction)])[0];r=np.radians(angles);q1=root+L[0]*rotate(d,n,r[:1])[0];q2=q1+L[1]*rotate(d,n,[r[0]+r[1]])[0];q3=q2+L[2]*rotate(d,n,[r.sum()])[0]
 return np.asarray([root,q1,q2,q3])

def exterior_thumb_routes(root,centre,axis,lengths,index_path,radius):
 root,centre,axis=map(lambda v:np.asarray(v,float),(root,centre,axis));axis/=np.linalg.norm(axis);L=np.asarray(lengths,float);rr=root-centre;zr=float(rr@axis);rr-=zr*axis;dist=float(np.linalg.norm(rr));n=rr/dist;t=np.cross(axis,n);results=[]
 for ip in [np.asarray(index_path[1]),np.asarray(index_path[1])*.65+np.asarray(index_path[2])*.35]:
  radial=ip-centre;radial-=axis*(radial@axis);radial/=np.linalg.norm(radial)
  for pad in [.014,.018]:
   tip=ip+radial*pad+axis*.004
   for r1 in [radius+.016,radius+.020]:
    for dz in [.010,.018,.026]:
     h2=L[0]*L[0]-dz*dz
     if h2<=0:continue
     arg=(dist*dist+r1*r1-h2)/(2*dist*r1)
     if not -1<=arg<=1:continue
     for branch in [-1,1]:
      ang=branch*math.acos(arg);p1=centre+r1*(n*math.cos(ang)+t*math.sin(ang))+axis*(zr-dz);u=tip-p1;d=float(np.linalg.norm(u))
      if not abs(L[1]-L[2])+.0005<d<L[1]+L[2]-.0005:continue
      u/=d;a=(L[1]*L[1]-L[2]*L[2]+d*d)/(2*d);h=math.sqrt(max(0,L[1]*L[1]-a*a));c=p1+a*u;v=c-centre;v-=axis*(v@axis);v-=u*(v@u)
      if np.linalg.norm(v)<1e-8:continue
      v/=np.linalg.norm(v);w=np.cross(u,v)
      for theta in np.radians([-90,-60,-30,0,30,60,90]):
       p2=c+h*(v*math.cos(theta)+w*math.sin(theta));points=np.asarray([root,p1,p2,tip]);mins=np.asarray([float(segment_radius(a,b,centre,axis)) for a,b in zip(points[:-1],points[1:])]);bad=np.maximum(0,radius+np.array([.012,.010,.008])-.001-mins);dirs=np.diff(points,axis=0);dirs/=np.linalg.norm(dirs,axis=1)[:,None];fold=np.maximum(0,-.25-np.sum(dirs[:-1]*dirs[1:],axis=1));score=10000*float(bad@bad)+.00001*float(fold@fold)+1e-8*float(theta*theta)+1e-8*float(dz*dz)
       results.append((score,points,dict(pad=pad,first_radius=r1,drop=dz,theta=float(theta),branch=branch,capsule_penetration=bad.tolist(),bone_folds=fold.tolist(),score=score)))
 return sorted(results,key=lambda x:x[0])

def curl_score(points,native_axis):
 p=np.asarray(points,float);d=np.diff(p,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];a=np.asarray(native_axis,float);a/=np.linalg.norm(a)
 return min(float(np.cross(d[j],d[j+1])@a)/max(1e-9,float(np.linalg.norm(np.cross(d[j],d[j+1])))) for j in [0,1])

def run(bpy,out,e):
 validate(e)
 from mathutils import Matrix,Vector
 h=load('nihang_grip479');fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];B=rig.data.bones;horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];shaft=bpy.data.objects['leader spear shaft'];body=bpy.data.objects['MF coherent Nihang body']
 valid=rig.get('thumb479_static')==1 and not rig.get('power482_static') and (ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect' else rig.get('power482_origin')==SOURCE_SHA)
 fail.write_guard(out,ctx,SOURCE_GUARD,'source',dict(source_valid=dict(value=int(not valid),threshold=0,frame=303,entity='Verified435local thumb source; whole grip rejected436',expected=SOURCE_SHA,actual=ctx['source']['sha256'],space='source')))
 if not valid:raise ValueError('GRIP482_SOURCE')
 names=list(B.keys())
 def depth(n):
  d=0;b=B[n]
  while b.parent:d+=1;b=b.parent
  return d
 changed=sorted([n for n in names if n.endswith('.L') and n.startswith(('wrist','metacarpal','finger'))],key=depth);reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')];old={}
 def hs():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update();old[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},world=rig.matrix_world.copy(),horse=hs(),pole=pole.matrix_world.copy(),reins={o.name:np.asarray([list(o.matrix_world@Vector(p.co[:3])) for p in o.data.splines[0].points]) for o in reins})
 scene.frame_set(303);bpy.context.view_layer.update();M=rig.matrix_world.copy();base=old[303]['bones'];source_wrist=base['wrist.L'].copy();W=base['wrist.L']@B['wrist.L'].matrix_local.inverted();axis=(pole.matrix_world.to_3x3()@Vector((0,0,1))).normalized();az=np.asarray(axis)
 ev=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
 try:sv=np.asarray([list(ev.matrix_world@v.co) for v in me.vertices])
 finally:ev.to_mesh_clear()
 centre=Vector(sv.mean(0));d=sv-sv.mean(0);radius=float(np.median(np.linalg.norm(d-(d@az)[:,None]*az,axis=1)))
 roots={i:M@base[f'finger{i}-1.L'].translation for i in range(1,6)};lengths={i:[(M.to_3x3()@(base[f'finger{i}-{j}.L'].to_3x3().col[1]*B[f'finger{i}-{j}.L'].length)).length for j in range(1,4)] for i in range(1,6)}
 across=(B['finger2-1.L'].head_local-B['finger5-1.L'].head_local).normalized();long=(B['finger3-1.L'].head_local-B['wrist.L'].head_local).normalized();long=(long-across*long.dot(across)).normalized();palm=-across.cross(long).normalized();cal=[];curlaxes={};native_dirs={}
 for i in range(2,6):
  b1,b2=B[f'finger{i}-1.L'],B[f'finger{i}-2.L'];a=(b1.tail_local-b1.head_local).normalized();b=(b2.tail_local-b2.head_local).normalized();cal.append((b-a).dot(palm));curlaxes[i]=(M.to_3x3()@W.to_3x3()@a.cross(palm).normalized()).normalized();native_dirs[i]=(M.to_3x3()@W.to_3x3()@a).normalized()
 if min(cal)<.05:raise ValueError('GRIP482_PALMAR_FRAME_UNCALIBRATED')
 groups={str(i):{g.index for g in body.vertex_groups if g.name in [f'finger{i}-{j}.L' for j in range(1,4)]} for i in range(1,6)}
 groups.update(thumbtip={body.vertex_groups['finger1-3.L'].index},index={body.vertex_groups['finger2-2.L'].index})
 groups.update({f'distal{i}':{body.vertex_groups[f'finger{i}-3.L'].index} for i in range(2,6)})
 groups.update({f'joint{i}_{j}':{body.vertex_groups[f'finger{i}-{j}.L'].index} for i in range(1,6) for j in range(1,4)})
 def skin(keys=None):
  dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);mesh=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
  try:
   return {k:np.asarray([list(ob.matrix_world@v.co) for v in mesh.vertices if sum(g.weight for g in v.groups if g.group in ids)>.55]) for k,ids in groups.items() if keys is None or k in keys}
  finally:ob.to_mesh_clear()
 def setpose(mats):
  for name in changed:rig.pose.bones[name].matrix=mats[name];bpy.context.view_layer.update()
 def orient(mats,name,a,b):
  rest=(W@B[name].matrix_local).to_3x3();direction=M.inverted().to_3x3()@(Vector(b)-Vector(a));rot=rest.col[1].normalized().rotation_difference(direction.normalized()).to_matrix()@rest;q=rot.to_4x4();q.translation=M.inverted()@Vector(a);mats[name]=q
 source_skin=skin();source_penetration={}
 for i in range(1,6):
  dd=source_skin[str(i)]-np.asarray(centre);sd=np.linalg.norm(dd-(dd@az)[:,None]*az,axis=1)-radius;source_penetration[str(i)]=max(0.,float(-sd.min()))
 if e['phase']=='inspect':
  rig['power482_origin']=SOURCE_SHA;fail.atomic_json(out/'power482.json',dict(context=ctx,phase='inspect',source_per_digit_penetration=source_penetration,radius=radius,roots={str(k):list(v) for k,v in roots.items()},lengths=lengths,native_palmar_calibration=cal,native_dirs={str(k):list(v) for k,v in native_dirs.items()},curl_axes={str(k):list(v) for k,v in curlaxes.items()},palm_world=list((M.to_3x3()@W.to_3x3()@palm).normalized()),source='Actual435hand and physical-grip target; no new pose.'));return dict(report='power482.json')
 initial=skin();radii={};wp=(M.to_3x3()@W.to_3x3()@palm).normalized()
 for i in range(2,6):
  radii[i]=[]
  for j in range(1,4):
   bone=rig.pose.bones[f'finger{i}-{j}.L'];a=np.asarray(M@bone.head);v=np.asarray(M@bone.tail)-a;L=float(np.linalg.norm(v));v/=L;pts=initial[f'joint{i}_{j}'];d=pts-a;z=d@v;mid=d[(z>.2*L)&(z<.8*L)];r=np.linalg.norm(mid-(mid@v)[:,None]*v,axis=1)
   if len(r)<3:raise ValueError('GRIP482_SKIN_RADIUS_REGION')
   radii[i].append(float(np.clip(np.percentile(r,35),.004,.014)))
 # Native rest splay is not an anatomical flexion-plane calibration.
 # Use palmar-plane flexion and bounded MCP adduction; actual skin veto remains.
 raw_radii={i:list(v) for i,v in radii.items()}
 radius_calibration=dict(raw=raw_radii,corrections={},source='440proxy-only calibration rejected; source radii restored, ring refined against actual skin',scope='Collision proxy only; no skin mesh or quality threshold change')
 # Source-grounded reach control: bounded8degree hand roll seats the ring
 # finger without changing shoulder/elbow/wrist positions or the prop.
 wrist_world=M@base['wrist.L'].translation;forearm=(M.to_3x3()@(base['wrist.L'].translation-base['lowerarm01.L'].translation)).normalized();Tw=Matrix.Translation(wrist_world)@Matrix.Rotation(math.radians(-8),4,forearm)@Matrix.Translation(-wrist_world);A=M.inverted()@Tw@M
 base={n:(A@v if n in changed else v.copy()) for n,v in base.items()};W=base['wrist.L']@B['wrist.L'].matrix_local.inverted();roots={i:M@base[f'finger{i}-1.L'].translation for i in range(1,6)};native_dirs={i:(Tw.to_3x3()@v).normalized() for i,v in native_dirs.items()};curlaxes={i:(Tw.to_3x3()@v).normalized() for i,v in curlaxes.items()};wp=(Tw.to_3x3()@wp).normalized()
 trials=[];best=None
 for margin in [0.,.0015,.003]:
  paths={};scores={};fits={};mats={n:v.copy() for n,v in base.items()}
  for i in range(2,6):
   p,fit=finger_fk_fit(roots[i],centre,axis,radius,lengths[i],native_dirs[i],curlaxes[i],wp,np.array(radii[i])+margin,closed_control=True);paths[i]=p;scores[i]=curl_score(p,curlaxes[i]);fits[i]=fit
   for j in range(1,4):orient(mats,f'finger{i}-{j}.L',p[j-1],p[j])
  routes=exterior_thumb_routes(roots[1],centre,axis,lengths[1],paths[2],radius)
  if not routes:trials.append(dict(margin=margin,infeasible='exterior thumb route'));continue
  for _,tp,route in routes[:3]:
   want={n:v.copy() for n,v in mats.items()};thumb=[Vector(x) for x in tp];root,p1,p2,tip=thumb;pad=route['pad']
   for j in range(1,4):orient(want,f'finger1-{j}.L',thumb[j-1],thumb[j])
   setpose(want);ss=skin();penetration=0.;gaps={};counts={};per_digit={};per_bone={}
   for i in range(1,6):
    pts=ss[str(i)];dd=pts-np.asarray(centre);sdf=np.linalg.norm(dd-(dd@az)[:,None]*az,axis=1)-radius;per_digit[str(i)]=max(0.,float(-sdf.min()));penetration=max(penetration,per_digit[str(i)])
    if i>1:
     a=np.asarray(paths[i][2]);v=np.asarray(paths[i][3])-a;v/=np.linalg.norm(v);distal=ss[f'distal{i}']
     padpts=distal[((distal-a)@v)>.45*lengths[i][2]];counts[i]=len(padpts)
     if len(padpts)<3:raise ValueError('GRIP482_PAD_REGION_MISSING')
     dr=padpts-np.asarray(centre);sd=np.linalg.norm(dr-(dr@az)[:,None]*az,axis=1)-radius;gaps[i]=float(np.min(np.abs(sd)))
   for key,pts in ss.items():
    if not key.startswith('joint') or not len(pts):continue
    dr=pts-np.asarray(centre);sdf=np.linalg.norm(dr-(dr@az)[:,None]*az,axis=1)-radius;per_bone[key]=max(0.,float(-sdf.min()))
   quality=dict(shaft_penetration=penetration,distal_pad_gap=max(gaps.values()),index_gap=h.gap(ss['thumbtip'],ss['index']),bone_overlap=max(0.,.013-h.point_segment(tip,paths[2][1],paths[2][2])),backward_curl=max(0.,.05-min(scores.values())),hand_horse_penetration=0.,**h.orientation_veto(tip,root,axis,roots[2],roots[5]));penalty=sum(max(0,v-QUALITY_DEFINITION[k])**2*1000 for k,v in quality.items());score=penalty+sum(v*v for v in gaps.values())+quality['index_gap']**2;row=dict(margin=margin,per_digit_penetration=per_digit,per_bone_penetration=per_bone,thumb_pad=pad,finger_fits=fits,thumb_route=route,skin_radii=radii,quality=quality,gaps=gaps,distal_counts=counts,curl_scores=scores,paths={str(k):v.tolist() for k,v in paths.items()},thumb=[list(v) for v in thumb],score=score);trials.append(row)
   if best is None or score<best[0]:best=(score,want,row)
 if best is None:fail.atomic_json(out/'power482.json',dict(context=ctx,trials=trials));raise ValueError('GRIP482_NO_FEASIBLE_FORM')
 _,wanted,result=best
 # Bounded actual-skin ring-only correction: no hidden whole-hand variants.
 # The predeclared neighbourhood is recorded in full; all other bones stay fixed.
 result=copy.deepcopy(result);seed=copy.deepcopy(result['finger_fits'][4]);ring_trials=[];ring_best=None
 for dm,dp,dd,da in itertools.product([-4,0,4],[-6,0,6],[-6,0,6],[-4,0,4]):
  angles=np.array(seed['angles'])+np.array([dm,dp,dd]);aa,bb,cc=angles
  if not (.4*bb<=cc<=.9*bb and .4*bb<=aa<=1.6*bb):continue
  abduct=seed['abduction']+da;p=finger_path_fixed(roots[4],lengths[4],native_dirs[4],curlaxes[4],wp,angles,abduct)
  want={n:v.copy() for n,v in wanted.items()}
  for j in range(1,4):orient(want,f'finger4-{j}.L',p[j-1],p[j])
  setpose(want);ss=skin(['4','distal4']);d=ss['4']-np.asarray(centre);sd=np.linalg.norm(d-(d@az)[:,None]*az,axis=1)-radius;pen=max(0.,float(-sd.min()));v=p[3]-p[2];v/=np.linalg.norm(v);pts=ss['distal4'];pts=pts[((pts-p[2])@v)>.45*lengths[4][2]]
  if len(pts)<3:continue
  d=pts-np.asarray(centre);pad=float(np.min(np.abs(np.linalg.norm(d-(d@az)[:,None]*az,axis=1)-radius)));curl=curl_score(p,curlaxes[4]);bad=max(0,pen-QUALITY_DEFINITION['shaft_penetration'])**2+max(0,pad-QUALITY_DEFINITION['distal_pad_gap'])**2+max(0,.05-curl)**2
  deviation=(dm/4)**2+(dp/6)**2+(dd/6)**2+(da/4)**2;rank=(bad>1e-16,bad,deviation,pad)
  row=dict(angles=angles.tolist(),abduction=abduct,shaft_penetration=pen,distal_pad_gap=pad,curl_score=curl,deviation=deviation,rank=list(rank));ring_trials.append(row)
  if ring_best is None or rank<ring_best[0]:ring_best=(rank,want,p,row)
 if ring_best is None:raise ValueError('GRIP482_RING_NEIGHBOURHOOD_EMPTY')
 _,wanted,p,selected=ring_best;result['finger_fits'][4]=dict(seed,angles=selected['angles'],abduction=selected['abduction'],actual_skin_refinement=selected);result['paths']['4']=p.tolist();result['curl_scores'][4]=selected['curl_score'];result['gaps'][4]=selected['distal_pad_gap'];result['per_digit_penetration']['4']=selected['shaft_penetration'];result['quality']['shaft_penetration']=max(result['per_digit_penetration'].values());result['quality']['distal_pad_gap']=max(result['gaps'].values());result['ring_refinement']=dict(seed=seed,selected=selected,trials=ring_trials,scope='Only ring native joint angles; exact lengths, other fingers/thumb/wrist/prop unchanged. Actual mesh gate remains authoritative.')
 setpose(wanted)
 checkpoint=out/'fit-checkpoint482.json';fail.atomic_json(checkpoint,dict(context=ctx,phase='FIT_UNBAKED',radius_calibration=radius_calibration,source=SOURCE_SHA,frame=303,chosen=result,trials=trials,raw_pose={n:[list(row) for row in wanted[n]] for n in changed},scope='Unqualified numerical fit before bake; not a native/art proof.'));checkpoint_binding=dict(path=checkpoint.name,sha256=hashlib.sha256(checkpoint.read_bytes()).hexdigest())
 desired={f:{n:(old[f]['bones']['wrist.L']@source_wrist.inverted()@wanted[n] if n in changed else v.copy()) for n,v in old[f]['bones'].items()} for f in FRAMES};rows,_=load('nihang_spear436').bake_channels(B,desired,list(FRAMES),changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
 for n in changed:
  rig.pose.bones[n].rotation_mode='QUATERNION'
  for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,rig.pose.bones[n].path_from_id()+'.'+prop,[a[j] for a in rows[n]],list(FRAMES),bpy)
 worst={k:None for k in DEFINITION}
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update()
  for n in names:
   k='pose' if n in changed else 'frozen';worst[k]=fail.maximum(worst[k],fail.matrix_error(rig.pose.bones[n].matrix,desired[f][n],f,n))
  before=old[f]['bones']['wrist.L'];now=rig.pose.bones['wrist.L'].matrix;wp_error=(rig.matrix_world@now.translation-old[f]['world']@before.translation).length;dot=abs(now.to_quaternion().normalized().dot(before.to_quaternion().normalized()));wr=2*math.acos(min(1.,max(-1.,dot)));worst['wrist_position']=fail.maximum(worst['wrist_position'],dict(value=wp_error,frame=f,entity='Fixed wrist position',expected=0,actual=wp_error));worst['wrist_rotation']=fail.maximum(worst['wrist_rotation'],dict(value=wr,frame=f,entity='Bounded hand roll from source, radians',expected=math.radians(8),actual=wr))
  worst['pole']=fail.maximum(worst['pole'],fail.matrix_error(pole.matrix_world,old[f]['pole'],f,'Shaft frozen'))
  worst['horse']=fail.maximum(worst['horse'],dict(value=int(hs()!=old[f]['horse']),frame=f,entity='Accepted horse',expected=0,actual=0))
  for ob in reins:
   now=np.asarray([list(ob.matrix_world@Vector(p.co[:3])) for p in ob.data.splines[0].points]);v=float(np.max(np.abs(now-old[f]['reins'][ob.name])));worst['reins']=fail.maximum(worst['reins'],dict(value=v,frame=f,entity=ob.name,expected=0,actual=v))
 scene.frame_set(303);bpy.context.view_layer.update()
 for i in range(1,6):
  for j in [2,3]:
   n=f'finger{i}-{j}.L';before=(B[n].head_local-B[f'finger{i}-{j-1}.L'].head_local).length;after=(rig.pose.bones[n].head-rig.pose.bones[f'finger{i}-{j-1}.L'].head).length;worst['segments']=fail.maximum(worst['segments'],dict(value=abs(before-after),frame=303,entity=n,expected=before,actual=after))
 vals={k:dict(v,threshold=DEFINITION[k],space='Native matrices/length or world curve') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'post_bake',vals,checkpoint=checkpoint_binding)
 ss=skin();post=dict(result['quality']);post['shaft_penetration']=0.;postgaps={};post_pen={};post_bone={}
 for i in range(1,6):
  dd=ss[str(i)]-np.asarray(centre);sd=np.linalg.norm(dd-(dd@az)[:,None]*az,axis=1)-radius;post_pen[str(i)]=max(0.,float(-sd.min()));post['shaft_penetration']=max(post['shaft_penetration'],post_pen[str(i)])
  if i>1:
   bone=rig.pose.bones[f'finger{i}-3.L'];a=np.asarray(M@bone.head);v=np.asarray(M@bone.tail)-a;L=float(np.linalg.norm(v));v/=L;pts=ss[f'distal{i}'];pts=pts[((pts-a)@v)>.45*L]
   if len(pts)<3:raise ValueError('GRIP482_POST_PAD_MISSING')
   dr=pts-np.asarray(centre);postgaps[i]=float(np.min(np.abs(np.linalg.norm(dr-(dr@az)[:,None]*az,axis=1)-radius)))
 for key,pts in ss.items():
  if not key.startswith('joint') or not len(pts):continue
  dr=pts-np.asarray(centre);sd=np.linalg.norm(dr-(dr@az)[:,None]*az,axis=1)-radius;post_bone[key]=max(0.,float(-sd.min()))
 post['distal_pad_gap']=max(postgaps.values());post['index_gap']=h.gap(ss['thumbtip'],ss['index']);tip=M@rig.pose.bones['finger1-3.L'].tail;root=M@rig.pose.bones['finger1-1.L'].head;post.update(h.orientation_veto(tip,root,axis,M@rig.pose.bones['finger2-1.L'].head,M@rig.pose.bones['finger5-1.L'].head));post['bone_overlap']=max(0.,.013-h.point_segment(tip,M@rig.pose.bones['finger2-2.L'].head,M@rig.pose.bones['finger2-3.L'].head))
 from mathutils.bvhtree import BVHTree
 clearance=[]
 for f in [276,303,333]:
  scene.frame_set(f);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();ob=bpy.data.objects['horse'].evaluated_get(dg);mesh=ob.to_mesh()
  try:tree=BVHTree.FromPolygons([ob.matrix_world@v.co for v in mesh.vertices],[list(p.vertices) for p in mesh.polygons],all_triangles=False)
  finally:ob.to_mesh_clear()
  ssf=skin();penetration=0.
  for i in range(1,6):
   for pp in ssf[str(i)]:
    hit=tree.find_nearest(Vector(pp))
    if hit[0] is not None and (Vector(pp)-hit[0]).dot(hit[1])<0:penetration=max(penetration,float(hit[3]))
  clearance.append(dict(frame=f,hand_horse_penetration=penetration));post['hand_horse_penetration']=max(post['hand_horse_penetration'],penetration)
 scene.frame_set(303);bpy.context.view_layer.update();result['quality']=post
 report=dict(context=ctx,phase='static',radius_calibration=radius_calibration,guard=vals,quality=post,quality_thresholds=QUALITY_DEFINITION,chosen=result,trials=trials,source_per_digit_penetration=source_penetration,post_bake_per_digit_penetration=post_pen,post_bake_per_bone_penetration=post_bone,fit_checkpoint=checkpoint_binding,post_bake_distal_gaps=postgaps,horse_clearance=clearance,native_palmar_calibration=cal,scope='Local fist form only; arm/wrist position/shaft/horse fixed, hand roll bounded8degrees. Hand/horse veto sampled276/303/333only, no moving/drop/hoist qualification. Actual images retain veto.');fail.atomic_json(out/'power482.json',report)
 if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('GRIP482_PRESERVATION')
 qm={k:dict(value=v,threshold=QUALITY_DEFINITION[k],frame=303,entity=k,expected=QUALITY_DEFINITION[k],actual=v,space='World contact metres or native-calibrated bend sign') for k,v in result['quality'].items()};rig['power482_static']=1
 if any(v['value']>v['threshold'] for v in qm.values()):
  cam=load('nihang_control').diagnostic_camera(bpy,'grip479_reverse');scene.camera=cam;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.filepath=str(out/'UNQUALIFIED-power482.png');bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
 fail.write_guard(out,ctx,QUALITY,'actual_mesh_contact',qm,checkpoint=checkpoint_binding)
 if any(v['value']>v['threshold'] for v in qm.values()):raise ValueError('GRIP482_CONTACT')
 return dict(report='power482.json')
