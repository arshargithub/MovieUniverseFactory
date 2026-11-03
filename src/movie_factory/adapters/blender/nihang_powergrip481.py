"""Local enclosing-fist reconstruction, calibrated to native palmar curl.

Arm/wrist/MCP positions/shaft/horse are frozen. Finger contacts are actual mesh
vetoes; a numerical success never supplies an artistic or motion qualification.
"""
import importlib.util,math
from pathlib import Path
import numpy as np
KIND='mounted_powergrip481'
SOURCE_SHA='35780644604b2203a304851f51aea226afe25788fd24b2a0fe532094d7be8b34'
SOURCE_GUARD='GRIP481_SOURCE';SOURCE_DEFINITION=dict(source_valid=0)
GUARD='GRIP481_PRESERVATION';DEFINITION=dict(pose=1e-5,frozen=1e-5,horse=0,reins=1e-5,pole=1e-5,segments=1e-5)
QUALITY='GRIP481_CONTACT';QUALITY_DEFINITION=dict(shaft_penetration=.003,distal_pad_gap=.004,index_gap=.006,bone_overlap=0,backward_curl=0,erect_thumb=0,index_below_pinky=0,hand_horse_penetration=0)
FRAMES=tuple(range(252,392))
def validate(e):
 if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'inspect','static'}:raise ValueError('GRIP481_SCOPE')
 return e

