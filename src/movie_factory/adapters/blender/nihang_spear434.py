"""Closed left elbow-support correction, preserving the entire current grasp.

This deliberately does NOT repair the known thumb/shaft penetration. Such
anatomy is a separate unit, and cannot receive an implicit pass from this solve.
"""
import importlib.util,json,math
from pathlib import Path
import numpy as np
VIEWS={'leader_left_chain434','leader_left_chain434_reverse'}

def validate(e):
    if set(e)!={'kind','target'} or e['kind']!='mounted_spear434_alignment' or e['target']!='mounted leader':raise ValueError('SPEAR434_FIELDS')
    return e

def elbow_point(shoulder,elbow,wrist,hand_direction):
    s,e,w,h=[np.asarray(x,dtype=float) for x in (shoulder,elbow,wrist,hand_direction)]
    if not all(v.shape==(3,) and np.isfinite(v).all() for v in [s,e,w,h]):raise ValueError('SPEAR434_POINT')
    l1=np.linalg.norm(e-s);l2=np.linalg.norm(w-e);d=np.linalg.norm(w-s);hl=np.linalg.norm(h)
    if min(l1,l2,d,hl)<1e-5 or d>l1+l2+1e-5 or d<abs(l1-l2)-1e-5:raise ValueError('SPEAR434_REACH')
    u=(w-s)/d;a=(l1*l1-l2*l2+d*d)/(2*d);center=s+a*u;radius=math.sqrt(max(0.,l1*l1-a*a));q=w-h/hl*l2-center;q-=np.dot(q,u)*u
    if np.linalg.norm(q)<1e-7:q=e-center
    if np.linalg.norm(q)<1e-7:return e.tolist()
    result=center+q/np.linalg.norm(q)*radius
    if np.linalg.norm(result-e)>.35:raise ValueError('SPEAR434_ELBOW_EXCURSION')
    return result.tolist()

def load(name):
    spec=importlib.util.spec_from_file_location('spear434_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def run(bpy,out,edit):
    validate(edit)
    from mathutils import Vector,Matrix
    scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];bones=rig.data.bones;names=list(bones.keys());frames=list(range(252,392));captured={};desired={};report=[]
    if rig.get('spear434_alignment'):raise ValueError('SPEAR434_REAPPLY')
    def sig():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    def angle(a,b):return math.degrees(a.normalized().angle(b.normalized()))
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();old={n:rig.pose.bones[n].matrix.copy() for n in names};s=old['upperarm01.L'].translation;e=old['lowerarm01.L'].translation;w=old['wrist.L'].translation;h=old['finger3-1.L'].translation-w;new_e=Vector(elbow_point(s,e,w,h));mats={n:m.copy() for n,m in old.items()}
        for stems,aa,zz,na,nz in [(('upperarm01','upperarm02'),s,e,s,new_e),(('lowerarm01','lowerarm02'),e,w,new_e,w)]:
            rot=(zz-aa).normalized().rotation_difference((nz-na).normalized()).to_matrix().to_4x4();delta=Matrix.Translation(na)@rot@Matrix.Translation(-aa)
            for stem in stems:mats[stem+'.L']=delta@old[stem+'.L']
        desired[f]=mats;captured[f]=dict(bones=old,horse=sig(),pole=pole.matrix_world.copy())
        report.append(dict(frame=f,old_elbow=list(e),new_elbow=list(new_e),wrist=list(w),old_axis_degrees=angle(w-e,h),new_axis_degrees=angle(w-new_e,h),elbow_displacement=(new_e-e).length))
    changed=['upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L','wrist.L'];replace=load('nihang_plant431').replace_curves
    for n in changed:
        bone=bones[n];parent=bone.parent;values=[];previous=None
        for f in frames:
            m=desired[f];kw=dict(parent_matrix=m[parent.name],parent_matrix_local=parent.matrix_local) if parent else {};basis=bone.convert_local_to_pose(m[n],bone.matrix_local,invert=True,**kw);loc,q,scale=basis.decompose();q.normalize()
            if previous is not None and q.dot(previous)<0:q.negate()
            previous=q.copy();values.append((loc,q,scale))
        rig.pose.bones[n].rotation_mode='QUATERNION';prefix=rig.pose.bones[n].path_from_id()+'.'
        for k,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,prefix+prop,[x[k] for x in values],frames,bpy)
    max_error=0.;max_frozen=0.;max_pole=0.
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update()
        if sig()!=captured[f]['horse']:raise ValueError('SPEAR434_HORSE_CHANGED')
        for n in names:
            error=max(abs(rig.pose.bones[n].matrix[i][j]-desired[f][n][i][j]) for i in range(4) for j in range(4));max_error=max(max_error,error)
            if n not in changed:max_frozen=max(max_frozen,max(abs(rig.pose.bones[n].matrix[i][j]-captured[f]['bones'][n][i][j]) for i in range(4) for j in range(4)))
        max_pole=max(max_pole,max(abs(pole.matrix_world[i][j]-captured[f]['pole'][i][j]) for i in range(4) for j in range(4)))
    if max(max_error,max_frozen,max_pole)>1e-5:raise ValueError('SPEAR434_PRESERVATION')
    rig['spear434_alignment']=1;scene.frame_set(333);bpy.context.view_layer.update();data=dict(scope='HL1elbow/forearm support only. Wrist, every digit, shaft and horse preserved. Known thumb/shaft grip failure is NOT repaired or qualified.',frames=report,changed_bones=changed,max_pose_error=max_error,max_frozen_error=max_frozen,max_pole_error=max_pole,max_axis_degrees=max(x['new_axis_degrees'] for x in report));(out/'spear434.json').write_text(json.dumps(data,indent=2)+'\n');return dict(report='spear434.json',scope=data['scope'])

def camera(bpy,view):
    from mathutils import Vector
    if view not in VIEWS:raise ValueError('SPEAR434_VIEW')
    rig=bpy.data.objects['MF coherent Nihang rig'];root=bpy.data.objects['mounted leader'];s=rig.matrix_world@rig.pose.bones['upperarm01.L'].head;w=rig.matrix_world@rig.pose.bones['wrist.L'].head;target=(s+w)*.5
    data=bpy.data.cameras.new('434 left chain control');data.type='ORTHO';data.ortho_scale=.85;cam=bpy.data.objects.new(data.name,data);bpy.context.scene.collection.objects.link(cam);offset=Vector((.9,-1.4,.15)) if not view.endswith('_reverse') else Vector((1.4,.9,.12));cam.location=target+root.matrix_world.to_quaternion()@offset;cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();return cam
