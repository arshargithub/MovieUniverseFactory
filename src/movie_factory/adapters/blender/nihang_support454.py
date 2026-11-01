"""Shot-specific supported right-hand displacement, separate from finger posing.

Preserve the incoming local hand form. Existing441can subsequently articulate
fingers from this corrected wrist path without reapplying the displacement.
"""
import importlib.util,json,math,hashlib
from pathlib import Path
import numpy as np
KIND='mounted_right_support454'
GUARD_ID='REIN454_SUPPORT_PRESERVATION'
GUARD_DEFINITION=dict(pose=1e-5,frozen=1e-5,pole=1e-5,horse=0,rein_prefix=1e-5,
                      arm_lengths=1e-5,local_hand=1e-5,outside_window=1e-5,target_valid=0)
ARM=('upperarm01.R','upperarm02.R','lowerarm01.R','lowerarm02.R','wrist.R')


def validate(e):
    if set(e)!={'kind','target','delta'} or e['kind']!=KIND or e['target']!='mounted leader':raise ValueError('SUPPORT454_SCOPE')
    d=e['delta']
    if not isinstance(d,list) or len(d)!=3 or any(type(x) not in (int,float) or not math.isfinite(x) or abs(x)>.15 for x in d) or np.linalg.norm(d)>.16:raise ValueError('SUPPORT454_DELTA')
    return e


def weight(frame):
    if frame<=314 or frame>=350:return 0.
    t=(frame-314)/19 if frame<=333 else (350-frame)/17
    return t*t*t*(10+t*(-15+6*t))


