"""Closed source query and fixed shaft-station arm target/qualified transfer."""
import hashlib,importlib.util,json,math
from pathlib import Path
import numpy as np
KIND='mounted_spear455_inspect'
SOURCE_SHA='2c13e374d62919a70bde9bc9e9cba2da301094d70bb1a5a4570e5bff1a1daafa'
CURRENT455_SHA='e4fe22fe7eafb28cb78200dab5806eda899905a84b3d67c9493614e03516ca78'
FRAMES=tuple(range(252,392))

def validate(e):
    if e!={'kind':KIND,'target':'mounted leader'}:raise ValueError('SPEAR455_INSPECT_SCOPE')
    return e

def load(name):
    spec=importlib.util.spec_from_file_location('spear455_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def angle_degrees(s,e,w):
    a=np.asarray(s)-np.asarray(e);b=np.asarray(w)-np.asarray(e);den=np.linalg.norm(a)*np.linalg.norm(b)
    if den<1e-10:raise ValueError('SPEAR455_DEGENERATE_ARM')
    return math.degrees(math.acos(float(np.clip(np.dot(a,b)/den,-1.,1.))))

def station_candidates(s,e,w,axis,angle=90.):
    s,e,w,axis=[np.asarray(v,dtype=float) for v in [s,e,w,axis]]
    if any(v.shape!=(3,) or not np.isfinite(v).all() for v in [s,e,w,axis]):raise ValueError('SPEAR455_FINITE_INPUT')
    l1=np.linalg.norm(e-s);l2=np.linalg.norm(w-e);a=float(axis@axis)
    if min(l1,l2,a)<1e-10 or not 0<angle<180:raise ValueError('SPEAR455_DEGENERATE_ARM')
    v=w-s;b=2*float(v@axis);c=float(v@v)-(l1*l1+l2*l2-2*l1*l2*math.cos(math.radians(angle)));disc=b*b-4*a*c
    if disc<0:return []
    return sorted(set([(-b-math.sqrt(disc))/(2*a),(-b+math.sqrt(disc))/(2*a)]),key=abs)

def feasibility(row,offset):
    s,e,w,axis=[np.asarray(row[k],dtype=float) for k in ['shoulder','elbow','wrist','axis_rig_per_world_m']];l1=np.linalg.norm(e-s);l2=np.linalg.norm(w-e);d=np.linalg.norm(w+offset*axis-s)
    reachable=abs(l1-l2)+1e-6<d<l1+l2-1e-6
    value=(l1*l1+l2*l2-d*d)/(2*l1*l2)
    return dict(frame=row['frame'],reachable=bool(reachable),angle=math.degrees(math.acos(float(np.clip(value,-1,1)))) if reachable else None,distance=float(d),source_angle=angle_degrees(s,e,w))

def run(bpy,out,e):
    validate(e);failure=load('nihang_spear436').failure_tools();context=failure.native_context(out,__file__)
    if context['source']['sha256'] not in {SOURCE_SHA,CURRENT455_SHA}:raise ValueError('SPEAR455_WRONG_SOURCE')
    scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];shaft=bpy.data.objects['leader spear shaft'];saved=scene.frame_current
    if saved!=333:raise ValueError('SPEAR455_SOURCE_CLOCK')
    from mathutils import Vector
    def capture():return {o.name:np.asarray([o.matrix_world[:]]+[p.matrix[:] for p in o.pose.bones],dtype=float) for o in [rig,horse]}|{pole.name:np.asarray([pole.matrix_world[:]],dtype=float)}
    before=capture();report=dict(source=context['source'],rows=[],flag={},preservation={},scope='Read-only actual arm/pole ownership and analytic reach. No authoring, art proof or direct AV.')
    try:
        report['owners']={o.name:dict(type=o.type,parent=o.parent.name if o.parent else None,parent_type=o.parent_type,parent_bone=o.parent_bone,matrix_world=[list(r) for r in o.matrix_world],matrix_local=[list(r) for r in o.matrix_local],constraints=[dict(name=c.name,type=c.type,target=getattr(getattr(c,'target',None),'name',None)) for c in o.constraints]) for o in [rig,pole,shaft]}
        report['shaft_representation']=shaft.type;report['shaft_local_bounds']=[[min(p[k] for p in shaft.bound_box),max(p[k] for p in shaft.bound_box)] for k in range(3)]
        report['rig_scale_singular_values']=np.linalg.svd(np.asarray(rig.matrix_world)[:3,:3],compute_uv=False).tolist()
        for f in FRAMES:
            scene.frame_set(f);bpy.context.view_layer.update();get=lambda n:list(rig.pose.bones[n].matrix.translation);axis_world=(pole.matrix_world.to_3x3()@Vector((0,0,1))).normalized();axis_rig=rig.matrix_world.inverted().to_3x3()@axis_world
            row=dict(frame=f,shoulder=get('upperarm01.L'),elbow=get('lowerarm01.L'),wrist=get('wrist.L'),axis_rig_per_world_m=list(axis_rig),pole_world=[list(r) for r in pole.matrix_world],rig_world=[list(r) for r in rig.matrix_world],hand_matrix=[list(r) for r in rig.pose.bones['wrist.L'].matrix]);row['source_angle']=angle_degrees(row['shoulder'],row['elbow'],row['wrist'])
            row['arms457']={n:dict(matrix=[list(r) for r in rig.pose.bones[n].matrix],head=list(rig.pose.bones[n].head),tail=list(rig.pose.bones[n].tail),rest=[list(r) for r in rig.data.bones[n].matrix_local]) for n in rig.data.bones.keys() if n.startswith(('upperarm','lowerarm','wrist','finger','metacarpal'))}
            report['rows'].append(row)
        report['candidates']=[]
        for f in [333,343]:
            row=next(x for x in report['rows'] if x['frame']==f)
            for offset in station_candidates(row['shoulder'],row['elbow'],row['wrist'],row['axis_rig_per_world_m']):
                if abs(offset)>.35:continue
                checks=[feasibility(r,offset) for r in report['rows']];angles=[r['angle'] for r in checks if r['reachable']];report['candidates'].append(dict(anchor=f,offset_world_m=offset,checks=checks,infeasible=[r['frame'] for r in checks if not r['reachable']],min_angle=min(angles) if angles else None,max_angle=max(angles) if angles else None))
        flag=bpy.data.objects.get('MF363 physically solved tied pennant');text=bpy.data.texts.get('MF363 cloth provenance DATA.json');provenance=json.loads(text.as_string()) if text else None
        report['flag']=dict(exists=flag is not None,parent=flag.parent.name if flag and flag.parent else None,shape_keys=len(flag.data.shape_keys.key_blocks) if flag and flag.data.shape_keys else 0,provenance=provenance)
        mats=[]
        for f in range(230,419):scene.frame_set(f);bpy.context.view_layer.update();mats.append([list(r) for r in pole.matrix_world])
        actual=hashlib.sha256(np.asarray(mats,dtype='<f8').tobytes()).hexdigest();report['flag']['current_pole_230_418_sha256']=actual;report['flag']['matches_recorded_pole']=bool(provenance and actual==provenance.get('pole_matrix_sha256'))
    finally:
        scene.frame_set(saved);bpy.context.view_layer.update();after=capture()
        report['preservation']={name:dict(value=float(np.abs(after[name]-old).max()),threshold=1e-5) for name,old in before.items()};failure.atomic_json(out/'spear455-inspect.json',report)
    if any(v['value']>v['threshold'] for v in report['preservation'].values()):raise ValueError('SPEAR455_INSPECT_DRIFT')
    return dict(report='spear455-inspect.json',scope=report['scope'])

