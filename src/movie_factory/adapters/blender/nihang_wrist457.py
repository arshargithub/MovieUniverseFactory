"""Closed neutral-wrist source target and qualified-source motion transfer."""
import hashlib,importlib.util,json,math
from pathlib import Path
import numpy as np

KIND='mounted_wrist457'
SOURCE_SHA='e4fe22fe7eafb28cb78200dab5806eda899905a84b3d67c9493614e03516ca78'
FRAMES=tuple(range(252,392))
TARGETS=(318,333)

def support(frame):
    if frame<=303 or frame>=333:return 0.
    t=(frame-303)/15 if frame<=318 else (333-frame)/15
    return t*t*t*(10+t*(-15+6*t))
SOURCE_GUARD='WRIST457_SOURCE'
SOURCE_DEFINITION={'source_valid':0}
GUARD='WRIST457_PRESERVATION'
DEFINITION=dict(pose=1e-5,frozen=1e-5,pole=1e-5,horse=0,local_hand=1e-5,
                wrist_position=1e-5,arm_lengths=1e-5,rein_prefix=1e-5,outside=1e-5,static_form=1e-5)

def validate(e):
    if set(e)!={'kind','target','phase','amount','outward'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'static','transfer'}:
        raise ValueError('WRIST457_SCOPE')
    if type(e['amount']) not in (int,float) or not math.isfinite(e['amount']) or not .5<=e['amount']<=1.:
        raise ValueError('WRIST457_AMOUNT')
    if type(e['outward']) not in (int,float) or not math.isfinite(e['outward']) or not 0<=e['outward']<=.08:raise ValueError('WRIST457_OUTWARD')
    return e

