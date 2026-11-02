"""Closed rein-response phase. Task-space response is a hypothesis, not art proof."""
import importlib.util
import math
from pathlib import Path
import numpy as np

KIND = 'mounted_rein466'
SOURCE_SHA = '9a6527b84d51ca483c9a2dabf2067c6defcfbbf5b5b193a1cfd639ac43bbc382'
START_SOURCE_SHA = '98f9e78f68a5bcabceab0ff32263a3fd9ce7f1e4b67130c409a715f7522dca75'
FRAMES = tuple(range(252, 392))
ACTIVE = (276, 391)
SOURCE_GUARD = 'REIN466_SOURCE'
SOURCE_DEFINITION = {'source_valid': 0}
GUARD = 'REIN466_PRESERVATION'
DEFINITION = dict(pose=1e-5, frozen=1e-5, horse=0, pole=1e-5,
                  local_hand=1e-5, segments=1e-5, outside=1e-5, rein_prefix=1e-5, outside_reins=1e-5)


def validate(e):
    if (set(e) != {'kind', 'target', 'phase', 'variant'} or e['kind'] != KIND
            or e['target'] != 'mounted leader' or e['phase'] not in {'inspect', 'response', 'start_inspect', 'start'}
            or e['variant'] not in {'follow-a', 'follow-b', 'follow-c', 'follow-d'}):
        raise ValueError('REIN466_SCOPE')
    if (e['phase'] in {'start_inspect','start'}) != (e['variant']=='follow-d'):
        raise ValueError('REIN467_PHASE_VARIANT')
    return e


def envelope(f):
    def smooth(t):
        t = float(np.clip(t, 0., 1.))
        return t*t*t*(10.-15.*t+6.*t*t)
    return smooth((f-276)/20.) * (1.-smooth((f-367)/24.))


def response_path(samples, variant):
    """Respond to observed bit relative to shoulder, never prescribe elbow angles.

    A critically damped follower retains lag; endpoint envelope joins the unchanged
    source. Reach projection is reported and does not qualify a pinned response.
    """
    if variant not in {'follow-a', 'follow-b', 'follow-c'}:
        raise ValueError('REIN466_VARIANT')
    base = next(s for s in samples if s['frame'] == 303)
    gain = np.array([.45, .60, .65] if variant == 'follow-a' else [.45, .45, .55])
    b0 = np.array(base['bit']) - np.array(base['shoulder'])
    v0 = np.array(base['wrist']) - np.array(base['shoulder'])
    targets = []
    pos = None
    vel = np.zeros(3)
    omega, dt = 12., 1./24.
    for s in samples:
        sh = np.array(s['shoulder']); w = np.array(s['wrist'])
        motion = np.array(s['bit'])-sh-b0
        if variant == 'follow-a':
            target = v0 + gain*motion
        else:
            # 406disproved absolute head following: the hand rose above the
            # shoulder. A rein is compliant; the rider collects/yields within
            # a small arm-scale workspace instead of tracking the bit itself.
            length = sum(s['lengths'])
            workspace = length*np.array([.05,.08,.16])
            target = v0 + workspace*np.tanh(motion/(.6*length))
            if variant == 'follow-c':
                #407actual Rhand penetrated the rising chest by up to15mm.
                #Keep the response but place its workspace5cm farther out on
                #the rider right (negative rig X), before the contact onset.
                #This is an explicit test, not an artistic/contact pass.
                target[0] -= .05
        if pos is None:
            pos = target.copy()
        # Four stable substeps per picture; no change in scene timing.
        for _ in range(4):
            vel += (omega*omega*(target-pos)-2*omega*vel)*(dt/4.)
            pos += vel*(dt/4.)
        requested = sh+pos
        weight = envelope(s['frame'])
        nw = w*(1-weight)+requested*weight
        ray = nw-sh; distance = float(np.linalg.norm(ray))
        low, high = abs(s['lengths'][0]-s['lengths'][1])+1e-4, .97*sum(s['lengths'])
        limited = float(np.clip(distance, low, high))
        # Outside phase must be exact, including a pre-existing source reach.
        if weight and limited != distance:
            nw = sh+ray*(limited/distance)
        targets.append(dict(frame=s['frame'],wrist=nw.tolist(),weight=weight,
                            requested=requested.tolist(),reach_projection=abs(limited-distance) if weight else 0.))
    return targets


