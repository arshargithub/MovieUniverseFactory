"""Bounded mounted rider response on the fixed accepted horse and hand paths."""
import hashlib,importlib.util,json,math
from pathlib import Path
import numpy as np


def validate(e):
    if set(e)!={'kind','target','gain'} or e['kind']!='mounted_leader432_balance' or e['target']!='mounted leader':raise ValueError('BALANCE432_FIELDS')
    if type(e['gain']) not in (int,float) or not math.isfinite(e['gain']) or not .75<=e['gain']<=3.:raise ValueError('BALANCE432_GAIN')
    return e


def response(values,frequency=15.,damping=.85):
    """Causal root-driven spring lag, four integration steps per source frame."""
    if not values or not all(math.isfinite(x) for x in values):raise ValueError('BALANCE432_SIGNAL')
    pos=values[0];vel=0.;out=[0.];dt=1/96
    for a,b in zip(values,values[1:]):
        for k in range(4):
            target=a+(b-a)*(k+1)/4
            vel+=(frequency*frequency*(target-pos)-2*damping*frequency*vel)*dt;pos+=vel*dt
        out.append(pos-b)
    return out


def smooth(u):u=max(0.,min(1.,u));return u*u*(3-2*u)


def load(name):
    spec=importlib.util.spec_from_file_location('balance432_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def run(bpy,out,edit):
    validate(edit)
    from mathutils import Vector,Matrix
    support=load('nihang_support');base=load('nihang_plant431');scene=support.select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];root=bpy.data.objects['mounted leader'];pole=bpy.data.objects['LEADER spear world contact owner'];bones=rig.data.bones;names=list(rig.pose.bones.keys())
    if scene.get('leader432_balance'):raise ValueError('BALANCE432_REAPPLY')
    span=list(range(252,392));frames=list(range(314,368));capture={};objects=[]
    for ob in rig.children_recursive:
        if ob.type in {'MESH','CURVE'} and not ob.hide_render and ob.parent_type!='BONE' and not any(m.type=='ARMATURE' for m in ob.modifiers) and any(k in ob.name for k in ('crown','cloth course','beard','eyeball','iris','pupil','brow')):objects.append(ob)
    objects+= [ob for ob in root.children_recursive if not ob.hide_render and ob.name.startswith('secondary facial and crown') and ob not in objects]
    def sig():return hashlib.sha256(np.array([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()).hexdigest()
    for f in span:
        scene.frame_set(f);bpy.context.view_layer.update();capture[f]=dict(world=rig.matrix_world.copy(),root=root.matrix_world.copy(),bones={p.name:p.matrix.copy() for p in rig.pose.bones},horse=sig(),pole=pole.matrix_world.copy(),objects={o.name:o.matrix_world.copy() for o in objects},parents={o.name:o.parent.matrix_world.copy() if o.parent else Matrix.Identity(4) for o in objects})
    initial=capture[252]['root'].to_quaternion();pitches=[initial.rotation_difference(capture[f]['root'].to_quaternion()).to_euler('XYZ').x for f in span];pitches=list(np.unwrap(pitches));lag=response(pitches);headlag=response(pitches,frequency=21.)
    if max(pitches)-min(pitches)<.025:raise ValueError('BALANCE432_INSUFFICIENT_ROOT_EXCITATION')
    descendants=lambda n:{n}|{x.name for x in bones[n].children_recursive};lower=descendants('spine03');upper=descendants('spine02');neck=descendants('neck02');head=descendants('head');desired={};reports=[]
    for f in frames:
        old=capture[f]['bones'];m={n:old[n].copy() for n in old};i=f-span[0];weight=smooth((f-314)/5)*(1-smooth((f-355)/12));amount=max(-.1,min(.1,edit['gain']*lag[i]))*weight;neck_amount=(-.65*amount+.3*headlag[i]*edit['gain'])*weight
        def rotate(group,pivot,angle):
            d=Matrix.Translation(pivot)@Matrix.Rotation(angle,4,'X')@Matrix.Translation(-pivot)
            for n in group:m[n]=d@m[n]
        rotate(lower,m['spine03'].translation,amount*.6);rotate(upper,m['spine02'].translation,amount*.4);rotate(neck,m['neck02'].translation,neck_amount*.7);rotate(head,m['head'].translation,neck_amount*.3)
        for side in ('L','R'):
            sh=old['upperarm01.'+side].translation;el=old['lowerarm01.'+side].translation;wr=old['wrist.'+side].translation;new_sh=m['upperarm01.'+side].translation;hint=(m['lowerarm01.'+side].translation-new_sh);new_el=Vector(support.bend_joint(list(new_sh),list(wr),(el-sh).length,(wr-el).length,list(hint)))
            for stems,a,b,na,nb in [(('upperarm01','upperarm02'),sh,el,new_sh,new_el),(('lowerarm01','lowerarm02'),el,wr,new_el,wr)]:
                rot=(b-a).normalized().rotation_difference((nb-na).normalized()).to_matrix().to_4x4();delta=Matrix.Translation(na)@rot@Matrix.Translation(-a)
                for stem in stems:
                    n=stem+'.'+side
                    if n in old:m[n]=delta@old[n]
            for n in old:
                if n.endswith('.'+side) and n.startswith(('wrist','metacarpal','finger')):m[n]=old[n].copy()
        if f in (314,367):m={n:old[n].copy() for n in old}
        desired[f]=m;reports.append(dict(frame=f,source_root_pitch=float(pitches[i]),torso_delta=amount,neck_delta=neck_amount,source_driven_lag=float(lag[i]),weight=weight))
    def moved(n):return any(max(abs(desired[f][n][i][j]-capture[f]['bones'][n][i][j]) for i in range(4) for j in range(4))>1e-8 for f in frames)
    changed=[n for n in names if moved(n) or (bones[n].parent is not None and moved(bones[n].parent.name))]
    if any(rig.pose.bones[n].rotation_mode!='QUATERNION' for n in changed):raise ValueError('BALANCE432_SOURCE_ROTATION_MODE')
    for n in changed:
        bone=bones[n];parent=bone.parent;values=[];previous=None
        for f in frames:
            kw=dict(parent_matrix=desired[f][parent.name],parent_matrix_local=parent.matrix_local) if parent else {};mx=bone.convert_local_to_pose(desired[f][n],bone.matrix_local,invert=True,**kw);loc,q,scale=mx.decompose();q.normalize()
            if previous is not None and q.dot(previous)<0:q.negate()
            previous=q.copy();values.append((loc,q,scale))
        for k,prop in enumerate(('location','rotation_quaternion','scale')):base.replace_curves(rig,rig.pose.bones[n].path_from_id()+'.'+prop,[v[k] for v in values],frames,bpy)
    for ob in objects:
        values=[];previous=None;mode=ob.rotation_mode
        if mode not in {'QUATERNION','XYZ','XZY','YXZ','YZX','ZXY','ZYX'}:raise ValueError('BALANCE432_ATTACHMENT_ROTATION')
        for f in frames:
            r=capture[f];d=r['world']@desired[f]['head']@r['bones']['head'].inverted()@r['world'].inverted();world=d@r['objects'][ob.name];pw=r['parents'][ob.name];mx=(pw@ob.matrix_parent_inverse).inverted()@world if ob.parent else world;loc,q,scale=mx.decompose();q.normalize()
            if mode=='QUATERNION':
                if previous is not None and q.dot(previous)<0:q.negate()
                rotation=q;previous=q.copy()
            else:rotation=q.to_euler(mode,previous) if previous is not None else q.to_euler(mode);previous=rotation.copy()
            values.append((loc,rotation,scale))
        for k,prop in enumerate(('location','rotation_quaternion' if mode=='QUATERNION' else 'rotation_euler','scale')):base.replace_curves(ob,prop,[v[k] for v in values],frames,bpy)
    maximum=outside=wrist=attachments=0.
    for f in span:
        scene.frame_set(f);bpy.context.view_layer.update();r=capture[f]
        if sig()!=r['horse']:raise ValueError('BALANCE432_HORSE_DRIFT:'+str(f))
        if max(abs(pole.matrix_world[i][j]-r['pole'][i][j]) for i in range(4) for j in range(4))>1e-6:raise ValueError('BALANCE432_POLE_DRIFT')
        target=desired[f] if f in frames else r['bones'];err=max(abs(rig.pose.bones[n].matrix[i][j]-target[n][i][j]) for n in names for i in range(4) for j in range(4));maximum=max(maximum,err)
        if f not in frames:outside=max(outside,err)
        if err>3e-4:raise ValueError('BALANCE432_POSE:'+str((f,err)))
        for side in ('L','R'):wrist=max(wrist,(rig.matrix_world@rig.pose.bones['wrist.'+side].matrix.translation-r['world']@r['bones']['wrist.'+side].translation).length)
        for ob in objects:
            expected=r['objects'][ob.name]
            if f in frames:expected=r['world']@desired[f]['head']@r['bones']['head'].inverted()@r['world'].inverted()@expected
            ae=max(abs(ob.matrix_world[i][j]-expected[i][j]) for i in range(4) for j in range(4));attachments=max(attachments,ae)
            if ae>3e-4:raise ValueError('BALANCE432_ATTACHMENT_DRIFT:'+str((f,ob.name,ae)))
    if wrist>2e-5:raise ValueError('BALANCE432_WRIST_DRIFT')
    scene['leader432_balance']=True;scene.frame_set(333);bpy.context.view_layer.update();report=dict(recipe=edit,scope='M3upper-body314..367source-root-driven response only; pelvis/legs/pole/wrist paths and140horse samples preserved. No geometry/appearance/cloth/camera/audio change.',frames=reports,changed_bones=changed,head_attachments=[o.name for o in objects],max_pose_error=maximum,max_outside_error=outside,max_wrist_error=wrist,max_attachment_error=attachments,max_torso_degrees=math.degrees(max(abs(x['torso_delta']) for x in reports)),source_root_excursion_degrees=math.degrees(max(pitches)-min(pitches)))
    (out/'balance432.json').write_text(json.dumps(report,indent=2)+'\n');return dict(report='balance432.json',scope=report['scope'],max_pose_error=maximum,max_wrist_error=wrist,max_attachment_error=attachments,max_torso_degrees=report['max_torso_degrees'])
