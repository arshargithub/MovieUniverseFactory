"""Bounded four-finger shaft fit with supported arm; thumb remains separate."""
import json,math
import numpy as np
from pathlib import Path

def validate(e):
    if set(e)!={'kind','target','shift','angles'} or e['kind']!='mounted_spear435_fingers' or e['target']!='mounted leader':raise ValueError('SPEAR435_FIELDS')
    if not isinstance(e['shift'],list) or len(e['shift'])!=2 or not all(type(x) in (int,float) and math.isfinite(x) for x in e['shift']) or not -.04<=e['shift'][0]<=.015 or not -.02<=e['shift'][1]<=.004:raise ValueError('SPEAR435_SHIFT')
    if not isinstance(e['angles'],list) or len(e['angles'])!=4:raise ValueError('SPEAR435_ANGLES')
    for row in e['angles']:
        if not isinstance(row,list) or len(row)!=3 or not all(type(x) in (int,float) and math.isfinite(x) and lo<=x<=hi for x,(lo,hi) in zip(row,[(.65,1.55),(.55,1.5),(.05,.95)])):raise ValueError('SPEAR435_ANGLE_BOUND')
    return e

def run(bpy,out,edit):
    validate(edit)
    from mathutils import Vector,Quaternion,Matrix
    import importlib.util
    def load(name):
        spec=importlib.util.spec_from_file_location('spear435_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
    support=load('nihang_support');scene=support.select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];bones=rig.data.bones;names=list(bones.keys());frames=list(range(252,392));saved={};desired={};records=[]
    if rig.get('spear435_fingers'):raise ValueError('SPEAR435_REAPPLY')
    across=(bones['finger2-1.L'].head_local-bones['finger5-1.L'].head_local).normalized();long=(bones['finger3-1.L'].head_local-bones['wrist.L'].head_local).normalized();palm=-across.cross(long).normalized()
    for digit in range(2,6):
        a=bones[f'finger{digit}-1.L'];b=bones[f'finger{digit}-2.L'];curve=(b.tail_local-b.head_local).normalized()-(a.tail_local-a.head_local).normalized()
        if curve.dot(palm)<.05:raise ValueError('SPEAR435_NATIVE_PALM_CONTROL')
    hand_names=[n for n in names if n.endswith('.L') and n.startswith(('wrist','finger','metacarpal'))];changed=['upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L']+hand_names;align=load('nihang_spear434');replace=load('nihang_plant431').replace_curves
    def horse_sig():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    for frame in frames:
        scene.frame_set(frame);bpy.context.view_layer.update();old={n:rig.pose.bones[n].matrix.copy() for n in names};wold=old['wrist.L'];hand=wold@bones['wrist.L'].matrix_local.inverted();rot=hand.to_3x3();ax=(rot@across).normalized();lo=rot@long;lo=(lo-ax*lo.dot(ax)).normalized();pa=rot@palm;pa=(pa-ax*pa.dot(ax)-lo*pa.dot(lo)).normalized();shift=lo*edit['shift'][0]+pa*edit['shift'][1];newhand=hand.copy();newhand.translation+=shift;mats={n:m.copy() for n,m in old.items()}
        for n in hand_names:mats[n].translation+=shift
        for digit,angles in zip(range(2,6),edit['angles']):
            first=bones[f'finger{digit}-1.L'];d=(rot@(first.tail_local-first.head_local)).normalized();sign=1 if ax.cross(d).dot(pa)>0 else -1;previous=None;total=0.
            for j,angle in enumerate(angles,1):
                n=f'finger{digit}-{j}.L';bone=bones[n];total+=angle;rotation=Quaternion(ax,sign*total).to_matrix()@rot@bone.matrix_local.to_3x3();m=rotation.to_4x4();m.translation=newhand@bone.head_local if previous is None else previous;mats[n]=m;previous=m.translation+rotation.col[1].normalized()*bone.length
        s=old['upperarm01.L'].translation;e=old['lowerarm01.L'].translation;w=wold.translation;neww=w+shift;l1=(e-s).length;l2=(w-e).length;seed=Vector(support.bend_joint(s,neww,l1,l2,e-s))
        if abs((seed-s).length-l1)>1e-5 or abs((neww-seed).length-l2)>1e-5:raise ValueError('SPEAR435_ARM_REACH')
        newe=Vector(align.elbow_point(s,seed,neww,mats['finger3-1.L'].translation-neww))
        for stems,aa,zz,na,nz in [(('upperarm01','upperarm02'),s,e,s,newe),(('lowerarm01','lowerarm02'),e,w,newe,neww)]:
            delta=Matrix.Translation(na)@(zz-aa).normalized().rotation_difference((nz-na).normalized()).to_matrix().to_4x4()@Matrix.Translation(-aa)
            for stem in stems:mats[stem+'.L']=delta@old[stem+'.L']
        desired[frame]=mats;saved[frame]=dict(bones=old,horse=horse_sig(),pole=pole.matrix_world.copy());records.append(dict(frame=frame,hand_shift=list(shift),elbow=list(newe),axis_degrees=math.degrees((neww-newe).angle(mats['finger3-1.L'].translation-neww))))
    for n in changed:
        bone=bones[n];parent=bone.parent;rows=[];last=None
        for frame in frames:
            m=desired[frame];basis=bone.convert_local_to_pose(m[n],bone.matrix_local,invert=True,parent_matrix=m[parent.name],parent_matrix_local=parent.matrix_local) if parent else bone.convert_local_to_pose(m[n],bone.matrix_local,invert=True);loc,q,scale=basis.decompose();q.normalize()
            if last is not None and q.dot(last)<0:q.negate()
            last=q.copy();rows.append((loc,q,scale))
        rig.pose.bones[n].rotation_mode='QUATERNION';prefix=rig.pose.bones[n].path_from_id()+'.'
        for k,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,prefix+prop,[r[k] for r in rows],frames,bpy)
    error=0.;frozen=0.;pole_error=0.
    for frame in frames:
        scene.frame_set(frame);bpy.context.view_layer.update()
        if horse_sig()!=saved[frame]['horse']:raise ValueError('SPEAR435_HORSE_CHANGED')
        for n in names:
            actual=rig.pose.bones[n].matrix;error=max(error,max(abs(actual[i][j]-desired[frame][n][i][j]) for i in range(4) for j in range(4)))
            if n not in changed:frozen=max(frozen,max(abs(actual[i][j]-saved[frame]['bones'][n][i][j]) for i in range(4) for j in range(4)))
        pole_error=max(pole_error,max(abs(pole.matrix_world[i][j]-saved[frame]['pole'][i][j]) for i in range(4) for j in range(4)))
    if max(error,frozen,pole_error)>1e-5:raise ValueError('SPEAR435_PRESERVATION')
    rig['spear435_fingers']=1;scene.frame_set(333);bpy.context.view_layer.update();load('nihang_hand433').run(bpy,out,dict(kind='mounted_hand433_control',target='mounted leader',state='inspect',side='BOTH'))
    surface=json.loads((out/'hand433.json').read_text());shaft=next(x for x in surface['spear_surface_controls'] if x['frame']==333);axis=np.array(shaft['axis']);center=np.array(shaft['center']);radius=shaft['shaft_radius'];body=bpy.data.objects['MF coherent Nihang body'];groups={g.index for g in body.vertex_groups if g.name.endswith('.L') and g.name.startswith(('wrist','metacarpal'))};dg=bpy.context.evaluated_depsgraph_get();ev=body.evaluated_get(dg);mesh=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
    try:
        points=np.asarray([tuple(ev.matrix_world@v.co) for v in mesh.vertices if sum(g.weight for g in v.groups if g.group in groups)>.45]);delta=points-center;axial=delta@axis;distances=np.linalg.norm(delta-axial[:,None]*axis,axis=1)-radius;palm_control=dict(frame=333,vertices=len(points),minimum_radial_surface_distance=float(distances.min()),vertices_inside_shaft_3mm=int((distances<-.003).sum()),scope='Weighted palm surface radial control, not full closed-volume or thumb/index collision proof.')
    finally:ev.to_mesh_clear()
    data=dict(palm_control=palm_control,scope='HL2a four-finger cylinder candidate with re-solved support only. Thumb retains source articulation and remains failed; no whole grasp/actor acceptance.',recipe=edit,frames=records,max_pose_error=error,max_frozen_error=frozen,max_pole_error=pole_error,changed_bones=changed);(out/'spear435.json').write_text(json.dumps(data,indent=2)+'\n');return dict(report='spear435.json',surface_report='hand433.json',scope=data['scope'])

