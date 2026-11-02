"""Bounded upright spear carry. Native/cloth guards are not motion approval."""
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

KIND = 'mounted_spear469'
SOURCE_SHA = '70a23eb26f0324bfcb45d9fd3a88a5239f45bf9e2664a3ac56c669754e9e1c14'
FRAMES = tuple(range(252,392))
SOURCE_GUARD = 'SPEAR469_SOURCE'
SOURCE_DEFINITION = {'source_valid':0}
GUARD = 'SPEAR469_PRESERVATION'
DEFINITION = dict(pose=1e-5,frozen=1e-5,horse=0,segments=1e-5,
                  local_hand=1e-5,grasp=1e-5,outside=1e-5,reins=1e-5,
                  flag_actor=0,flag_horse=0,flag_pole=0,new_cache=0,pins=.006,stretch=1.7)


def validate(e):
    if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'inspect','carry'}:
        raise ValueError('SPEAR469_SCOPE')
    return e


def weight(f):
    def q(t):
        t=float(np.clip(t,0.,1.));return t*t*t*(10.-15.*t+6.*t*t)
    return q((f-252)/24.)*(1.-q((f-289)/14.))


def compact_vector(v):
    # Source289is the rejected raised/outward carry, not a positive reference.
    # Bring hand in/back/down so upper arm hangs and forearm can support shaft.
    v=np.asarray(v,float).copy();v[0]*=.5;v[1]*=.65;v[2]-=.20
    return v


def carry_point(shoulder,wrist,carry_vector,f):
    """Retain compact carry until the downstroke; no prescribed elbow angle."""
    w=weight(f)
    return np.asarray(wrist)*(1-w)+(np.asarray(shoulder)+np.asarray(carry_vector))*w


