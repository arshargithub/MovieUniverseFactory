"""A connected gather/raise/settle, preserving local grip and accepted horse."""
import importlib.util,json,math,hashlib
from pathlib import Path
import numpy as np
KIND='mounted_lift457'
FRAMES=tuple(range(252,392))
TARGETS=(310,324,333)
# Frame, towards-body pull, world lift, downward elbow preference (metres).
KEYS=((303,0.,0.,0.),(310,.06,.02,.02),(314,.06,.05,.03),
      (324,.03,.11,.06),(333,0.,.12,.07),(343,0.,.11,.06),
      (350,.02,.09,.05),(367,.02,.06,.03))
SOURCE_GUARD='LIFT457_SOURCE';SOURCE_DEFINITION={'source_valid':0}
GUARD='LIFT457_PRESERVATION'
DEFINITION=dict(pose=1e-5,frozen=1e-5,pole_target=1e-5,horse=0,local_hand=1e-5,
                arm_lengths=1e-5,shaft_contact=1e-5,outside=1e-5,static_form=1e-5)

def validate(e):
    if set(e)!={'kind','target','phase'} or e['kind']!=KIND or e['target']!='mounted leader' or e['phase'] not in {'static','transfer'}:raise ValueError('LIFT457_SCOPE')
    return e

def curve(frame):
    """Monotone C1 interpolation, including at internal keys; no per-key easing stops."""
    xs=np.asarray([k[0] for k in KEYS],float);ys=np.asarray([k[1:] for k in KEYS],float)
    if frame<=xs[0]:return ys[0].tolist()
    if frame>=xs[-1]:return ys[-1].tolist()
    h=np.diff(xs);d=np.diff(ys,axis=0)/h[:,None];m=np.zeros_like(ys)
    for j in range(1,len(xs)-1):
        for c in range(3):
            if d[j-1,c]*d[j,c]>0:
                w1=2*h[j]+h[j-1];w2=h[j]+2*h[j-1];m[j,c]=(w1+w2)/(w1/d[j-1,c]+w2/d[j,c])
    i=int(np.searchsorted(xs,frame)-1);t=(frame-xs[i])/h[i]
    return ((2*t**3-3*t*t+1)*ys[i]+(t**3-2*t*t+t)*h[i]*m[i]+(-2*t**3+3*t*t)*ys[i+1]+(t**3-t*t)*h[i]*m[i+1]).tolist()

def elbow(s,e,w,nw,down):
    s,e,w,nw,down=[np.asarray(x,float) for x in (s,e,w,nw,down)];l1=np.linalg.norm(e-s);l2=np.linalg.norm(w-e);v=nw-s;d=np.linalg.norm(v)
    if not abs(l1-l2)+1e-6<d<l1+l2-1e-6:raise ValueError('LIFT457_REACH')
    u=v/d;a=(l1*l1-l2*l2+d*d)/(2*d);center=s+a*u;radius=math.sqrt(max(0.,l1*l1-a*a));q=nw-(w-e)+down-center;q-=u*np.dot(q,u)
    if np.linalg.norm(q)<1e-7:raise ValueError('LIFT457_PLANE')
    ne=center+q/np.linalg.norm(q)*radius
    if np.linalg.norm(ne-e)>.22:raise ValueError('LIFT457_ELBOW_EXCURSION')
    return ne.tolist()