def pose_matrices(old,bones,params,support,align):
    """Shared FK/support only; caller owns validation and actual skin assessment."""
    from mathutils import Vector,Quaternion,Matrix
    mats={n:m.copy() for n,m in old.items()};across=(bones['finger2-1.L'].head_local-bones['finger5-1.L'].head_local).normalized();long=(bones['finger3-1.L'].head_local-bones['wrist.L'].head_local).normalized();palm=-across.cross(long).normalized();wold=old['wrist.L'];hand=wold@bones['wrist.L'].matrix_local.inverted();rot=hand.to_3x3();ax=(rot@across).normalized();lo=rot@long;lo=(lo-ax*lo.dot(ax)).normalized();pa=rot@palm;pa=(pa-ax*pa.dot(ax)-lo*pa.dot(lo)).normalized();shift=lo*params['shift'][0]+pa*params['shift'][1];newhand=hand.copy();newhand.translation+=shift
    for n in old:
        if n.endswith('.L') and n.startswith(('wrist','finger','metacarpal')):mats[n].translation+=shift
    for digit,angles in zip(range(2,6),params['angles']):
        first=bones[f'finger{digit}-1.L'];direction=(rot@(first.tail_local-first.head_local)).normalized();sign=1 if ax.cross(direction).dot(pa)>0 else -1;previous=None;total=0.
        for j,angle in enumerate(angles,1):
            n=f'finger{digit}-{j}.L';bone=bones[n];total+=angle;rotation=Quaternion(ax,sign*total).to_matrix()@rot@bone.matrix_local.to_3x3();m=rotation.to_4x4();m.translation=newhand@bone.head_local if previous is None else previous;mats[n]=m;previous=m.translation+rotation.col[1].normalized()*bone.length
    if 'thumb_ip' in params:
        a=old['finger1-2.L'].to_3x3().col[1].normalized();d=old['finger1-3.L'].to_3x3().col[1].normalized();axis=a.cross(d)
        if axis.length<1e-6:raise ValueError('SPEAR436_THUMB_PLANE')
        target=Quaternion(axis.normalized(),params['thumb_ip'])@a;rotation=d.rotation_difference(target).to_matrix()@old['finger1-3.L'].to_3x3();m=rotation.to_4x4();m.translation=old['finger1-3.L'].translation+shift;mats['finger1-3.L']=m
    s=old['upperarm01.L'].translation;e=old['lowerarm01.L'].translation;w=wold.translation;neww=w+shift;l1=(e-s).length;l2=(w-e).length;seed=Vector(support.bend_joint(s,neww,l1,l2,e-s));newe=Vector(align.elbow_point(s,seed,neww,mats['finger3-1.L'].translation-neww))
    if abs((newe-s).length-l1)>1e-5 or abs((neww-newe).length-l2)>1e-5:raise ValueError('SPEAR436_ARM_REACH')
    for stems,aa,zz,na,nz in [(('upperarm01','upperarm02'),s,e,s,newe),(('lowerarm01','lowerarm02'),e,w,newe,neww)]:
        delta=Matrix.Translation(na)@(zz-aa).normalized().rotation_difference((nz-na).normalized()).to_matrix().to_4x4()@Matrix.Translation(-aa)
        for stem in stems:mats[stem+'.L']=delta@old[stem+'.L']
    return mats,dict(shift=list(shift),elbow=list(newe),axis_degrees=math.degrees((neww-newe).angle(mats['finger3-1.L'].translation-neww)))