def load(name):
    s=importlib.util.spec_from_file_location('spear469_'+name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


def refresh_flag(bpy,scene,rig,horse,pole,out):
    """Invalidate and rerun original363 solver, retaining all actor inputs."""
    name='MF363 physically solved tied pennant';text=bpy.data.texts.get('MF363 cloth provenance DATA.json')
    if not text or name not in scene.objects:raise ValueError('SPEAR469_FLAG_SOURCE')
    old=json.loads(text.as_string());h=load('nihang_flag457')
    ties=h.tie_names([dict(name=o.name,type=o.type,parent=o.parent.name if o.parent else None)
                      for o in scene.objects if o.name.startswith('363 pole tie ')])
    def sig(ob):return np.asarray([ob.matrix_world[:]]+[p.matrix[:] for p in ob.pose.bones],dtype='<f4').tobytes()
    before={};mats=[]
    for f in range(230,392):
        scene.frame_set(max(252,f));bpy.context.view_layer.update();mats.append([list(r) for r in pole.matrix_world])
        if f>=252:before[f]=(sig(rig),sig(horse),np.asarray(pole.matrix_world,dtype='<f4').tobytes())
    digest=hashlib.sha256(np.asarray(mats,dtype='<f8').tobytes()).hexdigest()
    if digest==old['pole_matrix_sha256']:raise ValueError('SPEAR469_POLE_NOT_CHANGED')
    for n in [name,*ties]:bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
    text.name='MF469 retained previous cloth provenance DATA.json';scene['flag363']=0
    result=load('nihang_flag363').run(bpy,out,final_frame=391)
    new=json.loads(bpy.data.texts['MF363 cloth provenance DATA.json'].as_string())
    values=dict(flag_actor=0,flag_horse=0,flag_pole=0,new_cache=int(new['pole_matrix_sha256']!=digest or new['frames']!=[230,391]),
                pins=max(r['pin_error'] for r in result['records']),stretch=max(r['maximum_edge_stretch'] for r in result['records']))
    for f,(a,h,p) in before.items():
        scene.frame_set(f);bpy.context.view_layer.update()
        values['flag_actor']=max(values['flag_actor'],int(sig(rig)!=a))
        values['flag_horse']=max(values['flag_horse'],int(sig(horse)!=h))
        values['flag_pole']=max(values['flag_pole'],int(np.asarray(pole.matrix_world,dtype='<f4').tobytes()!=p))
    return values,dict(old=old,new=new,scope='Current-input original363 solver; visual deformation and motion remain separate.')


def run(bpy,out,e):
    validate(e)
    from mathutils import Matrix,Vector
    fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__)
    scene=load('nihang_support').select_production_scene(bpy)
    rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner']
    ok=rig.get('rein467_start')=='follow-d' and rig.get('arms463_phase')=='transfer'
    ok=ok and (ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect' else rig.get('spear469_origin')==SOURCE_SHA and not rig.get('spear469_carry'))
    fail.write_guard(out,ctx,SOURCE_GUARD,'before_authoring',dict(source_valid=dict(value=int(not ok),threshold=0,frame=289,
                     entity='Exact409source/inspection lineage',expected=SOURCE_SHA,actual=ctx['source']['sha256'],space='source lineage')))
    if not ok:raise ValueError('SPEAR469_SOURCE')
    names=list(rig.data.bones.keys());changed=[n for n in names if n.endswith('.L') and n.startswith(('upperarm','lowerarm','wrist','finger','metacarpal'))]
    reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')]
    if len(reins)!=2:raise ValueError('SPEAR469_REINS')
    def sig():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    saved={}
    for f in FRAMES:
        scene.frame_set(f);bpy.context.view_layer.update()
        saved[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},pole=pole.matrix_world.copy(),world=rig.matrix_world.copy(),horse=sig(),
                      reins={o.name:np.asarray([list(o.matrix_world@Vector(p.co[:3])) for p in o.data.splines[0].points]) for o in reins})
    if e['phase']=='inspect':
        rig['spear469_origin']=SOURCE_SHA
        scene.frame_set(289);bpy.context.view_layer.update()
        measured=max(fail.matrix_error(rig.pose.bones[n].matrix,saved[289]['bones'][n],289,n)['value'] for n in names)
        values={k:dict(value=measured if k in {'pose','frozen','outside'} else 0,threshold=v,frame=289,
                       entity='No-edit source inspection; no cloth rebuild requested',expected=0,actual=measured if k in {'pose','frozen','outside'} else 0,
                       space='actual saved/evaluated pose comparison; other authoring metrics not applicable') for k,v in DEFINITION.items()}
        fail.write_guard(out,ctx,GUARD,'inspection_preservation',values)
        fail.atomic_json(out/'spear469.json',dict(context=ctx,phase='inspect',samples=[dict(frame=f,
            shoulder=list(saved[f]['bones']['upperarm01.L'].translation),elbow=list(saved[f]['bones']['lowerarm01.L'].translation),
            wrist=list(saved[f]['bones']['wrist.L'].translation),pole=[list(r) for r in saved[f]['pole']]) for f in [252,276,289,294,296,300,303,310]],guard=values,scope='Read-only source landmarks; no artistic approval.'))
        scene.frame_set(289);bpy.context.view_layer.update();return dict(report='spear469.json')
    carry=Vector(compact_vector(saved[289]['bones']['wrist.L'].translation-saved[289]['bones']['upperarm01.L'].translation))
    desired={};poles={};records=[]
    for f in FRAMES:
        old=saved[f];target={n:m.copy() for n,m in old['bones'].items()};P=old['pole'].copy();M=old['world'];w=weight(f)
        if w:
            sh,el,wr=[target[n].translation.copy() for n in ['upperarm01.L','lowerarm01.L','wrist.L']]
            H=P.inverted()@M@target['wrist.L'];nw=Vector(carry_point(sh,wr,carry,f))
            loc,q,scale=P.decompose();upright=q@Vector((0,0,1));vertical=upright.rotation_difference(Vector((0,0,1)))@q
            NP=Matrix.LocRotScale(loc,q.slerp(vertical,w),scale);NP.translation+=M@nw-(NP@H).translation
            hand=M.inverted()@NP@H;delta=hand@target['wrist.L'].inverted()
            palm=sum((target[f'finger{k}-1.L'].translation for k in range(2,6)),Vector())/4-wr
            ne=Vector(load('nihang_arms463').elbow(sh,el,wr,nw,delta.to_3x3()@palm))
            for stems,a,z,aa,zz in [(('upperarm01','upperarm02'),sh,el,sh,ne),(('lowerarm01','lowerarm02'),el,wr,ne,nw)]:
                tr=Matrix.Translation(aa)@(z-a).normalized().rotation_difference((zz-aa).normalized()).to_matrix().to_4x4()@Matrix.Translation(-a)
                for stem in stems:target[stem+'.L']=tr@old['bones'][stem+'.L']
            for n in changed:
                if n.startswith(('wrist','finger','metacarpal')):target[n]=delta@old['bones'][n]
            P=NP
        desired[f]=target;poles[f]=P
        records.append(dict(frame=f,weight=w,shoulder=list(target['upperarm01.L'].translation),wrist=list(target['wrist.L'].translation),
                            elbow=load('nihang_spear455').angle_degrees(*[target[n].translation for n in ['upperarm01.L','lowerarm01.L','wrist.L']])))
    bake=load('nihang_spear436').bake_channels;replace=load('nihang_plant431').replace_curves
    rows,prediction=bake(rig.data.bones,desired,list(FRAMES),changed,Matrix.LocRotScale)
    for n in changed:
        rig.pose.bones[n].rotation_mode='QUATERNION'
        for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,rig.pose.bones[n].path_from_id()+'.'+prop,[a[j] for a in rows[n]],list(FRAMES),bpy)
    # Pole has no parent/constraints in the admitted source. World matrices own it.
    if pole.parent or len(pole.constraints):raise ValueError('SPEAR469_POLE_OWNER')
    previous=None;pr=[]
    for f in FRAMES:
        l,q,sc=poles[f].decompose();q.normalize()
        if previous is not None and q.dot(previous)<0:q.negate()
        previous=q.copy();pr.append((l,q,sc))
    pole.rotation_mode='QUATERNION'
    for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(pole,prop,[a[j] for a in pr],list(FRAMES),bpy)
    worst={k:None for k in DEFINITION if not k.startswith('flag_') and k not in {'new_cache','pins','stretch'}}
    def track(k,v):worst[k]=fail.maximum(worst[k],v)
    for f in FRAMES:
        scene.frame_set(f);bpy.context.view_layer.update();old=saved[f];now={n:rig.pose.bones[n].matrix for n in names}
        for n in names:
            track('pose' if n in changed else 'frozen',fail.matrix_error(now[n],desired[f][n],f,n))
            if weight(f)==0:track('outside',fail.matrix_error(now[n],old['bones'][n],f,n))
        inv=now['wrist.L'].inverted();oi=old['bones']['wrist.L'].inverted()
        for n in changed:
            if n.startswith(('wrist','finger','metacarpal')):track('local_hand',fail.matrix_error(inv@now[n],oi@old['bones'][n],f,n))
        for a,z in [('upperarm01.L','lowerarm01.L'),('lowerarm01.L','wrist.L')]:
            before=(old['bones'][z].translation-old['bones'][a].translation).length;after=(now[z].translation-now[a].translation).length
            track('segments',dict(value=abs(after-before),frame=f,entity=a,expected=before,actual=after))
        track('horse',dict(value=int(sig()!=old['horse']),frame=f,entity='horse',expected=0,actual=0))
        track('grasp',fail.matrix_error(pole.matrix_world.inverted()@rig.matrix_world@now['wrist.L'],old['pole'].inverted()@old['world']@old['bones']['wrist.L'],f,'pole-relative grasp'))
        if not weight(f):track('outside',fail.matrix_error(pole.matrix_world,old['pole'],f,pole.name))
        for ob in reins:
            pts=np.asarray([list(ob.matrix_world@Vector(p.co[:3])) for p in ob.data.splines[0].points]);v=float(np.max(np.abs(pts-old['reins'][ob.name])))
            track('reins',dict(value=v,frame=f,entity=ob.name,expected=0,actual=v))
    cloth,provenance=refresh_flag(bpy,scene,rig,horse,pole,out)
    vals={k:dict(v or dict(value=0,frame=289,entity='unchanged',expected=0,actual=0),threshold=DEFINITION[k],space='rig/world matrices and metres') for k,v in worst.items()}
    vals.update({k:dict(value=v,threshold=DEFINITION[k],frame=289,entity='current-input flag',expected=DEFINITION[k],actual=v,space='exact signatures; metres; edge ratio') for k,v in cloth.items()})
    fail.write_guard(out,ctx,GUARD,'after_authoring',vals)
    fail.atomic_json(out/'spear469.json',dict(context=ctx,phase='carry',guard=vals,records=records,prediction=prediction,cloth=provenance,scope='Opening carry only;303+source preserved, rein/horse unchanged. No AV or whole-spear approval.'))
    if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('SPEAR469_PRESERVATION')
    rig['spear469_carry']=1;scene.frame_set(296);bpy.context.view_layer.update();return dict(report='spear469.json')