def load(name):
    s=importlib.util.spec_from_file_location('lift457_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m

def run(bpy,out,e):
    validate(e)
    from mathutils import Matrix,Vector
    fail=load('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__);scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];bones=rig.data.bones;phase=e['phase'];marker=rig.get('lift457_phase')
    ok=rig.get('wrist457_phase')=='transfer' and rig.get('wrist457_source')==load('nihang_wrist457').SOURCE_SHA and (not marker if phase=='static' else marker=='static') and pole.parent is None
    fail.write_guard(out,ctx,SOURCE_GUARD,'before_authoring',dict(source_valid=dict(value=int(not ok),threshold=0,frame=333,entity='qualified wrist457source or qualified lift457static',expected='Current wrist transfer + exact original provenance; parentless pole; Bridge scoped proof',actual=ctx['source']['sha256'],space='source/phase contract')))
    if not ok:raise ValueError('LIFT457_SOURCE')
    names=list(bones.keys());hand=[n for n in names if n.endswith('.L') and n.startswith(('wrist','metacarpal','finger'))];changed=sorted(set(hand)|{'upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L'});frames=list(FRAMES);editframes=set(TARGETS) if phase=='static' else set(frames)-set(TARGETS);saved={};desired={};newpole={};records=[];preform=0.
    incoming=json.loads(rig.get('lift457_static','{}')) if phase=='transfer' else {}
    if phase=='transfer' and set(incoming)!=set(map(str,TARGETS)):raise ValueError('LIFT457_STATIC_COVERAGE')
    sig=lambda:np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();old={n:rig.pose.bones[n].matrix.copy() for n in names};P=pole.matrix_world.copy();saved[f]=dict(bones=old,horse=sig(),pole=P,world=rig.matrix_world.copy());target={n:m.copy() for n,m in old.items()};NP=P.copy()
        if f in TARGETS and phase=='transfer':
            st=incoming[str(f)]
            if set(st['bones'])!=set(changed):raise ValueError('LIFT457_STATIC_BONES')
            preform=max(preform,fail.matrix_error(P,Matrix(st['pole']),f,pole.name)['value'],*(fail.matrix_error(old[n],Matrix(st['bones'][n]),f,n)['value'] for n in changed))
        if f in editframes:
            pull,up,bias=curve(f)
            if pull or up or bias:
                S,E,W=[old[n].translation.copy() for n in ('upperarm01.L','lowerarm01.L','wrist.L')];horizontal=rig.matrix_world.to_3x3()@(W-S);horizontal.z=0
                if horizontal.length<.03:raise ValueError('LIFT457_HORIZONTAL_AXIS')
                world_delta=-horizontal.normalized()*pull+Vector((0,0,up));delta=rig.matrix_world.inverted().to_3x3()@world_delta;NW=W+delta;down=rig.matrix_world.inverted().to_3x3()@Vector((0,0,-bias));NE=Vector(elbow(S,E,W,NW,down));NP.translation+=world_delta
                for n in hand:target[n].translation+=delta
                for stems,a,z,na,nz in [(('upperarm01','upperarm02'),S,E,S,NE),(('lowerarm01','lowerarm02'),E,W,NE,NW)]:
                    transform=Matrix.Translation(na)@(z-a).normalized().rotation_difference((nz-na).normalized()).to_matrix().to_4x4()@Matrix.Translation(-a)
                    for stem in stems:target[stem+'.L']=transform@old[stem+'.L']
        desired[f]=target;newpole[f]=NP
        S,E,W=[target[n].translation for n in ('upperarm01.L','lowerarm01.L','wrist.L')];v=rig.matrix_world.to_3x3()@(W-E);records.append(dict(frame=f,edited=f in editframes,elbow_degrees=load('nihang_spear455').angle_degrees(S,E,W),forearm_world_elevation=math.degrees(math.atan2(v.z,math.hypot(v.x,v.y))),curve=curve(f)))
    if preform>1e-5:
        fail.write_guard(out,ctx,GUARD,'incoming_static',dict(static_form=dict(value=preform,threshold=1e-5,frame=333,entity='qualified target poses',expected=0,actual=preform,space='rig/world matrix entries')));raise ValueError('LIFT457_STATIC_DRIFT')
    rows,prediction=load('nihang_spear436').bake_channels(bones,desired,frames,changed,Matrix.LocRotScale);replace=load('nihang_plant431').replace_curves
    for n in changed:
        pb=rig.pose.bones[n];pb.rotation_mode='QUATERNION'
        for j,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,pb.path_from_id()+'.'+prop,[r[j] for r in rows[n]],frames,bpy)
    replace(pole,'location',[newpole[f].translation for f in frames],frames,bpy)
    worst={k:None for k in DEFINITION}
    def track(k,row):worst[k]=fail.maximum(worst[k],row)
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();old=saved[f]['bones']
        for n in names:
            actual=rig.pose.bones[n].matrix;track('pose' if n in changed else 'frozen',fail.matrix_error(actual,desired[f][n] if n in changed else old[n],f,n))
            if f not in editframes and n in changed:track('outside',fail.matrix_error(actual,old[n],f,n))
        inv=rig.pose.bones['wrist.L'].matrix.inverted();oi=old['wrist.L'].inverted()
        for n in hand:track('local_hand',fail.matrix_error(inv@rig.pose.bones[n].matrix,oi@old[n],f,n))
        for a,z in [('upperarm01.L','lowerarm01.L'),('lowerarm01.L','wrist.L')]:
            before=(old[z].translation-old[a].translation).length;after=(rig.pose.bones[z].matrix.translation-rig.pose.bones[a].matrix.translation).length;track('arm_lengths',dict(value=abs(after-before),frame=f,entity=a+'->'+z,expected=before,actual=after))
        oldcontact=saved[f]['pole'].inverted()@saved[f]['world']@old['wrist.L'];actualcontact=pole.matrix_world.inverted()@rig.matrix_world@rig.pose.bones['wrist.L'].matrix
        track('shaft_contact',fail.matrix_error(actualcontact,oldcontact,f,'shaft-relative wrist.L'));track('pole_target',fail.matrix_error(pole.matrix_world,newpole[f],f,pole.name));track('horse',dict(value=int(sig()!=saved[f]['horse']),frame=f,entity='horse.rig',expected='exact source signatures',actual='compared'));track('static_form',dict(value=preform,frame=333,entity='retained target poses',expected=0,actual=preform))
    values={k:dict(v,threshold=DEFINITION[k],space='rig/world matrix entries, lengths; exact horse signatures') for k,v in worst.items()};fail.write_guard(out,ctx,GUARD,'post_bake',values)
    if any(v['value']>v['threshold'] for v in values.values()):raise ValueError('LIFT457_PRESERVATION')
    # Old cloth is retained but cannot be presented against changed pole inputs.
    flag=bpy.data.objects.get('MF363 physically solved tied pennant')
    if flag:flag.hide_render=True
    for ob in bpy.data.objects:
        if ob.name.startswith('363 pole tie '):ob.hide_render=True
    rig['lift457_phase']=phase
    if phase=='static':
        targets={}
        for f in TARGETS:
            scene.frame_set(f);bpy.context.view_layer.update();targets[str(f)]=dict(pole=[list(r) for r in pole.matrix_world],bones={n:[list(r) for r in rig.pose.bones[n].matrix] for n in changed})
        rig['lift457_static']=json.dumps(targets)
    scene.frame_set(333);bpy.context.view_layer.update();fail.atomic_json(out/'lift457.json',dict(context=ctx,recipe=e,guard=values,records=records,frames=frames,changed=changed,prediction=prediction,flag='Explicitly hidden stale source cache; original native retained. Rebuild after pose proof.',scope='Connected arm/shaft translation with fixed local grip, lengths and accepted horse; phase/skin/contact and DirectorAV still require proof.'))
    return dict(report='lift457.json')