def load(name):
    s=importlib.util.spec_from_file_location('wrist457_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def run(bpy,out,e):
    validate(e)
    from mathutils import Matrix,Vector
    fail=load('nihang_spear436').failure_tools();context=fail.native_context(out,__file__)
    scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];bones=rig.data.bones
    phase=e['phase'];amount=float(e['amount']);outward=float(e['outward']);marker=rig.get('wrist457_phase')
    ok=(context['source']['sha256']==SOURCE_SHA and not marker) if phase=='static' else (marker=='static' and rig.get('wrist457_source')==SOURCE_SHA and abs(rig.get('wrist457_amount',-1)-amount)<1e-12 and abs(rig.get('wrist457_outward',-1)-outward)<1e-12)
    fail.write_guard(out,context,SOURCE_GUARD,'before_authoring',dict(source_valid=dict(value=int(not ok),threshold=0,frame=333,entity='exact381source or qualified same-amount static333parent',expected=SOURCE_SHA if phase=='static' else 'static333marker+Bridge target_form',actual=context['source']['sha256'],space='source/phase contract')))
    if not ok:raise ValueError('WRIST457_SOURCE')
    names=list(bones.keys());hand=[n for n in names if n.endswith('.R') and n.startswith(('wrist','metacarpal','finger'))];changed=sorted(set(hand)|{'upperarm01.R','upperarm02.R','lowerarm01.R','lowerarm02.R'});frames=list(FRAMES);editframes=set(TARGETS) if phase=='static' else set(frames)-set(TARGETS);saved={};desired={};metrics={k:None for k in DEFINITION};records=[]
    reins=sorted([o for o in bpy.data.objects if o.name.startswith('leader supported rein292')],key=lambda o:o.name)
    if len(reins)!=2 or any(o.type!='CURVE' or len(o.data.splines)!=1 or len(o.data.splines[0].points)<10 for o in reins):raise ValueError('WRIST457_REINS')
    signature=lambda:np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    static=json.loads(rig.get('wrist457_static','{}')) if phase=='transfer' else {}
    if phase=='transfer' and set(static)!=set(map(str,TARGETS)):raise ValueError('WRIST457_STATIC_COVERAGE')
    preform=0.
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();old={n:rig.pose.bones[n].matrix.copy() for n in names};paths=[[o.matrix_world@Vector(p.co[:3]) for p in o.data.splines[0].points] for o in reins]
        saved[f]=dict(bones=old,horse=signature(),pole=pole.matrix_world.copy(),paths=paths)
        target={n:m.copy() for n,m in old.items()}
        if f in TARGETS and phase=='transfer':
            if set(static[str(f)])!=set(changed):raise ValueError('WRIST457_STATIC_BONES')
            preform=max(preform,*(fail.matrix_error(old[n],Matrix(static[str(f)][n]),f,n)['value'] for n in changed))
        if f in editframes:
            shift=Vector((-outward,outward*2/9,outward*2/9))*support(f);wrist=old['wrist.R'];NW=wrist.translation+shift
            if shift.length:
                S,E,W=[old[n].translation for n in ('upperarm01.R','lowerarm01.R','wrist.R')];NE=Vector(load('nihang_spear455').station_elbow(S,E,W,NW))
                for stems,a,z,na,nz in [(('upperarm01','upperarm02'),S,E,S,NE),(('lowerarm01','lowerarm02'),E,W,NE,NW)]:
                    transform=Matrix.Translation(na)@(z-a).normalized().rotation_difference((nz-na).normalized()).to_matrix().to_4x4()@Matrix.Translation(-a)
                    for stem in stems:target[stem+'.R']=transform@old[stem+'.R']
            neutral=target['lowerarm02.R']@bones['lowerarm02.R'].matrix_local.inverted()@bones['wrist.R'].matrix_local
            q=wrist.to_quaternion().normalized().slerp(neutral.to_quaternion().normalized(),amount)
            nw=Matrix.LocRotScale(NW,q,wrist.to_scale());delta=nw@wrist.inverted()
            for n in hand:target[n]=delta@old[n]
        desired[f]=target
        if f in {276,303,314,324,333,343,350,367}:
            v=target['wrist.R'].translation-target['lowerarm01.R'].translation;p=sum((target[f'finger{k}-1.R'].translation for k in range(2,6)),Vector())/4-target['wrist.R'].translation
            records.append(dict(frame=f,edited=f in editframes,forearm_palm_angle=math.degrees(v.angle(p)),wrist=[list(x) for x in target['wrist.R']]))
    if preform>1e-5:
        fail.write_guard(out,context,GUARD,'incoming_static',dict(static_form=dict(value=preform,threshold=1e-5,frame=333,entity='qualified333hand',expected='stored complete hand matrices',actual=preform,space='rig matrix entries')));raise ValueError('WRIST457_STATIC_DRIFT')
    rows,prediction=load('nihang_spear436').bake_channels(bones,desired,frames,changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
    for n in changed:
        pb=rig.pose.bones[n];pb.rotation_mode='QUATERNION'
        for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,pb.path_from_id()+'.'+prop,[r[j] for r in rows[n]],frames,bpy)
    # Preserve bit-end prefix; rebuild only final six hand-contact points.
    across=(bones['finger2-1.R'].head_local-bones['finger5-1.R'].head_local).normalized();long=bones['finger3-1.R'].head_local-bones['wrist.R'].head_local;long=(long-across*long.dot(across)).normalized();palm=across.cross(long).normalized()
    for j,o in enumerate(reins):
        tracks=[]
        for f in frames:
            scene.frame_set(f);bpy.context.view_layer.update();path=saved[f]['paths'][j];new=[p.copy() for p in path]
            if f in editframes:
                mapping=rig.matrix_world@rig.pose.bones['wrist.R'].matrix@bones['wrist.R'].matrix_local.inverted();ax=(mapping.to_3x3()@across).normalized();pa=(mapping.to_3x3()@palm).normalized();world=lambda n:rig.matrix_world@rig.pose.bones[n+'.R'].head
                entry=(world('finger4-2')+world('finger5-2'))*.5+pa*.003;exit=(world('finger2-2')+world('finger1-3'))*.5;start=max(len(path)-6,math.ceil(len(path)*.65));count=len(path)-start;anchor=path[start-1];sign=(-1,1)[j]
                for i in range(count):
                    u=(i+1)/count;new[start+i]=anchor.lerp(entry+ax*(sign*.002),u/.6) if u<.6 else (entry+ax*(sign*.002)).lerp(exit+ax*(sign*.002),(u-.6)/.4)
            inv=o.matrix_world.inverted();tracks.append([[*(inv@p),1.] for p in new])
        for i in range(len(o.data.splines[0].points)):replace(o.data,f'splines[0].points[{i}].co',[r[i] for r in tracks],frames,bpy)
    def track(k,row):metrics[k]=fail.maximum(metrics[k],row)
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();old=saved[f]['bones']
        for n in names:
            actual=rig.pose.bones[n].matrix;track('pose' if n in changed else 'frozen',fail.matrix_error(actual,desired[f][n] if n in changed else old[n],f,n))
            if f not in editframes and n in changed:track('outside',fail.matrix_error(actual,old[n],f,n))
        inv=rig.pose.bones['wrist.R'].matrix.inverted();oi=old['wrist.R'].inverted()
        for n in hand:track('local_hand',fail.matrix_error(inv@rig.pose.bones[n].matrix,oi@old[n],f,n))
        track('wrist_position',dict(value=(rig.pose.bones['wrist.R'].matrix.translation-desired[f]['wrist.R'].translation).length,frame=f,entity='wrist.R',expected=list(desired[f]['wrist.R'].translation),actual=list(rig.pose.bones['wrist.R'].matrix.translation)))
        for a,z in [('upperarm01.R','lowerarm01.R'),('lowerarm01.R','wrist.R')]:
            before=(old[z].translation-old[a].translation).length;after=(rig.pose.bones[z].matrix.translation-rig.pose.bones[a].matrix.translation).length;track('arm_lengths',dict(value=abs(after-before),frame=f,entity=a+'->'+z,expected=before,actual=after))
        track('pole',fail.matrix_error(pole.matrix_world,saved[f]['pole'],f,pole.name));track('horse',dict(value=int(signature()!=saved[f]['horse']),frame=f,entity='horse.rig',expected='exact source float32 signatures',actual='compared'))
        track('static_form',dict(value=preform,frame=333,entity='retained333target',expected=0,actual=preform))
        for o,path in zip(reins,saved[f]['paths']):
            start=max(len(path)-6,math.ceil(len(path)*.65))
            for i in range(start):track('rein_prefix',dict(value=(o.matrix_world@Vector(o.data.splines[0].points[i].co[:3])-path[i]).length,frame=f,entity=o.name+':'+str(i),expected=list(path[i]),actual=list(o.matrix_world@Vector(o.data.splines[0].points[i].co[:3]))))
    values={k:dict(v,threshold=DEFINITION[k],space='rig/world entries and distances; exact horse signature') for k,v in metrics.items()};fail.write_guard(out,context,GUARD,'post_bake',values)
    if any(v['value']>v['threshold'] for v in values.values()):raise ValueError('WRIST457_PRESERVATION')
    rig['wrist457_phase']=phase;rig['wrist457_source']=SOURCE_SHA;rig['wrist457_amount']=amount;rig['wrist457_outward']=outward
    if phase=='static':
        targets={}
        for f in TARGETS:
            scene.frame_set(f);bpy.context.view_layer.update();targets[str(f)]={n:[list(r) for r in rig.pose.bones[n].matrix] for n in changed}
        rig['wrist457_static']=json.dumps(targets)
    scene.frame_set(333);bpy.context.view_layer.update();clearance=load('nihang_hand433').horse_clearance454(bpy,scene,list(TARGETS) if phase=='static' else list(range(276,368)));scene.frame_set(333);bpy.context.view_layer.update();fail.atomic_json(out/'wrist457.json',dict(context=context,recipe=e,guard=values,records=records,clearance=clearance,frames=frames,editframes=sorted(editframes),changed=changed,prediction=prediction,scope='Rigid local fist with rest-relative neutral wrist, coupled bounded supporting Rarm, unchanged pole/horse; native skin/contact and performance require actual proof.'))
    return dict(report='wrist457.json',scope='Static333target or qualified-source transfer; no automatic art/AVpass.')
