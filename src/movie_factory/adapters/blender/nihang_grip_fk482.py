"""Local enclosing-fist reconstruction, calibrated to native palmar curl.

Arm/wrist position/shaft/horse are frozen; hand orientation may change within28degrees. Finger contacts are actual mesh
vetoes; a numerical success never supplies an artistic or motion qualification.
"""
import importlib.util,math,hashlib,copy,itertools
from pathlib import Path
import numpy as np
KIND='mounted_grip_fk482'
SOURCE_SHA='35780644604b2203a304851f51aea226afe25788fd24b2a0fe532094d7be8b34'
SOURCE_GUARD='GRIP482_SOURCE';SOURCE_DEFINITION=dict(source_valid=0)
GUARD='GRIP482_PRESERVATION';DEFINITION=dict(pose=1e-5,frozen=1e-5,horse=0,reins=1e-5,pole_binding=1e-5,segments=1e-5,wrist_position=1e-5,wrist_rotation=1.4)
QUALITY='GRIP482_CONTACT';QUALITY_DEFINITION=dict(wrist_bend=.65,palm_contact_gap=.006,shaft_penetration=.003,finger_surface_gap=.004,index_gap=.006,thumb_distal_pad_gap=.006,bone_overlap=0,backward_curl=0,erect_thumb=0,index_below_pinky=0,hand_horse_penetration=0,enclosure_deficit=0)
SHAFT_RADIUS498=.010
ANCHOR=276
FRAMES=tuple(range(252,392))
def shaft_radial_fit(points,centre,axis,radius):
 """A closed local prop-fit control; preserve shaft length and axial location."""
 p=np.asarray(points,float);c=np.asarray(centre,float);a=np.asarray(axis,float);a/=np.linalg.norm(a)
 d=p-c;axial=np.outer(d@a,a);radial=d-axial;old=float(np.median(np.linalg.norm(radial,axis=1)))
 if old<=0 or not .005<=radius<=.025:raise ValueError('GRIP495_SHAFT_RADIUS')
 return c+axial+radial*(radius/old)

def resize_curve_shaft(shaft,old_radius,new_radius):
 """Keep native curve points/length unchanged; resize only its bevel radius."""
 if shaft.type!='CURVE' or old_radius<=0 or not .005<=new_radius<=.025:raise ValueError('GRIP495_CURVE_SHAFT')
 shaft.data=shaft.data.copy()
 shaft.data.bevel_depth*=new_radius/old_radius