def load(name):
    spec=importlib.util.spec_from_file_location('support454_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def run(bpy,out,e):
    return _run(bpy,out,e)


def _run(bpy,out,e,*,weight_fn=weight,allow_supported=False):
    validate(e)
    from mathutils import Matrix,Vector
    scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];bones=rig.data.bones
    if rig.get('right_support454') and not allow_supported:raise ValueError('SUPPORT454_REAPPLY')
    if rig.get('rein441_phase')!='static':raise ValueError('SUPPORT454_STATIC_GRASP_SOURCE')
    failure=load('nihang_spear436').failure_tools();context=failure.native_context(out,__file__)
    names=list(bones.keys());hand=[n for n in names if n.endswith('.R') and n.startswith(('wrist','finger','metacarpal'))];changed=sorted(set(hand)|set(ARM));frames=list(range(252,392));saved={};desired={}
    reins=sorted([o for o in bpy.data.objects if o.name.startswith('leader supported rein292')],key=lambda o:o.name)
    if len(reins)!=2 or any(o.type!='CURVE' or len(o.data.splines)!=1 or len(o.data.splines[0].points)<10 for o in reins):raise ValueError('SUPPORT454_REINS')
    def sig():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();old={n:rig.pose.bones[n].matrix.copy() for n in names};paths=[[o.matrix_world@Vector(p.co[:3]) for p in o.data.splines[0].points] for o in reins]
        saved[f]=dict(bones=old,horse=sig(),pole=pole.matrix_world.copy(),paths=paths,world=rig.matrix_world.copy());mats={n:m.copy() for n,m in old.items()};delta=Vector(e['delta'])*weight_fn(f)
        for n in hand:mats[n].translation+=delta
        if weight_fn(f):
            s,elbow,w=[old[n].translation for n in ('upperarm01.R','lowerarm01.R','wrist.R')];nw=mats['wrist.R'].translation
            try:ne=Vector(load('nihang_support').bend_joint(s,nw,(elbow-s).length,(w-elbow).length,elbow-s))
            except ValueError as error:
                checkpoint=dict(frame=f,recipe=e,shoulder=list(s),source_elbow=list(elbow),source_wrist=list(w),target_wrist=list(nw),lengths=[(elbow-s).length,(w-elbow).length],error=str(error))
                failure.write_guard(out,context,GUARD_ID,'target_solve',dict(target_valid=dict(value=1,threshold=0,frame=f,entity='right arm analytic support',expected='reachable nondegenerate two-link support',actual=checkpoint,space='rig coordinates')),checkpoint=checkpoint)
                raise
            for stems,a,z,na,nz in [(('upperarm01','upperarm02'),s,elbow,s,ne),(('lowerarm01','lowerarm02'),elbow,w,ne,nw)]:
                transform=Matrix.Translation(na)@(z-a).normalized().rotation_difference((nz-na).normalized()).to_matrix().to_4x4()@Matrix.Translation(-a)
                for stem in stems:mats[stem+'.R']=transform@old[stem+'.R']
        desired[f]=mats
    rows,prediction=load('nihang_spear436').bake_channels(bones,desired,frames,changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
    for n in changed:
        pb=rig.pose.bones[n];pb.rotation_mode='QUATERNION'
        for i,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,pb.path_from_id()+'.'+prop,[row[i] for row in rows[n]],frames,bpy)
    for o,j in zip(reins,range(2)):
        tracks=[]
        for f in frames:
            scene.frame_set(f);bpy.context.view_layer.update()
            path=saved[f]['paths'][j];start=max(len(path)-6,math.ceil(len(path)*.65));count=len(path)-start
            across=(bones['finger2-1.R'].head_local-bones['finger5-1.R'].head_local).normalized();long=bones['finger3-1.R'].head_local-bones['wrist.R'].head_local;long=(long-across*long.dot(across)).normalized();palm=across.cross(long).normalized()
            mapping=rig.matrix_world@rig.pose.bones['wrist.R'].matrix@bones['wrist.R'].matrix_local.inverted();ax=(mapping.to_3x3()@across).normalized();pa=(mapping.to_3x3()@palm).normalized();world=lambda n:rig.matrix_world@rig.pose.bones[n+'.R'].head
            entry=(world('finger4-2')+world('finger5-2'))*.5+pa*.003;exit=(world('finger2-2')+world('finger1-3'))*.5;anchor=path[start-1];new=[p.copy() for p in path];sign=(-1,1)[j]
            for i in range(count):
                u=(i+1)/count
                new[start+i]=anchor.lerp(entry+ax*(sign*.002),u/.6) if u<.6 else (entry+ax*(sign*.002)).lerp(exit+ax*(sign*.002),(u-.6)/.4)
            inv=o.matrix_world.inverted();tracks.append([[*(inv@p),1.] for p in new])
        for i in range(len(o.data.splines[0].points)):replace(o.data,f'splines[0].points[{i}].co',[r[i] for r in tracks],frames,bpy)
    worst={k:None for k in GUARD_DEFINITION};samples=[]
    def track(k,row):worst[k]=failure.maximum(worst[k],row)
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();old=saved[f]['bones']
        actual_sig=sig();expected_sig=saved[f]['horse']
        track('horse',dict(value=float(actual_sig!=expected_sig),frame=f,entity='horse.rig',expected=hashlib.sha256(expected_sig).hexdigest(),actual=hashlib.sha256(actual_sig).hexdigest()))
        for n in names:
            actual=rig.pose.bones[n].matrix
            key='pose' if n in changed else 'frozen';expected=desired[f][n] if n in changed else old[n]
            track(key,failure.matrix_error(actual,expected,f,n))
            if weight_fn(f)==0 and n in changed:track('outside_window',failure.matrix_error(actual,old[n],f,n))
        track('pole',failure.matrix_error(pole.matrix_world,saved[f]['pole'],f,pole.name))
        wi=rig.pose.bones['wrist.R'].matrix.inverted();oi=old['wrist.R'].inverted()
        for n in hand:track('local_hand',failure.matrix_error(wi@rig.pose.bones[n].matrix,oi@old[n],f,n))
        for a,z in [('upperarm01.R','lowerarm01.R'),('lowerarm01.R','wrist.R')]:
            actual_length=(rig.pose.bones[z].matrix.translation-rig.pose.bones[a].matrix.translation).length;expected_length=(old[z].translation-old[a].translation).length
            track('arm_lengths',dict(value=abs(actual_length-expected_length),frame=f,entity=a+'->'+z,expected=expected_length,actual=actual_length))
        for o,path in zip(reins,saved[f]['paths']):
            start=max(len(path)-6,math.ceil(len(path)*.65))
            for i in range(start):
                actual_point=o.matrix_world@Vector(o.data.splines[0].points[i].co[:3]);expected_point=path[i]
                track('rein_prefix',dict(value=(actual_point-expected_point).length,frame=f,entity=o.name+':'+str(i),expected=list(expected_point),actual=list(actual_point)))
        track('target_valid',dict(value=0.,frame=f,entity='right arm analytic support',expected='reachable nondegenerate support',actual='analytic solve completed'))
        if f in {294,303,314,333,350,367}:samples.append(dict(frame=f,weight=weight_fn(f),world=tuple(rig.matrix_world@rig.pose.bones['wrist.R'].head),source_wrist=list(old['wrist.R'].translation),target_wrist=list(rig.pose.bones['wrist.R'].matrix.translation)))
    metrics={k:dict(v,threshold=GUARD_DEFINITION[k],space='rig/world units, matrix entries; horse exact signatures') for k,v in worst.items()}
    failure.write_guard(out,context,GUARD_ID,'post_bake',metrics)
    if any(worst[k]['value']>GUARD_DEFINITION[k] for k in worst):raise ValueError('SUPPORT454_PRESERVATION')
    rig['right_support454']=1;scene.frame_set(333);bpy.context.view_layer.update();load('nihang_hand433').run(bpy,out,dict(kind='mounted_hand433_control',target='mounted leader',state='inspect',side='BOTH'))
    failure.atomic_json(out/'support454.json',dict(context=context,recipe=e,guard=metrics,frames=frames,changed=changed,samples=samples,prediction=prediction,scope='Supported wrist path/local hand preserved; finger motion outside333still source, no AV/whole leader acceptance. Existing441transfer follows only after actual static form qualification.'))
    return dict(report='support454.json')