def opening_weight(f):
    def q(t):
        t=float(np.clip(t,0.,1.));return t*t*t*(10.-15.*t+6.*t*t)
    return q((f-276)/20.)*(1-q((f-296)/14.))


def opening_path(samples):
    """Open the existing reach locally; preserve every pose at/after310.

    Elbow angle is an output of reach, not an animated target. No180degree lock.
    """
    result=[]
    for row in samples:
        sh=np.array(row['shoulder']);w=np.array(row['wrist']);weight=opening_weight(row['frame'])
        ray=w-sh;distance=float(np.linalg.norm(ray));requested=w.copy();projection=0.
        if weight:
            wanted=distance+.024*weight
            limit=(.97+.025*weight)*sum(row['lengths'])
            projection=max(0.,wanted-limit)
            requested=sh+ray/distance*min(wanted,limit)
        result.append(dict(frame=row['frame'],wrist=requested.tolist(),requested=requested.tolist(),weight=weight,reach_projection=projection))
    return result


def elbow(s, e, w, nw):
    s,e,w,nw = [np.asarray(v,float) for v in (s,e,w,nw)]
    a,b = np.linalg.norm(e-s),np.linalg.norm(w-e)
    ray = nw-s; distance = np.linalg.norm(ray)
    if not abs(a-b)+1e-6 < distance < a+b-1e-6:
        raise ValueError('REIN466_REACH')
    u=ray/distance; along=(a*a-b*b+distance*distance)/(2*distance)
    center=s+along*u; radial=e-center; radial-=u*np.dot(radial,u)
    if np.linalg.norm(radial)<1e-7:
        raise ValueError('REIN466_BEND_PLANE')
    return center+radial/np.linalg.norm(radial)*math.sqrt(max(0,a*a-along*along))