def validate(e):
 if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'inspect','static','native_thumb494','enclosing495','diagnose501','index501','thumb501','verify501','anatomy502','fist502a','donor502','source502','channel502','wristmask502','wristfit502','cleanmask502','posedcut502','filmfinish502','nativeuv502','polarwrist502','interfaceid502','interfaceprobe502','exacttrim502','visibletrim502','join503','weld504','surface_diagnostic505','surface_smooth505','surface_blur505','surface_owner505','surface_checked505','surface_point505','surface_finish505','surface_tangent505','wrist_diagnostic506','wrist_relief506','wrist_inspect508','wrist_align508','wrist_views508'}:raise ValueError('GRIP482_SCOPE')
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
 if e["phase"]=="wrist_views508":return load("nihang_wrist508").views_only(bpy,out,load)
 if e["phase"]=="wrist_align508":return load("nihang_alignment508").run(bpy,out,load)
 if e["phase"]=="wrist_inspect508":return load("nihang_wrist508").inspect(bpy,out,load)
 if e["phase"]=="wrist_diagnostic506":return load("nihang_wrist506").diagnostic(bpy,out,load)
 if e['phase']=='wrist_relief506':return load('nihang_wrist_relief506').run(bpy,out,load)
 if e['phase']=='surface_tangent505':return load('nihang_grip_tangent505').run(bpy,out,load)
 if e['phase']=='surface_finish505':return load('nihang_grip_finish505').run(bpy,out,load)
 if e['phase']=='surface_point505':return load('nihang_grip_surface505').smooth(bpy,out,load,blur=True)
 if e['phase']=='surface_checked505':return load('nihang_grip_surface505').smooth(bpy,out,load,blur=True)
 if e['phase']=='surface_owner505':return load('nihang_grip_surface505').ownership(bpy,out,load)
 if e['phase']=='surface_blur505':return load('nihang_grip_surface505').smooth(bpy,out,load,blur=True)
 if e['phase']=='surface_smooth505':return load('nihang_grip_surface505').smooth(bpy,out,load)
 if e['phase']=='surface_diagnostic505':return load('nihang_grip_surface505').run(bpy,out,load)
 if e['phase']=='visibletrim502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True,filmfinish=True,nativeuv=True,radial=True,exacttrim=True,render_operand=True)
 if e['phase']=='exacttrim502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True,filmfinish=True,nativeuv=True,radial=True,exacttrim=True)
 if e['phase']=='interfaceprobe502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True,filmfinish=True,nativeuv=True,radial=True,probe_only=True)
 if e['phase']=='interfaceid502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True,filmfinish=True,nativeuv=True,radial=True,interface_id=True)
 if e['phase']=='polarwrist502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True,filmfinish=True,nativeuv=True,radial=True)
 if e['phase']=='weld504':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True,filmfinish=True,nativeuv=True,join_wrist=True,weld_wrist=True)
 if e['phase']=='join503':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True,filmfinish=True,nativeuv=True,join_wrist=True)
 if e['phase']=='nativeuv502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True,filmfinish=True,nativeuv=True)
 if e['phase']=='filmfinish502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True,filmfinish=True)
 if e['phase']=='posedcut502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True,posedcut=True)
 if e['phase']=='cleanmask502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True,cleanmask=True)
 if e['phase']=='wristfit502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True,wristfit=True)
 if e['phase']=='wristmask502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True,wristmask=True)
 if e['phase']=='channel502':return load('nihang_grip_donor502').run(bpy,out,load,calibrated=True)
 if e['phase']=='source502':return load('nihang_grip_donor502').source_views(bpy,out,load)
 if e['phase']=='donor502':return load('nihang_grip_donor502').run(bpy,out,load)
 if e['phase']=='fist502a':return load('nihang_grip502').correct(bpy,out,load)
 if e['phase']=='anatomy502':return load('nihang_grip502').run(bpy,out,load)
 if e['phase']=='verify501':return load('nihang_grip501').verify(bpy,out,load)
 if e['phase']=='diagnose501':return load('nihang_grip501').run(bpy,out,load)
 if e['phase']=='index501':return load('nihang_grip501').index_control(bpy,out,load)
 if e['phase']=='thumb501':return load('nihang_grip501').index_control(bpy,out,load,thumb_roll=True)
 from mathutils import Matrix,Vector
 h=load('nihang_grip479');fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];B=rig.data.bones;horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];shaft=bpy.data.objects['leader spear shaft'];body=bpy.data.objects['MF coherent Nihang body']
 valid=rig.get('thumb479_static')==1 and not rig.get('power482_static') and (ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect' else rig.get('power482_origin')==SOURCE_SHA)
 fail.write_guard(out,ctx,SOURCE_GUARD,'source',dict(source_valid=dict(value=int(not valid),threshold=0,frame=ANCHOR,entity='Verified435local thumb source; whole grip rejected436',expected=SOURCE_SHA,actual=ctx['source']['sha256'],space='source')))
 if not valid:raise ValueError('GRIP482_SOURCE')
 names=list(B.keys())
 def depth(n):
  d=0;b=B[n]
  while b.parent:d+=1;b=b.parent
  return d
 changed=sorted([n for n in names if n.endswith('.L') and n.startswith(('wrist','metacarpal','finger'))],key=depth);reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')];old={}
 def hs():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
 for f in (FRAMES if e['phase']!='inspect' else [ANCHOR]):
  scene.frame_set(f);bpy.context.view_layer.update();old[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},world=rig.matrix_world.copy(),horse=hs(),pole=pole.matrix_world.copy(),reins={o.name:np.asarray([list(o.matrix_world@Vector(p.co[:3])) for p in o.data.splines[0].points]) for o in reins})
 scene.frame_set(ANCHOR);bpy.context.view_layer.update();M=rig.matrix_world.copy();base=old[ANCHOR]['bones'];source_wrist=base['wrist.L'].copy();W=base['wrist.L']@B['wrist.L'].matrix_local.inverted();axis=(pole.matrix_world.to_3x3()@Vector((0,0,1))).normalized();az=np.asarray(axis)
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
 groups['palm481']={g.index for g in body.vertex_groups if g.name.endswith('.L') and g.name.startswith(('wrist','metacarpal'))}
 groups.update(thumbtip={body.vertex_groups['finger1-3.L'].index},index={body.vertex_groups['finger2-2.L'].index})
 groups.update({f'distal{i}':{body.vertex_groups[f'finger{i}-3.L'].index} for i in range(2,6)})
 groups.update({f'joint{i}_{j}':{body.vertex_groups[f'finger{i}-{j}.L'].index} for i in range(1,6) for j in range(1,4)})
 palm_pick=None;skin_indices=None;skin_count=None;sampler_error=0.
 def skin(keys=None,verify=False):
  nonlocal skin_indices,skin_count,sampler_error
  dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);mesh=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
  try:
   fresh=skin_indices is None
   if fresh:
    skin_count=len(mesh.vertices);skin_indices={k:np.asarray([v.index for v in mesh.vertices if sum(g.weight for g in v.groups if g.group in ids)>.55],dtype=int) for k,ids in groups.items()}
   if len(mesh.vertices)!=skin_count:raise ValueError('JOINT481_SKIN_TOPOLOGY_DRIFT')
   co=np.empty(skin_count*3,dtype=np.float32);mesh.vertices.foreach_get('co',co);co=co.reshape(-1,3);mat=np.asarray(ob.matrix_world,float);result={k:co[ix]@mat[:3,:3].T+mat[:3,3] for k,ix in skin_indices.items() if keys is None or k in keys}
   if fresh or verify:
    for k,pts in result.items():
     ids=skin_indices[k][::max(1,len(pts)//11)];direct=np.asarray([list(ob.matrix_world@mesh.vertices[int(i)].co) for i in ids]);fast=co[ids]@mat[:3,:3].T+mat[:3,3];sampler_error=max(sampler_error,float(np.max(np.abs(direct-fast))))
    if sampler_error>5e-6:raise ValueError('JOINT481_SKIN_SAMPLER_MISMATCH')
   if 'palm481' in result and palm_pick is not None:result['palm481']=result['palm481'][palm_pick]
   return result
  finally:ob.to_mesh_clear()
 source_skin=skin();source_penetration={}
 wp=(M.to_3x3()@W.to_3x3()@palm).normalized();pm=np.mean([np.asarray(roots[i]) for i in range(2,6)],axis=0);wr=np.asarray(M@base['wrist.L'].translation);pl=pm-wr;ll=np.linalg.norm(pl);pl/=ll;pts=source_skin['palm481'];along=(pts-wr)@pl;face=(pts-(wr+pm)*.5)@np.asarray(wp);palm_pick=np.flatnonzero((along>.2*ll)&(along<.9*ll)&(face>0));
 if len(palm_pick)<6:raise ValueError('JOINT481_PALMAR_REGION_UNCALIBRATED')
 for i in range(1,6):
  dd=source_skin[str(i)]-np.asarray(centre);sd=np.linalg.norm(dd-(dd@az)[:,None]*az,axis=1)-radius;source_penetration[str(i)]=max(0.,float(-sd.min()))
 if e['phase']=='inspect':
  rig['power482_origin']=SOURCE_SHA;fail.atomic_json(out/'power482.json',dict(context=ctx,phase='inspect',source_per_digit_penetration=source_penetration,radius=radius,axis=list(axis),centre=list(centre),body_modifiers=[dict(type=m.type,preserve_volume=getattr(m,'use_deform_preserve_volume',None)) for m in body.modifiers],roots={str(k):list(v) for k,v in roots.items()},lengths=lengths,native_palmar_calibration=cal,native_dirs={str(k):list(v) for k,v in native_dirs.items()},curl_axes={str(k):list(v) for k,v in curlaxes.items()},palm_world=list((M.to_3x3()@W.to_3x3()@palm).normalized()),source='Actual435hand and physical-grip target; no new pose.'));return dict(report='power482.json')
 shaft_fit=None
 if e['phase']=='enclosing495':
  old_radius=radius;resize_curve_shaft(shaft,old_radius,SHAFT_RADIUS498);bpy.context.view_layer.update();ev=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
  try:sv=np.asarray([list(ev.matrix_world@v.co) for v in me.vertices])
  finally:ev.to_mesh_clear()
  d=sv-np.asarray(centre);radius=float(np.median(np.linalg.norm(d-np.outer(d@az,az),axis=1)))
  if abs(radius-SHAFT_RADIUS498)>1e-5:raise ValueError('GRIP495_ACTUAL_SHAFT_RADIUS')
  shaft_fit=dict(original_radius_m=old_radius,actual_radius_m=radius,scope='Local shaft fit control; spear length, tip and accepted actor anatomy unchanged. Flag remains stale.')
 source_pole=old[ANCHOR]['pole'].copy();source_centre=centre.copy();source_axis=axis.copy();axis=Vector((0,0,1));az=np.asarray(axis)
 helper=load('nihang_joint481');wp=(M.to_3x3()@W.to_3x3()@palm).normalized();wanted,result,trials=helper.solve(bpy,load('nihang_grip_fk482'),rig,B,M,base,changed,roots,lengths,native_dirs,curlaxes,wp,axis,centre,radius,skin,progress=lambda row:fail.atomic_json(out/'joint-progress481.json',dict(context=ctx,phase='FIT_UNBAKED',**row)),native_thumb_rest=e['phase'] in {'native_thumb494','enclosing495'},enclosing495=e['phase']=='enclosing495')
 centre=Vector(result['joint_fit']['grip_centre']);align=source_axis.rotation_difference(axis).to_matrix().to_4x4();P=Matrix.Translation(centre-source_centre)@Matrix.Translation(source_centre)@align@Matrix.Translation(-source_centre)@source_pole
 pole.animation_data_clear();pole.matrix_world=P;rig['grip481_source_form_only']=ANCHOR;stale=[]
 for ob in bpy.data.objects:
  if ob.name=='MF363 physically solved tied pennant' or ob.name.startswith('363 pole tie '):ob.hide_render=True;stale.append(ob.name)
 scene['grip481_flag_cache_stale']=True;bpy.context.view_layer.update()
 if (centre-source_centre).length>.2:raise ValueError('GRIP481_CANONICAL_POLE_RANGE')
 radius_calibration=dict(method='Actual native skin joint palm/finger fit, no scalar skin proxy',helper='nihang_joint481.py',prior='Closed grasp and physical photo; craft angle bounds are not universal human anatomy',shaft_fit=shaft_fit)
 checkpoint=out/'fit-checkpoint482.json';fail.atomic_json(checkpoint,dict(context=ctx,phase='FIT_UNBAKED',radius_calibration=radius_calibration,source=SOURCE_SHA,frame=ANCHOR,chosen=result,trials=trials,raw_pose={n:[list(row) for row in wanted[n]] for n in changed},scope='Unqualified numerical fit before bake; not a native/art proof.'));checkpoint_binding=dict(path=checkpoint.name,sha256=hashlib.sha256(checkpoint.read_bytes()).hexdigest())
 desired={f:{n:(old[f]['bones']['wrist.L']@source_wrist.inverted()@wanted[n] if n in changed else v.copy()) for n,v in old[f]['bones'].items()} for f in FRAMES};rows,_=load('nihang_spear436').bake_channels(B,desired,list(FRAMES),changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
 for n in changed:
  rig.pose.bones[n].rotation_mode='QUATERNION'
  for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,rig.pose.bones[n].path_from_id()+'.'+prop,[a[j] for a in rows[n]],list(FRAMES),bpy)
 worst={k:None for k in DEFINITION}
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update()
  for n in names:
   k='pose' if n in changed else 'frozen';worst[k]=fail.maximum(worst[k],fail.matrix_error(rig.pose.bones[n].matrix,desired[f][n],f,n))
  before=old[f]['bones']['wrist.L'];now=rig.pose.bones['wrist.L'].matrix;wp_error=(rig.matrix_world@now.translation-old[f]['world']@before.translation).length;dot=abs(now.to_quaternion().normalized().dot(before.to_quaternion().normalized()));wr=2*math.acos(min(1.,max(-1.,dot)));worst['wrist_position']=fail.maximum(worst['wrist_position'],dict(value=wp_error,frame=f,entity='Fixed wrist position',expected=0,actual=wp_error));worst['wrist_rotation']=fail.maximum(worst['wrist_rotation'],dict(value=wr,frame=f,entity='Bounded wrist orientation from source, radians',expected=math.radians(28),actual=wr))
  if f==ANCHOR:worst['pole_binding']=fail.maximum(worst['pole_binding'],fail.matrix_error(pole.matrix_world,P,f,'Canonical source-form shaft binding'))
  worst['horse']=fail.maximum(worst['horse'],dict(value=int(hs()!=old[f]['horse']),frame=f,entity='Accepted horse',expected=0,actual=0))
  for ob in reins:
   now=np.asarray([list(ob.matrix_world@Vector(p.co[:3])) for p in ob.data.splines[0].points]);v=float(np.max(np.abs(now-old[f]['reins'][ob.name])));worst['reins']=fail.maximum(worst['reins'],dict(value=v,frame=f,entity=ob.name,expected=0,actual=v))
 scene.frame_set(ANCHOR);bpy.context.view_layer.update()
 for i in range(1,6):
  for j in [2,3]:
   n=f'finger{i}-{j}.L';before=(B[n].head_local-B[f'finger{i}-{j-1}.L'].head_local).length;after=(rig.pose.bones[n].head-rig.pose.bones[f'finger{i}-{j-1}.L'].head).length;worst['segments']=fail.maximum(worst['segments'],dict(value=abs(before-after),frame=ANCHOR,entity=n,expected=before,actual=after))
 vals={k:dict(v,threshold=DEFINITION[k],space='Native matrices/length or world curve') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'post_bake',vals,checkpoint=checkpoint_binding)
 ss=skin(verify=True);post=dict(result['quality']);wr=M@rig.pose.bones['wrist.L'].head;el=M@rig.pose.bones['lowerarm01.L'].head;mc=sum((M@rig.pose.bones[f'finger{i}-1.L'].head for i in range(2,6)),Vector())/4;post['wrist_bend']=(wr-el).angle(mc-wr);pd=ss['palm481']-np.asarray(centre);ps=np.linalg.norm(pd-(pd@az)[:,None]*az,axis=1)-radius;post_palm=max(0.,float(-ps.min()));post['palm_contact_gap']=float(np.min(np.abs(ps)));post['shaft_penetration']=post_palm;postgaps={};post_surfaces={};post_pen={};post_bone={}
 for i in range(1,6):
  dd=ss[str(i)]-np.asarray(centre);sd=np.linalg.norm(dd-(dd@az)[:,None]*az,axis=1)-radius;post_pen[str(i)]=max(0.,float(-sd.min()));post['shaft_penetration']=max(post['shaft_penetration'],post_pen[str(i)])
  if i>1:
   post_surfaces[i]=float(np.min(np.abs(sd)))
   bone=rig.pose.bones[f'finger{i}-3.L'];a=np.asarray(M@bone.head);v=np.asarray(M@bone.tail)-a;L=float(np.linalg.norm(v));v/=L;pts=ss[f'distal{i}'];pts=pts[((pts-a)@v)>.45*L]
   if len(pts)<3:raise ValueError('GRIP482_POST_PAD_MISSING')
   dr=pts-np.asarray(centre);postgaps[i]=float(np.min(np.abs(np.linalg.norm(dr-(dr@az)[:,None]*az,axis=1)-radius)))
 for key,pts in ss.items():
  if not key.startswith('joint') or not len(pts):continue
  dr=pts-np.asarray(centre);sd=np.linalg.norm(dr-(dr@az)[:,None]*az,axis=1)-radius;post_bone[key]=max(0.,float(-sd.min()))
 post['finger_surface_gap']=max(post_surfaces.values());post['index_gap']=h.gap(ss['thumbtip'],ss['index']);tip=M@rig.pose.bones['finger1-3.L'].tail;root=M@rig.pose.bones['finger1-1.L'].head;post.update(h.orientation_veto(tip,root,axis,M@rig.pose.bones['finger2-1.L'].head,M@rig.pose.bones['finger5-1.L'].head));post['bone_overlap']=max(0.,.013-h.point_segment(tip,M@rig.pose.bones['finger2-2.L'].head,M@rig.pose.bones['finger2-3.L'].head))
 if e['phase']=='enclosing495':
  margins=[]
  for i in range(2,6):
   pp=[list(M@rig.pose.bones[f'finger{i}-{j}.L'].head) for j in range(1,4)]+[list(M@rig.pose.bones[f'finger{i}-3.L'].tail)]
   margins.extend(load('nihang_joint481').enclosure_margins(pp,centre,axis).tolist())
  post['enclosure_deficit']=max(0.,.001-min(margins));result['enclosure495']=dict(minimum_margin=min(margins),margins=margins,scope='Necessary projected enclosure only; actual skin and visual checks remain required.')
 actual_thumb=[list(M@rig.pose.bones[f'finger1-{j}.L'].head) for j in range(1,4)]+[list(tip)]
 pad_normal=np.asarray((M.to_3x3()@rig.pose.bones['finger1-3.L'].matrix.to_3x3().col[2]).normalized())*result.get('thumb_pad_native_sign',1)
 post['thumb_distal_pad_gap']=h.gap(load('nihang_joint481').terminal_thumb_pad(ss['thumbtip'],actual_thumb,pad_normal if e['phase']=='enclosing495' else None),ss['index'])
 if e['phase'] in {'native_thumb494','enclosing495'}:post['erect_thumb']=load('nihang_joint481').thumb_gesture_veto(actual_thumb,axis)
 from mathutils.bvhtree import BVHTree
 clearance=[]
 for f in [ANCHOR]:
  scene.frame_set(f);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();ob=bpy.data.objects['horse'].evaluated_get(dg);mesh=ob.to_mesh()
  try:tree=BVHTree.FromPolygons([ob.matrix_world@v.co for v in mesh.vertices],[list(p.vertices) for p in mesh.polygons],all_triangles=False)
  finally:ob.to_mesh_clear()
  ssf=skin();penetration=0.
  for i in range(1,6):
   for pp in ssf[str(i)]:
    hit=tree.find_nearest(Vector(pp))
    if hit[0] is not None and (Vector(pp)-hit[0]).dot(hit[1])<0:penetration=max(penetration,float(hit[3]))
  clearance.append(dict(frame=f,hand_horse_penetration=penetration));post['hand_horse_penetration']=max(post['hand_horse_penetration'],penetration)
 scene.frame_set(ANCHOR);bpy.context.view_layer.update();result['quality']=post
 quality_binding=dict(source_frame=ANCHOR,scope='Canonical grasp pose only; no moving/contact or flag proof outside this pose.',wrist_to_pole=[list(v) for v in (rig.matrix_world@rig.pose.bones['wrist.L'].matrix).inverted()@P],parameters=result['joint_fit']['parameters'],stale_flag=stale);fail.atomic_json(out/'grasp-binding481.json',quality_binding)
 binding_receipt=dict(path='grasp-binding481.json',sha256=hashlib.sha256((out/'grasp-binding481.json').read_bytes()).hexdigest())
 report=dict(context=ctx,phase='static',grasp_binding=binding_receipt,radius_calibration=radius_calibration,guard=vals,quality=post,quality_thresholds=QUALITY_DEFINITION,chosen=result,trials=trials,source_per_digit_penetration=source_penetration,skin_sampler=dict(maximum_native_error=sampler_error,vertex_count=skin_count,topology_checked=True,first_and_final_verified=True),source_form_frame=ANCHOR,canonical_pole_translation=list(centre-source_centre),stale_flag=stale,post_bake_palm_penetration=post_palm,post_bake_per_digit_penetration=post_pen,post_bake_per_bone_penetration=post_bone,fit_checkpoint=checkpoint_binding,post_bake_surface_gaps=post_surfaces,post_bake_distal_gaps=postgaps,horse_clearance=clearance,native_palmar_calibration=cal,scope='Canonical source-form grasp at276only; source arm/wrist positions/horse unchanged. Shaft centered for this pose; old pole animation and flag cache are invalid. No moving/drop/hoist or other-pose qualification. Actual images retain veto.');fail.atomic_json(out/'power482.json',report)
 if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('GRIP482_PRESERVATION')
 qm={k:dict(value=v,threshold=QUALITY_DEFINITION[k],frame=ANCHOR,entity=k,expected=QUALITY_DEFINITION[k],actual=v,space='World contact metres or native-calibrated bend sign') for k,v in result['quality'].items()};rig['power482_static']=1
 if any(v['value']>v['threshold'] for v in qm.values()):
  # Known contact failure: two revealing views suffice to reject. Full six-view
  # coverage remains required for a retained candidate through admitted renders.
  for view in (['grip482_thumb_over','grip481_axial'] if e['phase']=='enclosing495' else ['grip481_palmar','grip481_dorsal','grip481_axial','grip482_thumb_over']):
   old_lights={o.name for o in bpy.data.objects if o.type=='LIGHT'}
   cam=load('nihang_control').diagnostic_camera(bpy,view);scene.camera=cam;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.filepath=str(out/('UNQUALIFIED-'+view+'.png'));bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
   for ob in list(bpy.data.objects):
    if ob.type=='LIGHT' and ob.name not in old_lights:bpy.data.objects.remove(ob,do_unlink=True)
 fail.write_guard(out,ctx,QUALITY,'actual_mesh_contact',qm,checkpoint=checkpoint_binding)
 if any(v['value']>v['threshold'] for v in qm.values()):raise ValueError('GRIP482_CONTACT')
 return dict(report='power482.json')