STATION_KIND='mounted_spear455_station'
STATION_SOURCE='SPEAR455_STATION_SOURCE'
STATION_SOURCE_DEFINITION={'source_valid':0}
STATION_GUARD='SPEAR455_STATION_PRESERVATION'
STATION_DEFINITION=dict(pose=1e-5,frozen=1e-5,pole=1e-5,horse=0,segments=1e-5,local_hand=1e-5,outside=1e-5,static_form=1e-5,target_valid=0,flag_data=0)

def validate_station(e):
    if set(e)!={'kind','target','phase','offset'} or e['kind']!=STATION_KIND or e['target']!='mounted leader' or e['phase'] not in {'static','transfer'}:raise ValueError('STATION455_SCOPE')
    if type(e['offset']) not in (float,int) or not math.isfinite(e['offset']) or not -.30<=e['offset']<=.30:raise ValueError('STATION455_OFFSET')
    return e

def station_elbow(s,e,w,nw):
    s,e,w,nw=[np.asarray(v,dtype=float) for v in [s,e,w,nw]];l1=np.linalg.norm(e-s);l2=np.linalg.norm(w-e);v=nw-s;d=np.linalg.norm(v)
    if min(l1,l2,d)<1e-7 or not abs(l1-l2)+1e-6<d<l1+l2-1e-6:raise ValueError('STATION455_REACH')
    u=v/d;a=(l1*l1-l2*l2+d*d)/(2*d);center=s+a*u;radius=math.sqrt(max(0.,l1*l1-a*a));ideal=nw-(w-e)/l2*l2;q=ideal-center;q-=u*np.dot(q,u)
    if np.linalg.norm(q)<1e-7:q=e-center;q-=u*np.dot(q,u)
    if np.linalg.norm(q)<1e-7:raise ValueError('STATION455_PLANE')
    ne=center+q/np.linalg.norm(q)*radius
    if np.linalg.norm(ne-e)>.35:raise ValueError('STATION455_ELBOW_EXCURSION')
    return ne.tolist()