def load(name):
    spec=importlib.util.spec_from_file_location('rein466_'+name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod


def run(bpy,out,e):
    validate(e)
    from mathutils import Matrix,Vector
    fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__)
    scene=load('nihang_support').select_production_scene(bpy)
    rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig']
    pole=bpy.data.objects['LEADER spear world contact owner']
    opening=e['phase'] in {'start_inspect','start'}
    active=(276,310) if opening else ACTIVE
    if opening:
        source_ok=(ctx['source']['sha256']==START_SOURCE_SHA if e['phase']=='start_inspect'
                   else rig.get('rein467_origin')==START_SOURCE_SHA and not rig.get('rein467_start'))
        source_ok=source_ok and rig.get('rein466_response')=='follow-c'
    else:
        source_ok=(ctx['source']['sha256']==SOURCE_SHA if e['phase']=='inspect'
                   else rig.get('rein466_origin')==SOURCE_SHA and not rig.get('rein466_response'))
    source_ok=source_ok and rig.get('arms463_phase')=='transfer'
    fail.write_guard(out,ctx,SOURCE_GUARD,'before_authoring',dict(source_valid=dict(
        value=int(not source_ok),threshold=0,frame=303,entity='Bound404/408source or admitted inspection derivative',
        expected=START_SOURCE_SHA if opening else SOURCE_SHA,actual=ctx['source']['sha256'],space='source lineage')))
    if not source_ok:raise ValueError('REIN466_SOURCE')
    names=list(rig.data.bones.keys())
    changed=[n for n in names if n.endswith('.R') and n.startswith(('upperarm','lowerarm','wrist','finger','metacarpal'))]
    reins=sorted([o for o in bpy.data.objects if o.name.startswith('leader supported rein292')],key=lambda o:o.name)
    if len(reins)!=2:raise ValueError('REIN466_REIN_OWNERS')
    saved={};samples=[];paths={o.name:[] for o in reins}
    def horse_sig():return np.array([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    for f in FRAMES:
        scene.frame_set(f);bpy.context.view_layer.update()
        mats={n:rig.pose.bones[n].matrix.copy() for n in names};m=rig.matrix_world.copy()
        saved[f]=dict(bones=mats,horse=horse_sig(),pole=pole.matrix_world.copy())
        for ob in reins:paths[ob.name].append([ob.matrix_world@Vector(p.co[:3]) for p in ob.data.splines[0].points])
        bit=m.inverted()@((paths[reins[0].name][-1][0]+paths[reins[1].name][-1][0])*.5)
        sh,el,w=[mats[n].translation for n in ['upperarm01.R','lowerarm01.R','wrist.R']]
        samples.append(dict(frame=f,shoulder=list(sh),elbow=list(el),wrist=list(w),bit=list(bit),
                            lengths=[(el-sh).length,(w-el).length]))
    report=dict(context=ctx,recipe=e,samples=samples,scope='Task-space phase trial only; no artistic or AV verdict.')
    if e['phase'] in {'inspect','start_inspect'}:
        rig['rein467_origin' if opening else 'rein466_origin']=START_SOURCE_SHA if opening else SOURCE_SHA
        scene.frame_set(303);bpy.context.view_layer.update()
        old=saved[303]['bones']
        error=max(fail.matrix_error(rig.pose.bones[n].matrix,old[n],303,n)['value'] for n in names)
        pole_error=fail.matrix_error(pole.matrix_world,saved[303]['pole'],303,pole.name)['value']
        rein_error=max((ob.matrix_world@Vector(p.co[:3])-paths[ob.name][303-FRAMES[0]][i]).length
                       for ob in reins for i,p in enumerate(ob.data.splines[0].points))
        actual=dict(pose=error,frozen=error,horse=int(horse_sig()!=saved[303]['horse']),
                    pole=pole_error,local_hand=error,segments=error,outside=error,rein_prefix=rein_error,outside_reins=rein_error)
        vals={k:dict(value=v,threshold=DEFINITION[k],frame=303,entity='actual no-edit loaded baseline',
                     expected=0,actual=v,space='rig/world matrices and metres') for k,v in actual.items()}
        fail.write_guard(out,ctx,GUARD,'inspection_preservation',vals)
        report['guard']=vals
        fail.atomic_json(out/'rein466.json',report)
        if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('REIN466_INSPECT_DRIFT')
        return dict(report='rein466.json')
    path=opening_path(samples) if opening else response_path(samples,e['variant']);desired={};metrics=[]
    for row,goal in zip(samples,path):
        f=row['frame'];old=saved[f]['bones'];target={n:m.copy() for n,m in old.items()}
        if goal['weight']:
            sh,el,w=[old[n].translation for n in ['upperarm01.R','lowerarm01.R','wrist.R']]
            nw=Vector(goal['wrist']);ne=Vector(elbow(sh,el,w,nw))
            for stems,a,z,aa,zz in [(('upperarm01','upperarm02'),sh,el,sh,ne),
                                     (('lowerarm01','lowerarm02'),el,w,ne,nw)]:
                tr=Matrix.Translation(aa)@(z-a).normalized().rotation_difference((zz-aa).normalized()).to_matrix().to_4x4()@Matrix.Translation(-a)
                for stem in stems:target[stem+'.R']=tr@old[stem+'.R']
            rotation=(w-el).normalized().rotation_difference((nw-ne).normalized()).to_matrix().to_4x4()
            delta=Matrix.Translation(nw)@rotation@Matrix.Translation(-w)
            for n in changed:
                if n.startswith(('wrist','finger','metacarpal')):target[n]=delta@old[n]
        desired[f]=target
        sh,el,w=[target[n].translation for n in ['upperarm01.R','lowerarm01.R','wrist.R']]
        metrics.append(dict(frame=f,elbow=load('nihang_spear455').angle_degrees(sh,el,w),wrist=list(w),**{k:goal[k] for k in ['weight','requested','reach_projection']}))
    rows,prediction=load('nihang_spear436').bake_channels(rig.data.bones,desired,list(FRAMES),changed,Matrix.LocRotScale)
    replace=load('nihang_plant431').replace_curves
    for n in changed:
        pb=rig.pose.bones[n];pb.rotation_mode='QUATERNION'
        for j,prop in enumerate(('location','rotation_quaternion','scale')):
            replace(rig,pb.path_from_id()+'.'+prop,[x[j] for x in rows[n]],list(FRAMES),bpy)
    across=(rig.data.bones['finger2-1.R'].head_local-rig.data.bones['finger5-1.R'].head_local).normalized()
    long=rig.data.bones['finger3-1.R'].head_local-rig.data.bones['wrist.R'].head_local
    long=(long-across*long.dot(across)).normalized();palm=across.cross(long).normalized()
    for j,ob in enumerate(reins):
        tracks=[]
        for i,f in enumerate(FRAMES):
            scene.frame_set(f);bpy.context.view_layer.update();path=paths[ob.name][i];new=[p.copy() for p in path]
            if active[0]<f<active[1]:
                mapping=rig.matrix_world@rig.pose.bones['wrist.R'].matrix@rig.data.bones['wrist.R'].matrix_local.inverted()
                ax=(mapping.to_3x3()@across).normalized();pa=(mapping.to_3x3()@palm).normalized()
                world=lambda n:rig.matrix_world@rig.pose.bones[n+'.R'].head
                entry=(world('finger4-2')+world('finger5-2'))*.5+pa*.003
                exit=(world('finger2-2')+world('finger1-3'))*.5
                start=max(len(path)-6,math.ceil(len(path)*.65));count=len(path)-start
                for k in range(count):
                    u=(k+1)/count
                    new[start+k]=path[start-1].lerp(entry+ax*((-1,1)[j]*.002),u/.6) if u<.6 else (entry+ax*((-1,1)[j]*.002)).lerp(exit+ax*((-1,1)[j]*.002),(u-.6)/.4)
            inv=ob.matrix_world.inverted();tracks.append([[*(inv@p),1.] for p in new])
        for k in range(len(ob.data.splines[0].points)):
            replace(ob.data,f'splines[0].points[{k}].co',[a[k] for a in tracks],list(FRAMES),bpy)
    worst={k:None for k in DEFINITION}
    def track(k,v):worst[k]=fail.maximum(worst[k],v)
    for f in FRAMES:
        scene.frame_set(f);bpy.context.view_layer.update();old=saved[f]['bones']
        for n in names:
            track('pose' if n in changed else 'frozen',fail.matrix_error(rig.pose.bones[n].matrix,desired[f][n],f,n))
            if not active[0]<f<active[1]:track('outside',fail.matrix_error(rig.pose.bones[n].matrix,old[n],f,n))
        inv=rig.pose.bones['wrist.R'].matrix.inverted();oi=old['wrist.R'].inverted()
        for n in changed:
            if n.startswith(('wrist','finger','metacarpal')):track('local_hand',fail.matrix_error(inv@rig.pose.bones[n].matrix,oi@old[n],f,n))
        for a,z in [('upperarm01','lowerarm01'),('lowerarm01','wrist')]:
            before=(old[z+'.R'].translation-old[a+'.R'].translation).length
            after=(rig.pose.bones[z+'.R'].head-rig.pose.bones[a+'.R'].head).length
            track('segments',dict(value=abs(after-before),frame=f,entity=a+'R',expected=before,actual=after))
        track('horse',dict(value=int(horse_sig()!=saved[f]['horse']),frame=f,entity='horse.rig',expected=0,actual=0))
        track('pole',fail.matrix_error(pole.matrix_world,saved[f]['pole'],f,pole.name))
        for ob in reins:
            start=max(len(paths[ob.name][f-FRAMES[0]])-6,math.ceil(len(paths[ob.name][f-FRAMES[0]])*.65))
            for k in range(start):
                val=(ob.matrix_world@Vector(ob.data.splines[0].points[k].co[:3])-paths[ob.name][f-FRAMES[0]][k]).length
                track('rein_prefix',dict(value=val,frame=f,entity=ob.name,expected=0,actual=val))
            if not active[0]<f<active[1]:
                for k,point in enumerate(ob.data.splines[0].points):
                    val=(ob.matrix_world@Vector(point.co[:3])-paths[ob.name][f-FRAMES[0]][k]).length
                    track('outside_reins',dict(value=val,frame=f,entity=ob.name,expected=0,actual=val))
    vals={k:dict(v or dict(value=0,frame=303,entity='unchanged',expected=0,actual=0),threshold=DEFINITION[k],space='rig/world matrices,metres; exact horse signature') for k,v in worst.items()}
    fail.write_guard(out,ctx,GUARD,'post_bake',vals)
    report.update(guard=vals,records=metrics,prediction=prediction,active_window=list(active),preserved_after_frame=310 if opening else None)
    report['clearance']=load('nihang_hand433').horse_clearance454(bpy,scene,list(range(296,338)))
    fail.atomic_json(out/'rein466.json',report)
    if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('REIN466_PRESERVATION')
    rig['rein467_start' if opening else 'rein466_response']=e['variant']
    scene.frame_set(303);bpy.context.view_layer.update()
    return dict(report='rein466.json')
