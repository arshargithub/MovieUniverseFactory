"""Thumb opposition only; retained four-finger grip/arm and shaft are frozen."""
import importlib.util,json
from pathlib import Path
import numpy as np
KIND='mounted_thumb475';SOURCE_SHA='b84439ab0e7b5365cf691ac37873cca4d95824c0b98f5327f1efbd123dac4f1a'
SOURCE_GUARD='THUMB475_SOURCE';SOURCE_DEFINITION=dict(source_valid=0)
GUARD='THUMB475_PRESERVATION';DEFINITION=dict(pose=1e-5,frozen=1e-5,horse=0,reins=1e-5,pole=1e-5,segments=1e-5)
QUALITY='THUMB475_CONTACT';QUALITY_DEFINITION=dict(shaft_penetration=.003,index_gap=.006,bone_overlap=0)
FRAMES=tuple(range(252,392))
def validate(e):
 if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'inspect','static'}:raise ValueError('THUMB475_SCOPE')
 return e
def load(n):
 sp=importlib.util.spec_from_file_location('thumb475_'+n,Path(__file__).with_name(n+'.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def point_segment(p,a,b):
 p,a,b=map(lambda v:np.asarray(v,float),(p,a,b));d=b-a;t=float(np.clip((p-a)@d/(d@d),0,1));return float(np.linalg.norm(p-a-t*d))
def gap(a,b):
 return min(float(np.sqrt(np.min(np.sum((a[i:i+128,None,:]-b[None,:,:])**2,axis=2)))) for i in range(0,len(a),128))
def run(bpy,out,e):
 validate(e)
 from mathutils import Matrix,Vector
 fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];B=rig.data.bones;horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];body=bpy.data.objects['MF coherent Nihang body'];shaft=bpy.data.objects['leader spear shaft'];valid=rig.get('grip475_static')==1 and not rig.get('thumb475_static') and (ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect' else rig.get('thumb475_origin')==SOURCE_SHA)
 fail.write_guard(out,ctx,SOURCE_GUARD,'source',dict(source_valid=dict(value=int(not valid),threshold=0,frame=303,entity='Retained422four-finger form, outward thumb explicitly unqualified',expected=SOURCE_SHA,actual=ctx['source']['sha256'],space='source')))
 if not valid:raise ValueError('THUMB475_SOURCE')
 names=list(B.keys());changed=[f'finger1-{j}.L' for j in range(1,4)];reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')];old={}
 def hs():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update();old[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},horse=hs(),pole=pole.matrix_world.copy(),reins={o.name:np.asarray([list(o.matrix_world@Vector(p.co[:3])) for p in o.data.splines[0].points]) for o in reins})
 scene.frame_set(303);bpy.context.view_layer.update();M=rig.matrix_world.copy();base=old[303]['bones'];root=M@base[changed[0]].translation;indexA=M@base['finger2-1.L'].translation;indexB=M@base['finger2-2.L'].translation;axis=(pole.matrix_world.to_3x3()@Vector((0,0,1))).normalized();dg=bpy.context.evaluated_depsgraph_get();ob=shaft.evaluated_get(dg);me=ob.to_mesh()
 try:sv=np.asarray([list(ob.matrix_world@v.co) for v in me.vertices])
 finally:ob.to_mesh_clear()
 centre=Vector(sv.mean(0));d=sv-sv.mean(0);az=np.asarray(axis);radius=float(np.median(np.linalg.norm(d-(d@az)[:,None]*az,axis=1)));ip=indexA.lerp(indexB,.6);radial=ip-centre;radial-=axis*radial.dot(axis);radial.normalize();lengths=[(M.to_3x3()@(base[n].to_3x3().col[1]*B[n].length)).length for n in changed]
 groups={k:{g.index for g in body.vertex_groups if g.name in ns} for k,ns in dict(thumb=['finger1-3.L'],index=['finger2-1.L'],allthumb=changed).items()}
 def skin():
  ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
  try:return {k:np.asarray([list(ev.matrix_world@v.co) for v in me.vertices if sum(g.weight for g in v.groups if g.group in ids)>.55]) for k,ids in groups.items()}
  finally:ev.to_mesh_clear()
 if e['phase']=='inspect':
  rig['thumb475_origin']=SOURCE_SHA;fail.atomic_json(out/'thumb475.json',dict(context=ctx,phase='inspect',thumb_lengths=lengths,index_proximal=[list(indexA),list(indexB)],thumb_root=list(root),scope='Actual retained hand/shaft source; thumb not yet corrected.'));return dict(report='thumb475.json')
 trials=[];best=None
 for pad in [.018,.022,.026]:
  for height in [.004,.010]:
   for bias in [0,.010]:
    tip=ip+radial*pad+axis*height;aim=tip+radial*bias;p1=root+(aim-root).normalized()*lengths[0];dist=(tip-p1).length
    if not abs(lengths[1]-lengths[2])+.001<dist<sum(lengths[1:])-.001:trials.append(dict(params=[pad,height,bias],infeasible=True));continue
    p2=Vector(load('nihang_support').bend_joint(p1,tip,lengths[1],lengths[2],radial));points=[root,p1,p2,tip];mats={n:m.copy() for n,m in base.items()}
    for j,n in enumerate(changed):
     direction=M.inverted().to_3x3()@(points[j+1]-points[j]);rest=base[n].to_3x3();rot=rest.col[1].normalized().rotation_difference(direction.normalized()).to_matrix()@rest;m=rot.to_4x4();m.translation=M.inverted()@points[j];mats[n]=m;rig.pose.bones[n].matrix=m;bpy.context.view_layer.update()
    ss=skin();delta=ss['allthumb']-np.asarray(centre);sdf=np.linalg.norm(delta-(delta@az)[:,None]*az,axis=1)-radius;penetration=max(0.,float(-sdf.min()));g=gap(ss['thumb'],ss['index']);bonegap=point_segment(np.asarray(tip),np.asarray(indexA),np.asarray(indexB));quality=dict(shaft_penetration=penetration,index_gap=g,bone_overlap=max(0.,.013-bonegap));score=1000*max(0,penetration-.002)**2+g*g+1000*quality['bone_overlap']**2
    row=dict(params=[pad,height,bias],quality=quality,score=score,points=[list(p) for p in points],thumb_tip_to_index_axis=bonegap);trials.append(row)
    if best is None or score<best[0]:best=(score,mats,row)
 if best is None:fail.atomic_json(out/'thumb475.json',dict(context=ctx,trials=trials));raise ValueError('THUMB475_UNREACHABLE')
 _,wanted,result=best;desired={f:old[f]['bones'] if f!=303 else wanted for f in FRAMES};rows,prediction=load('nihang_spear436').bake_channels(B,desired,list(FRAMES),changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
 for n in changed:
  rig.pose.bones[n].rotation_mode='QUATERNION'
  for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,rig.pose.bones[n].path_from_id()+'.'+prop,[a[j] for a in rows[n]],list(FRAMES),bpy)
 worst={k:None for k in DEFINITION}
 for f in FRAMES:
  scene.frame_set(f);bpy.context.view_layer.update()
  for n in names:
   k='pose' if f==303 and n in changed else 'frozen';worst[k]=fail.maximum(worst[k],fail.matrix_error(rig.pose.bones[n].matrix,desired[f][n],f,n))
  worst['pole']=fail.maximum(worst['pole'],fail.matrix_error(pole.matrix_world,old[f]['pole'],f,'Shaft unchanged'))
  worst['horse']=fail.maximum(worst['horse'],dict(value=int(hs()!=old[f]['horse']),frame=f,entity='Accepted horse',expected=0,actual=0))
  for ob in reins:
   now=np.asarray([list(ob.matrix_world@Vector(p.co[:3])) for p in ob.data.splines[0].points]);v=float(np.max(np.abs(now-old[f]['reins'][ob.name])));worst['reins']=fail.maximum(worst['reins'],dict(value=v,frame=f,entity=ob.name,expected=0,actual=v))
 scene.frame_set(303);bpy.context.view_layer.update()
 for j in [1,2]:
  before=(B[changed[j]].head_local-B[changed[j-1]].head_local).length;after=(rig.pose.bones[changed[j]].head-rig.pose.bones[changed[j-1]].head).length;worst['segments']=fail.maximum(worst['segments'],dict(value=abs(before-after),frame=303,entity=changed[j],expected=before,actual=after))
 vals={k:dict(v,threshold=DEFINITION[k],space='Native matrix/length or world curve') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'post_bake',vals)
 if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('THUMB475_PRESERVATION')
 ss=skin();delta=ss['allthumb']-np.asarray(centre);sdf=np.linalg.norm(delta-(delta@az)[:,None]*az,axis=1)-radius;result['quality'].update(shaft_penetration=max(0.,float(-sdf.min())),index_gap=gap(ss['thumb'],ss['index']));rig['thumb475_static']=1;fail.atomic_json(out/'thumb475.json',dict(context=ctx,phase='static',guard=vals,quality=result['quality'],quality_thresholds=QUALITY_DEFINITION,chosen=result['params'],trials=trials,points=result['points'],scope='Thumb opposition303only; no motion, self-volume or whole-grasp art approval. Numeric skin gap not proof against smushing.'))
 qm={k:dict(value=v,threshold=QUALITY_DEFINITION[k],frame=303,entity=k,expected=QUALITY_DEFINITION[k],actual=v,space='World metres; numerical veto not anatomical approval') for k,v in result['quality'].items()}
 if any(v['value']>v['threshold'] for v in qm.values()):
  before=scene.camera;res=(scene.render.resolution_x,scene.render.resolution_y,scene.cycles.samples,scene.render.filepath);cam=load('nihang_control').diagnostic_camera(bpy,'leader_left_chain434_reverse')
  try:scene.camera=cam;scene.render.resolution_x=scene.render.resolution_y=432;scene.cycles.samples=2;scene.render.filepath=str(out/'UNQUALIFIED-thumb475.png');bpy.ops.render.render(write_still=True)
  finally:scene.camera=before;scene.render.resolution_x,scene.render.resolution_y,scene.cycles.samples,scene.render.filepath=res;bpy.data.objects.remove(cam,do_unlink=True)
 fail.write_guard(out,ctx,QUALITY,'actual_contact',qm)
 if any(v['value']>v['threshold'] for v in qm.values()):raise ValueError('THUMB475_CONTACT')
 return dict(report='thumb475.json')