def station(bpy,out,e):
    validate_station(e);failure=load('nihang_spear436').failure_tools();context=failure.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];flag=bpy.data.objects['MF363 physically solved tied pennant'];phase=e['phase'];offset=float(e['offset']);saved_phase=rig.get('spear455_phase');source_ok=(context['source']['sha256']==SOURCE_SHA and not saved_phase) if phase=='static' else (saved_phase=='static' and abs(float(rig.get('spear455_offset',1e9))-offset)<1e-12 and rig.get('spear455_source')==SOURCE_SHA)
    failure.write_guard(out,context,STATION_SOURCE,'before_authoring',dict(source_valid=dict(value=int(not source_ok),threshold=0,frame=333,entity='Exact375source or qualified455static station parent',expected=SOURCE_SHA if phase=='static' else 'same-offset static343source marker + Bridge target_form',actual=context['source']['sha256'],space='source/phase contract')))
    if not source_ok:raise ValueError('STATION455_SOURCE')
    from mathutils import Matrix,Vector
    names=list(rig.data.bones.keys());hand=[n for n in names if n.endswith('.L') and n.startswith(('wrist','finger','metacarpal'))];changed=sorted(set(hand)|{'upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L'});frames=list(FRAMES);editframes={343} if phase=='static' else set(frames)-{343};old={};desired={};report=[]
    def sig(o):return np.asarray([o.matrix_world[:]]+[p.matrix[:] for p in o.pose.bones],dtype='<f4').tobytes()
    def flag_sig():
        blocks=flag.data.shape_keys.key_blocks if flag.data.shape_keys else [];return hashlib.sha256(np.asarray([[list(p.co) for p in b.data] for b in blocks],dtype='<f4').tobytes()).hexdigest()
    before_flag=flag_sig();incoming_form=json.loads(rig.get('spear455_static343','{}')) if phase=='transfer' else {};pre_form=0.
    if phase=='transfer' and set(incoming_form)!=set(changed):raise ValueError('STATION455_INCOMPLETE_STATIC_FORM')
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();m={n:rig.pose.bones[n].matrix.copy() for n in names};old[f]=dict(bones=m,horse=sig(horse),pole=pole.matrix_world.copy());target={n:x.copy() for n,x in m.items()}
        if f==343 and phase=='transfer':pre_form=max(failure.matrix_error(m[n],Matrix(incoming_form[n]),f,n)['value'] for n in changed)
        if f in editframes:
            axis=(pole.matrix_world.to_3x3()@Vector((0,0,1))).normalized();delta=rig.matrix_world.inverted().to_3x3()@(axis*offset);s0,el,w=[m[n].translation.copy() for n in ['upperarm01.L','lowerarm01.L','wrist.L']];nw=w+delta
            try:ne=Vector(station_elbow(s0,el,w,nw))
            except ValueError as error:
                failure.write_guard(out,context,STATION_GUARD,'target_solve',dict(target_valid=dict(value=1,threshold=0,frame=f,entity='Larm station solve',expected='reachable fixed-length support',actual=str(error),space='rig coordinates')));raise
            for n in hand:target[n].translation+=delta
            for stems,a,z,na,nz in [(('upperarm01','upperarm02'),s0,el,s0,ne),(('lowerarm01','lowerarm02'),el,w,ne,nw)]:
                transform=Matrix.Translation(na)@(z-a).normalized().rotation_difference((nz-na).normalized()).to_matrix().to_4x4()@Matrix.Translation(-a)
                for stem in stems:target[stem+'.L']=transform@m[stem+'.L']
        desired[f]=target;report.append(dict(frame=f,edited=f in editframes,source_angle=angle_degrees(m['upperarm01.L'].translation,m['lowerarm01.L'].translation,m['wrist.L'].translation),target_angle=angle_degrees(target['upperarm01.L'].translation,target['lowerarm01.L'].translation,target['wrist.L'].translation)))
    if pre_form>1e-5:
        failure.write_guard(out,context,STATION_GUARD,'incoming_static',dict(static_form=dict(value=pre_form,threshold=1e-5,frame=343,entity='qualified343form',expected='retained static matrices',actual='source drift',space='rig matrix entries')));raise ValueError('STATION455_STATIC_FORM_DRIFT')
    rows,prediction=load('nihang_spear436').bake_channels(rig.data.bones,desired,frames,changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
    for n in changed:
        pb=rig.pose.bones[n];pb.rotation_mode='QUATERNION'
        for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,pb.path_from_id()+'.'+prop,[r[j] for r in rows[n]],frames,bpy)
    after_flag=flag_sig();worst={k:None for k in STATION_DEFINITION}
    def track(k,row):worst[k]=failure.maximum(worst[k],row)
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();prior=old[f]['bones']
        for n in names:
            actual=rig.pose.bones[n].matrix;track('pose' if n in changed else 'frozen',failure.matrix_error(actual,desired[f][n] if n in changed else prior[n],f,n))
            if f not in editframes and n in changed:track('outside',failure.matrix_error(actual,prior[n],f,n))
        track('pole',failure.matrix_error(pole.matrix_world,old[f]['pole'],f,pole.name));track('horse',dict(value=int(sig(horse)!=old[f]['horse']),frame=f,entity='horse.rig',expected='exact source signatures',actual='source signature compared'))
        inv=rig.pose.bones['wrist.L'].matrix.inverted();oi=prior['wrist.L'].inverted()
        for n in hand:track('local_hand',failure.matrix_error(inv@rig.pose.bones[n].matrix,oi@prior[n],f,n))
        for a,z in [('upperarm01.L','lowerarm01.L'),('lowerarm01.L','wrist.L')]:
            before=(prior[z].translation-prior[a].translation).length;after=(rig.pose.bones[z].matrix.translation-rig.pose.bones[a].matrix.translation).length;track('segments',dict(value=abs(after-before),frame=f,entity=a+'->'+z,expected=before,actual=after))
        track('static_form',dict(value=pre_form,frame=343,entity='incoming343target',expected='unchanged qualified target for transfer;0not-applicable to new static target',actual=pre_form));track('target_valid',dict(value=0,frame=f,entity='analytic Larm support',expected='reachable',actual='solve complete'));track('flag_data',dict(value=int(after_flag!=before_flag),frame=f,entity=flag.name,expected=before_flag,actual=after_flag))
    metrics={k:dict(v,threshold=STATION_DEFINITION[k],space='rig matrix entries/segment lengths; exact horse and flag data signatures') for k,v in worst.items()};failure.write_guard(out,context,STATION_GUARD,'post_bake',metrics)
    if any(v['value']>v['threshold'] for v in metrics.values()):raise ValueError('STATION455_PRESERVATION')
    rig['spear455_phase']=phase;rig['spear455_offset']=offset;rig['spear455_source']=SOURCE_SHA
    if phase=='static':
        scene.frame_set(343);bpy.context.view_layer.update();rig['spear455_static343']=json.dumps({n:[list(row) for row in rig.pose.bones[n].matrix] for n in changed})
    scene.frame_set(333);bpy.context.view_layer.update();failure.atomic_json(out/'station455.json',dict(context=context,recipe=e,guard=metrics,frames=report,changed=changed,prediction=prediction,source_flag_cache='Known provenance mismatch from378; unchanged here, not qualified. Final integration must resolve it.',scope='Static343target or qualified-source constant station transfer; actual skin/contact and AVreview still required.'))
    return dict(report='station455.json',scope='Arm/shaft station source target or transfer; no automatic art/AVpass.')
