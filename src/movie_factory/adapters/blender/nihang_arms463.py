"""Closed reference-pose reconstruction. Numerical validity is not art approval."""
import hashlib, importlib.util, json, math
from pathlib import Path
import numpy as np

KIND='mounted_arms463'
SOURCE_SHA='dbdddb7ffb55119b122c5b7531be65dcb2407a0b292ab8e5862469e8aca3c8d3'
FRAMES=tuple(range(252,392))
TARGETS={'plant':(301,303,305), 'rein':(276,303,324,333,343,367),
         'hoist':(276,294,310,314,324,333,343,350,367), 'transfer':FRAMES}
SOURCE_GUARD='ARMS463_SOURCE';SOURCE_DEFINITION={'source_valid':0}
GUARD='ARMS463_PRESERVATION'
DEFINITION=dict(pose=1e-5,frozen=1e-5,horse=0,local_hand=1e-5,
                segments=1e-5,pole=1e-5,static_form=1e-5,plant_tip=1e-5,rein_prefix=1e-5)


def validate(e):
    if set(e)!={'kind','target','phase','variant'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in TARGETS or e['variant'] not in {'reference-a','reference-b'}:
        raise ValueError('ARMS463_SCOPE')
    return e


def interpolate(f, keys):
    if f<=keys[0][0]:return np.array(keys[0][1:],float)
    if f>=keys[-1][0]:return np.array(keys[-1][1:],float)
    # Monotone C1 channels; a phase boundary is not an easing stop.
    xs=np.array([k[0] for k in keys],float);ys=np.array([k[1:] for k in keys],float)
    h=np.diff(xs);d=np.diff(ys,axis=0)/h[:,None];m=np.zeros_like(ys)
    for i in range(1,len(xs)-1):
        for c in range(ys.shape[1]):
            if d[i-1,c]*d[i,c]>0:
                a=2*h[i]+h[i-1];b=h[i]+2*h[i-1];m[i,c]=(a+b)/(a/d[i-1,c]+b/d[i,c])
    i=int(np.searchsorted(xs,f)-1);t=(f-xs[i])/h[i]
    return (2*t**3-3*t*t+1)*ys[i]+(t**3-2*t*t+t)*h[i]*m[i]+(-2*t**3+3*t*t)*ys[i+1]+(t**3-t*t)*h[i]*m[i+1]


def elbow(s,e,w,nw,palm,bias=(0,0,0)):
    s,e,w,nw,palm=[np.array(v,float) for v in (s,e,w,nw,palm)]
    a=np.linalg.norm(e-s);b=np.linalg.norm(w-e);v=nw-s;d=np.linalg.norm(v)
    if not abs(a-b)+1e-6<d<a+b-1e-6:raise ValueError('ARMS463_REACH')
    u=v/d;t=(a*a-b*b+d*d)/(2*d);center=s+t*u;radius=np.sqrt(max(0,a*a-t*t))
    q=nw-palm/np.linalg.norm(palm)*b+np.array(bias)-center;q-=u*(q@u)
    if np.linalg.norm(q)<1e-7:raise ValueError('ARMS463_ELBOW_PLANE')
    return (center+q/np.linalg.norm(q)*radius).tolist()


def command_keys(planted_angle,plantV,tilt):
    """Reference prelude, preserving exact proved plant and later task poses."""
    old=[(276,154.,*list(plantV),tilt),(294,156.,*list(plantV),tilt),(303,planted_angle,*list(plantV),tilt),
          (310,152.,.12,-.44,-.22,23.),(314,142.,.15,-.42,-.08,19.),
          (324,122.,.22,-.34,.22,-24.),(333,116.,.24,-.32,.27,-28.),
          (343,132.,.23,-.36,.13,-20.),(350,128.,.23,-.36,.16,-17.),(367,128.,.23,-.36,.16,-17.)]
    return [(276,112.,.24,-.30,.03,0.),(289,112.,.24,-.30,.03,0.),
            (301,*interpolate(301,old)),*[k for k in old if k[0]>=303]]


def load(name):
    s=importlib.util.spec_from_file_location('arms463_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


def run(bpy,out,e):
    validate(e)
    from mathutils import Matrix,Vector
    fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__)
    scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];bones=rig.data.bones
    phase=e['phase'];variant=e['variant'];prior=rig.get('arms463_phase')
    expected={'plant':None,'rein':'plant','hoist':'rein','transfer':'hoist'}[phase]
    ok=(ctx['source']['sha256']==SOURCE_SHA and not prior) if phase=='plant' else (prior==expected and rig.get('arms463_variant')==variant and rig.get('arms463_source')==SOURCE_SHA)
    fail.write_guard(out,ctx,SOURCE_GUARD,'before_authoring',dict(source_valid=dict(value=int(not ok),threshold=0,frame=303,entity='exact392source or qualified463predecessor',expected=str(expected),actual=str(prior),space='source/phase')))
    if not ok:raise ValueError('ARMS463_SOURCE')
    names=list(bones.keys());arms=[n for n in names if n.startswith(('upperarm','lowerarm','wrist','finger','metacarpal'))]
    sig=lambda:np.array([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    saved={}
    for f in FRAMES:
        scene.frame_set(f);bpy.context.view_layer.update();saved[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},horse=sig(),pole=pole.matrix_world.copy(),world=rig.matrix_world.copy())
    if phase=='plant':
        base={str(f):dict(bones={n:[list(r) for r in saved[f]['bones'][n]] for n in arms},pole=[list(r) for r in saved[f]['pole']],world=[list(r) for r in saved[f]['world']]) for f in FRAMES}
        rig['arms463_baseline']=json.dumps(base)
    else:base=json.loads(rig['arms463_baseline'])
    base303=base['303'];M303=Matrix(base303['world']);P303=Matrix(base303['pole']);W303=Matrix(base303['bones']['wrist.L']);H=P303.inverted()@M303@W303
    # One fixed grasp station, chosen with the target pose; never closed-fist sliding.
    tilt,bearing,station=(26.,90.,-.06) if variant=='reference-a' else (24.,90.,-.14)
    H.translation.z+=station
    desired_axis=Vector((math.sin(math.radians(tilt))*math.cos(math.radians(bearing)),math.sin(math.radians(tilt))*math.sin(math.radians(bearing)),math.cos(math.radians(tilt))))
    NP303=P303.copy();NP303=Matrix.Translation(P303.translation)@(P303.to_3x3()@Vector((0,0,1))).normalized().rotation_difference(desired_axis).to_matrix().to_4x4()@Matrix.Translation(-P303.translation)@P303
    plant_hand=M303.inverted()@NP303@H;plantS=Matrix(base303['bones']['upperarm01.L']).translation;plantV=plant_hand.translation-plantS
    planted_angle=load('nihang_spear455').angle_degrees(plantS,Vector(elbow(plantS,Matrix(base303['bones']['lowerarm01.L']).translation,W303.translation,plant_hand.translation,plant_hand.to_3x3()@Vector((0,1,0)))),plant_hand.translation)
    # Actual elbow-plane selection below uses the evaluated palm landmarks.
    keys=command_keys(planted_angle,plantV,tilt)
    plan={};allrecords=[]
    for f in FRAMES:
        old={n:Matrix(v) for n,v in base[str(f)]['bones'].items()};M=Matrix(base[str(f)]['world']);P=Matrix(base[str(f)]['pole']);target={n:m.copy() for n,m in old.items()};NP=P.copy()
        if f in FRAMES:
            angle,dx,dy,dz,tip=interpolate(f,keys);axis=Vector((0,math.sin(math.radians(float(tip))),math.cos(math.radians(float(tip)))))
            Q=(P.to_3x3()@Vector((0,0,1))).normalized().rotation_difference(axis);NP=Matrix.Translation(P.translation)@Q.to_matrix().to_4x4()@Matrix.Translation(-P.translation)@P
            S,E,W=[old[n].translation for n in ('upperarm01.L','lowerarm01.L','wrist.L')];a=(E-S).length;b=(W-E).length
            d=math.sqrt(a*a+b*b-2*a*b*math.cos(math.radians(float(angle))));v=Vector((float(dx),float(dy),float(dz))).normalized()*d;NW=S+v
            if f==303:NP=NP303.copy();NW=plant_hand.translation.copy()
            else:NP.translation+=(M@NW-(NP@H).translation)
            hand=M.inverted()@NP@H
            # Maintain native local finger shape and pole-relative grasp.
            delta=hand@old['wrist.L'].inverted();palm=sum((old[f'finger{k}-1.L'].translation for k in range(2,6)),Vector())/4-W;palm=delta.to_3x3()@palm
            bias=Vector((0,0,-.035))*float(np.clip((f-310)/14,0,1))
            NE=Vector(elbow(S,E,W,NW,palm,bias))
            for n in [n for n in arms if n.endswith('.L') and n.startswith(('wrist','finger','metacarpal'))]:target[n]=delta@old[n]
            for stems,a0,z0,aa,zz in [(('upperarm01','upperarm02'),S,E,S,NE),(('lowerarm01','lowerarm02'),E,W,NE,NW)]:
                transform=Matrix.Translation(aa)@(z0-a0).normalized().rotation_difference((zz-aa).normalized()).to_matrix().to_4x4()@Matrix.Translation(-a0)
                for stem in stems:target[stem+'.L']=transform@old[stem+'.L']
            S,E,W=[old[n].translation for n in ('upperarm01.R','lowerarm01.R','wrist.R')];a=(E-S).length;b=(W-E).length;ang=float(interpolate(f,[(276,145.),(303,150.),(314,149.),(324,139.),(333,140.),(343,149.),(367,145.)])[0]);d=math.sqrt(a*a+b*b-2*a*b*math.cos(math.radians(ang)));NW=S+Vector((-.18,-.82,-.54)).normalized()*d
            NE=Vector(elbow(S,E,W,NW,(W-E),(-.12,0,-.02)))
            rot=(W-E).normalized().rotation_difference((NW-NE).normalized()).to_matrix().to_4x4();hand=Matrix.Translation(NW)@rot@Matrix.Translation(-W)@old['wrist.R'];delta=hand@old['wrist.R'].inverted()
            for n in [n for n in arms if n.endswith('.R') and n.startswith(('wrist','finger','metacarpal'))]:target[n]=delta@old[n]
            for stems,a0,z0,aa,zz in [(('upperarm01','upperarm02'),S,E,S,NE),(('lowerarm01','lowerarm02'),E,W,NE,NW)]:
                transform=Matrix.Translation(aa)@(z0-a0).normalized().rotation_difference((zz-aa).normalized()).to_matrix().to_4x4()@Matrix.Translation(-a0)
                for stem in stems:target[stem+'.R']=transform@old[stem+'.R']
        plan[f]=dict(bones=target,pole=NP)
        for side in ('L','R'):
            S,E,W=[target[n+'.'+side].translation for n in ('upperarm01','lowerarm01','wrist')];palm=sum((target[f'finger{k}-1.'+side].translation for k in range(2,6)),Vector())/4-W;v=M.to_3x3()@(W-E)
            allrecords.append(dict(frame=f,side=side,elbow=load('nihang_spear455').angle_degrees(S,E,W),forearm_world_elevation=math.degrees(math.atan2(v.z,math.hypot(v.x,v.y))),palm_forearm_angle=math.degrees((W-E).angle(palm)),wrist=list(W)))
    chosen=set(TARGETS[phase]);sides={'plant':{'L'},'rein':{'R'},'hoist':{'L'},'transfer':{'L','R'}}[phase]
    changed=[n for n in arms if n.rsplit('.',1)[-1] in sides];desired={};poles={};pre=0.
    for f in FRAMES:
        desired[f]={n:m.copy() for n,m in saved[f]['bones'].items()};poles[f]=saved[f]['pole'].copy()
        if f in chosen:
            for n in changed:desired[f][n]=plan[f]['bones'][n]
            if 'L' in sides:poles[f]=plan[f]['pole']
    if phase=='transfer':
        for priorphase in ('plant','rein','hoist'):
            for f in TARGETS[priorphase]:
                for n in arms:
                    if n.endswith('.L') and priorphase=='rein' or n.endswith('.R') and priorphase!='rein':continue
                    pre=max(pre,fail.matrix_error(saved[f]['bones'][n],plan[f]['bones'][n],f,n)['value'])
        if pre>1e-5:raise ValueError('ARMS463_TARGET_DRIFT')
    rows,prediction=load('nihang_spear436').bake_channels(bones,desired,list(FRAMES),changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
    for n in changed:
        pb=rig.pose.bones[n];pb.rotation_mode='QUATERNION'
        for i,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,pb.path_from_id()+'.'+prop,[x[i] for x in rows[n]],list(FRAMES),bpy)
    if 'L' in sides:
        pole.rotation_mode='QUATERNION';replace(pole,'location',[poles[f].translation for f in FRAMES],list(FRAMES),bpy);replace(pole,'rotation_quaternion',[poles[f].to_quaternion() for f in FRAMES],list(FRAMES),bpy)
        for ob in bpy.data.objects:
            if ob.name=='MF363 physically solved tied pennant' or ob.name.startswith('363 pole tie '):ob.hide_render=True
    reins=sorted([o for o in bpy.data.objects if o.name.startswith('leader supported rein292')],key=lambda o:o.name);paths={}
    if 'R' in sides:
        across=(bones['finger2-1.R'].head_local-bones['finger5-1.R'].head_local).normalized();long=(bones['finger3-1.R'].head_local-bones['wrist.R'].head_local);long=(long-across*long.dot(across)).normalized();palm=across.cross(long).normalized()
        for j,ob in enumerate(reins):
            tracks=[];paths[ob.name]=[]
            for f in FRAMES:
                scene.frame_set(f);bpy.context.view_layer.update();path=[ob.matrix_world@Vector(p.co[:3]) for p in ob.data.splines[0].points];paths[ob.name].append(path);new=[p.copy() for p in path]
                if f in chosen:
                    mapping=rig.matrix_world@rig.pose.bones['wrist.R'].matrix@bones['wrist.R'].matrix_local.inverted();ax=(mapping.to_3x3()@across).normalized();pa=(mapping.to_3x3()@palm).normalized();world=lambda n:rig.matrix_world@rig.pose.bones[n+'.R'].head;entry=(world('finger4-2')+world('finger5-2'))*.5+pa*.003;exit=(world('finger2-2')+world('finger1-3'))*.5;start=max(len(path)-6,math.ceil(len(path)*.65));count=len(path)-start
                    for i in range(count):
                        u=(i+1)/count;new[start+i]=path[start-1].lerp(entry+ax*((-1,1)[j]*.002),u/.6) if u<.6 else (entry+ax*((-1,1)[j]*.002)).lerp(exit+ax*((-1,1)[j]*.002),(u-.6)/.4)
                inv=ob.matrix_world.inverted();tracks.append([[*(inv@p),1.] for p in new])
            for i in range(len(ob.data.splines[0].points)):replace(ob.data,f'splines[0].points[{i}].co',[row[i] for row in tracks],list(FRAMES),bpy)
    worst={k:None for k in DEFINITION}
    def track(k,row):worst[k]=fail.maximum(worst[k],row)
    for f in FRAMES:
        scene.frame_set(f);bpy.context.view_layer.update();old=saved[f]['bones']
        for n in names:track('pose' if n in changed else 'frozen',fail.matrix_error(rig.pose.bones[n].matrix,desired[f][n],f,n))
        for side in sides:
            inv=rig.pose.bones['wrist.'+side].matrix.inverted();oi=old['wrist.'+side].inverted()
            for n in arms:
                if n.endswith('.'+side) and n.startswith(('wrist','finger','metacarpal')):track('local_hand',fail.matrix_error(inv@rig.pose.bones[n].matrix,oi@old[n],f,n))
            for a,z in [('upperarm01','lowerarm01'),('lowerarm01','wrist')]:
                before=(old[z+'.'+side].translation-old[a+'.'+side].translation).length;after=(rig.pose.bones[z+'.'+side].head-rig.pose.bones[a+'.'+side].head).length;track('segments',dict(value=abs(after-before),frame=f,entity=a+side,expected=before,actual=after))
        track('horse',dict(value=int(sig()!=saved[f]['horse']),frame=f,entity='horse.rig',expected=0,actual=0));track('pole',fail.matrix_error(pole.matrix_world,poles[f],f,pole.name));track('static_form',dict(value=pre,frame=f,entity='previous target poses',expected=0,actual=pre));track('plant_tip',dict(value=(poles[303].translation-saved[303]['pole'].translation).length if 'L' in sides else 0,frame=303,entity='spear lower-end pivot',expected=list(saved[303]['pole'].translation),actual=list(poles[303].translation)))
        for ob in reins:
            if ob.name not in paths:continue
            oldpath=paths[ob.name][f-FRAMES[0]];start=max(len(oldpath)-6,math.ceil(len(oldpath)*.65))
            for i in range(start):track('rein_prefix',dict(value=(ob.matrix_world@Vector(ob.data.splines[0].points[i].co[:3])-oldpath[i]).length,frame=f,entity=ob.name+str(i),expected=list(oldpath[i]),actual=list(ob.matrix_world@Vector(ob.data.splines[0].points[i].co[:3]))))
    for k in worst:
        if worst[k] is None:worst[k]=dict(value=0,frame=303,entity='not changed in this microtarget',expected=0,actual=0)
    vals={k:dict(v,threshold=DEFINITION[k],space='rig/world matrices, metres; exact horse signatures') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'post_bake',vals)
    if any(v['value']>v['threshold'] for v in vals.values()):raise ValueError('ARMS463_PRESERVATION')
    rig['arms463_phase']=phase;rig['arms463_variant']=variant;rig['arms463_source']=SOURCE_SHA
    scene.frame_set(303);bpy.context.view_layer.update();clearance=load('nihang_hand433').horse_clearance454(bpy,scene,sorted(chosen)) if 'R' in sides else None;scene.frame_set(303);bpy.context.view_layer.update();fail.atomic_json(out/'arms463.json',dict(context=ctx,recipe=e,guard=vals,records=allrecords,targets=sorted(chosen),prediction=prediction,clearance=clearance,scope='Numerical reconstruction only; paired native target/phase/contact review required, flag hidden stale. No art/AVapproval.'))
    return dict(report='arms463.json')