def load(n):
 sp=importlib.util.spec_from_file_location('power481_'+n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m

def wrap_chain(root,centre,axis,radius,lengths,sign,axial_sign):
 """Consume proximal length around shaft, instead of drifting down its axis."""
 root,centre,axis=map(lambda v:np.asarray(v,float),(root,centre,axis));axis=axis/np.linalg.norm(axis);v=root-centre;z=float(v@axis);v-=z*axis;d=float(np.linalg.norm(v));L=np.asarray(lengths,float)
 if d<1e-8 or radius<=0 or min(L)<=0 or abs(d-radius)>L[0]:raise ValueError('GRIP481_UNREACHABLE_ROOT')
 n=v/d;t=np.cross(axis,n);arg=(d*d+radius*radius-L[0]*L[0])/(2*d*radius)
 if not -1<=arg<=1:raise ValueError('GRIP481_UNREACHABLE_ANGLE')
 angle=sign*.98*math.acos(arg);q=centre+radius*(n*math.cos(angle)+t*math.sin(angle))+axis*z;horizontal=np.linalg.norm(q-root);q+=axis*axial_sign*math.sqrt(max(0,float(L[0]*L[0]-horizontal*horizontal)));points=[root.copy(),q.copy()]
 for j in [1,2]:
  dz=axial_sign*L[j]*(.05 if j==1 else 0);chord=math.sqrt(L[j]*L[j]-dz*dz)
  if chord>=2*radius:raise ValueError('GRIP481_LINK_TOO_LONG')
  angle+=sign*2*math.asin(chord/(2*radius));z=float((points[-1]-centre)@axis)+dz;points.append(centre+radius*(n*math.cos(angle)+t*math.sin(angle))+axis*z)
 return np.asarray(points)

def curl_score(points,native_axis):
 p=np.asarray(points,float);d=np.diff(p,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];a=np.asarray(native_axis,float);a/=np.linalg.norm(a)
 return min(float(np.cross(d[j],d[j+1])@a)/max(1e-9,float(np.linalg.norm(np.cross(d[j],d[j+1])))) for j in [0,1])

def run(bpy,out,e):
 validate(e)
 from mathutils import Matrix,Vector
 h=load('nihang_grip479');fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];B=rig.data.bones;horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];shaft=bpy.data.objects['leader spear shaft'];body=bpy.data.objects['MF coherent Nihang body']
 valid=rig.get('thumb479_static')==1 and not rig.get('power481_static') and (ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect' else rig.get('power481_origin')==SOURCE_SHA)
 fail.write_guard(out,ctx,SOURCE_GUARD,'source',dict(source_valid=dict(value=int(not valid),threshold=0,frame=303,entity='Verified435local thumb source; whole grip rejected436',expected=SOURCE_SHA,actual=ctx['source']['sha256'],space='source')))
 if not valid:raise ValueError('GRIP481_SOURCE')
 names=list(B.keys());changed=[f'finger{i}-{j}.L' for i in range(1,6) for j in range(1,4)];reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')];old={}
 def hs():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update();old[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},horse=hs(),pole=pole.matrix_world.copy(),reins={o.name:np.asarray([list(o.matrix_world@Vector(p.co[:3])) for p in o.data.splines[0].points]) for o in reins})
 scene.frame_set(303);bpy.context.view_layer.update();M=rig.matrix_world.copy();base=old[303]['bones'];W=base['wrist.L']@B['wrist.L'].matrix_local.inverted();axis=(pole.matrix_world.to_3x3()@Vector((0,0,1))).normalized();az=np.asarray(axis)
 ev=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
 try:sv=np.asarray([list(ev.matrix_world@v.co) for v in me.vertices])
 finally:ev.to_mesh_clear()
 centre=Vector(sv.mean(0));d=sv-sv.mean(0);radius=float(np.median(np.linalg.norm(d-(d@az)[:,None]*az,axis=1)))
 roots={i:M@base[f'finger{i}-1.L'].translation for i in range(1,6)};lengths={i:[(M.to_3x3()@(base[f'finger{i}-{j}.L'].to_3x3().col[1]*B[f'finger{i}-{j}.L'].length)).length for j in range(1,4)] for i in range(1,6)}
 across=(B['finger2-1.L'].head_local-B['finger5-1.L'].head_local).normalized();long=(B['finger3-1.L'].head_local-B['wrist.L'].head_local).normalized();long=(long-across*long.dot(across)).normalized();palm=-across.cross(long).normalized();cal=[];curlaxes={}
 for i in range(2,6):
  b1,b2=B[f'finger{i}-1.L'],B[f'finger{i}-2.L'];a=(b1.tail_local-b1.head_local).normalized();b=(b2.tail_local-b2.head_local).normalized();cal.append((b-a).dot(palm));curlaxes[i]=(M.to_3x3()@W.to_3x3()@a.cross(b).normalized()).normalized()
 if min(cal)<.05:raise ValueError('GRIP481_PALMAR_FRAME_UNCALIBRATED')
 groups={str(i):{g.index for g in body.vertex_groups if g.name in [f'finger{i}-{j}.L' for j in range(1,4)]} for i in range(1,6)}
 groups.update(thumbtip={body.vertex_groups['finger1-3.L'].index},index={body.vertex_groups['finger2-2.L'].index})
 groups.update({f'distal{i}':{body.vertex_groups[f'finger{i}-3.L'].index} for i in range(2,6)})
 def skin():
  dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);mesh=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
  try:
   return {k:np.asarray([list(ob.matrix_world@v.co) for v in mesh.vertices if sum(g.weight for g in v.groups if g.group in ids)>.55]) for k,ids in groups.items()}
  finally:ob.to_mesh_clear()
 def setpose(mats):
  for name in changed:rig.pose.bones[name].matrix=mats[name];bpy.context.view_layer.update()
 def orient(mats,name,a,b):
  rest=(W@B[name].matrix_local).to_3x3();direction=M.inverted().to_3x3()@(Vector(b)-Vector(a));rot=rest.col[1].normalized().rotation_difference(direction.normalized()).to_matrix()@rest;q=rot.to_4x4();q.translation=M.inverted()@Vector(a);mats[name]=q
 if e['phase']=='inspect':
  rig['power481_origin']=SOURCE_SHA;fail.atomic_json(out/'power481.json',dict(context=ctx,phase='inspect',radius=radius,roots={str(k):list(v) for k,v in roots.items()},lengths=lengths,native_palmar_calibration=cal,source='Actual435hand and physical-grip target; no new pose.'));return dict(report='power481.json')
 trials=[];best=None
 for margin in [.009,.011,.013]:
  paths={};scores={};mats={n:v.copy() for n,v in base.items()};feasible=True
  for i in range(2,6):
   choices=[]
   for sign in [-1,1]:
    try:p=wrap_chain(roots[i],centre,axis,radius+margin,lengths[i],sign,-1);score=curl_score(p,curlaxes[i]);choices.append((score,p))
    except ValueError:continue
   if not choices:feasible=False;break
   score,p=max(choices,key=lambda z:z[0]);scores[i]=score;paths[i]=p
   for j in range(1,4):orient(mats,f'finger{i}-{j}.L',p[j-1],p[j])
  if not feasible:trials.append(dict(margin=margin,infeasible='finger reach'));continue
  index=Vector(paths[2][2]);radial=index-centre;radial-=axis*radial.dot(axis);radial.normalize()
  for pad in [.015,.019]:
   want={n:v.copy() for n,v in mats.items()};tip=index+radial*pad+axis*.004;root=roots[1];aim=tip+radial*.01;p1=root+(aim-root).normalized()*lengths[1][0];dist=(tip-p1).length
   if not abs(lengths[1][1]-lengths[1][2])+.001<dist<sum(lengths[1][1:])-.001:trials.append(dict(margin=margin,pad=pad,infeasible='thumb reach'));continue
   p2=Vector(load('nihang_support').bend_joint(p1,tip,lengths[1][1],lengths[1][2],radial));thumb=[root,p1,p2,tip]
   for j in range(1,4):orient(want,f'finger1-{j}.L',thumb[j-1],thumb[j])
   setpose(want);ss=skin();penetration=0.;gaps={};counts={}
   for i in range(1,6):
    pts=ss[str(i)];dd=pts-np.asarray(centre);sdf=np.linalg.norm(dd-(dd@az)[:,None]*az,axis=1)-radius;penetration=max(penetration,max(0.,float(-sdf.min())))
    if i>1:
     a=np.asarray(paths[i][2]);v=np.asarray(paths[i][3])-a;v/=np.linalg.norm(v);distal=ss[f'distal{i}']
     padpts=distal[((distal-a)@v)>.45*lengths[i][2]];counts[i]=len(padpts)
     if len(padpts)<3:raise ValueError('GRIP481_PAD_REGION_MISSING')
     dr=padpts-np.asarray(centre);sd=np.linalg.norm(dr-(dr@az)[:,None]*az,axis=1)-radius;gaps[i]=float(np.min(np.abs(sd)))
   quality=dict(shaft_penetration=penetration,distal_pad_gap=max(gaps.values()),index_gap=h.gap(ss['thumbtip'],ss['index']),bone_overlap=max(0.,.013-h.point_segment(tip,paths[2][1],paths[2][2])),backward_curl=max(0.,.05-min(scores.values())),hand_horse_penetration=0.,**h.orientation_veto(tip,root,axis,roots[2],roots[5]));penalty=sum(max(0,v-QUALITY_DEFINITION[k])**2*1000 for k,v in quality.items());score=penalty+sum(v*v for v in gaps.values())+quality['index_gap']**2;row=dict(margin=margin,thumb_pad=pad,quality=quality,gaps=gaps,distal_counts=counts,curl_scores=scores,paths={str(k):v.tolist() for k,v in paths.items()},thumb=[list(v) for v in thumb],score=score);trials.append(row)
   if best is None or score<best[0]:best=(score,want,row)
 if best is None:fail.atomic_json(out/'power481.json',dict(context=ctx,trials=trials));raise ValueError('GRIP481_NO_FEASIBLE_FORM')
 _,wanted,result=best;desired={f:{n:(old[f]['bones']['wrist.L']@base['wrist.L'].inverted()@wanted[n] if n in changed else v.copy()) for n,v in old[f]['bones'].items()} for f in FRAMES};rows,_=load('nihang_spear436').bake_channels(B,desired,list(FRAMES),changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
 for n in changed:
  rig.pose.bones[n].rotation_mode='QUATERNION'
  for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,rig.pose.bones[n].path_from_id()+'.'+prop,[a[j] for a in rows[n]],list(FRAMES),bpy)
 worst={k:None for k in DEFINITION}
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update()
  for n in names:
   k='pose' if n in changed else 'frozen';worst[k]=fail.maximum(worst[k],fail.matrix_error(rig.pose.bones[n].matrix,desired[f][n],f,n))
  worst['pole']=fail.maximum(worst['pole'],fail.matrix_error(pole.matrix_world,old[f]['pole'],f,'Shaft frozen'))
  worst['horse']=fail.maximum(worst['horse'],dict(value=int(hs()!=old[f]['horse']),frame=f,entity='Accepted horse',expected=0,actual=0))
  for ob in reins:
   now=np.asarray([list(ob.matrix_world@Vector(p.co[:3])) for p in ob.data.splines[0].points]);v=float(np.max(np.abs(now-old[f]['reins'][ob.name])));worst['reins']=fail.maximum(worst['reins'],dict(value=v,frame=f,entity=ob.name,expected=0,actual=v))
 scene.frame_set(303);bpy.context.view_layer.update()
 for i in range(1,6):
  for j in [2,3]:
   n=f'finger{i}-{j}.L';before=(B[n].head_local-B[f'finger{i}-{j-1}.L'].head_local).length;after=(rig.pose.bones[n].head-rig.pose.bones[f'finger{i}-{j-1}.L'].head).length;worst['segments']=fail.maximum(worst['segments'],dict(value=abs(before-after),frame=303,entity=n,expected=before,actual=after))
 vals={k:dict(v,threshold=DEFINITION[k],space='Native matrices/length or world curve') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'post_bake',vals)
 ss=skin();post=dict(result['quality']);post['shaft_penetration']=0.;postgaps={}
 for i in range(1,6):
  dd=ss[str(i)]-np.asarray(centre);sd=np.linalg.norm(dd-(dd@az)[:,None]*az,axis=1)-radius;post['shaft_penetration']=max(post['shaft_penetration'],max(0.,float(-sd.min())))
  if i>1:
   bone=rig.pose.bones[f'finger{i}-3.L'];a=np.asarray(M@bone.head);v=np.asarray(M@bone.tail)-a;L=float(np.linalg.norm(v));v/=L;pts=ss[f'distal{i}'];pts=pts[((pts-a)@v)>.45*L]
   if len(pts)<3:raise ValueError('GRIP481_POST_PAD_MISSING')
   dr=pts-np.asarray(centre);postgaps[i]=float(np.min(np.abs(np.linalg.norm(dr-(dr@az)[:,None]*az,axis=1)-radius)))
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
 report=dict(context=ctx,phase='static',guard=vals,quality=post,quality_thresholds=QUALITY_DEFINITION,chosen=result,trials=trials,post_bake_distal_gaps=postgaps,horse_clearance=clearance,native_palmar_calibration=cal,scope='Local fist form only; entire arm/wrist/shaft/horse fixed. Hand/horse veto sampled276/303/333only, no moving/drop/hoist qualification. Actual images retain veto.');fail.atomic_json(out/'power481.json',report)
 if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('GRIP481_PRESERVATION')
 qm={k:dict(value=v,threshold=QUALITY_DEFINITION[k],frame=303,entity=k,expected=QUALITY_DEFINITION[k],actual=v,space='World contact metres or native-calibrated bend sign') for k,v in result['quality'].items()};rig['power481_static']=1
 if any(v['value']>v['threshold'] for v in qm.values()):
  cam=load('nihang_control').diagnostic_camera(bpy,'grip479_reverse');scene.camera=cam;scene.render.engine='BLENDER_EEVEE';scene.render.resolution_x=scene.render.resolution_y=768;scene.render.resolution_percentage=100;scene.render.filepath=str(out/'UNQUALIFIED-power481.png');bpy.ops.render.render(write_still=True);bpy.data.objects.remove(cam,do_unlink=True)
 fail.write_guard(out,ctx,QUALITY,'actual_mesh_contact',qm)
 if any(v['value']>v['threshold'] for v in qm.values()):raise ValueError('GRIP481_CONTACT')
 return dict(report='power481.json')
