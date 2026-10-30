"""Leader-only M1 plant on fixed accepted horse; bounded trusted numeric recipe."""
import importlib.util,json,math
from pathlib import Path
import numpy as np


def validate(edit):
    if set(edit)!={'kind','target','lift','plant_frame','body_pitch'} or edit['kind']!='mounted_leader431_plant' or edit['target']!='mounted leader':raise ValueError('PLANT431_FIELDS')
    for k,lo,hi in [('lift',.12,.38),('body_pitch',.02,.12)]:
        if type(edit[k]) not in (int,float) or not math.isfinite(edit[k]) or not lo<=edit[k]<=hi:raise ValueError('PLANT431_BOUND:'+k)
    if type(edit['plant_frame']) is not int or not 300<=edit['plant_frame']<=306:raise ValueError('PLANT431_FRAME')
    return edit


def smooth(u):u=max(0.,min(1.,u));return u*u*(3-2*u)


def desired_height(f,source_height,ground,lift,plant):
    """Visible lift then accelerating strike; compact planted support then rejoin."""
    if f<=286 or f>=314:return source_height
    if f<294:return source_height+(ground+lift-source_height)*smooth((f-286)/8)
    if f<297:return ground+lift
    if f<=plant:
        u=(f-297)/(plant-297);return ground+lift*(1-u*u)
    if f<=plant+2:return ground
    return ground+(source_height-ground)*smooth((f-plant-2)/(314-plant-2))


def load(name):
    spec=importlib.util.spec_from_file_location('plant431_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def replace_curves(owner,path,values,frames,bpy):
    """Keep exact outside keys/handles; dense integer authored interval only."""
    motion=load('nihang_motion');curves={f.array_index:f for f in motion.curves(owner) if f.data_path==path}
    if len(curves)!=len(values[0]):
        owner.keyframe_insert(path,frame=frames[0]);curves={f.array_index:f for f in motion.curves(owner) if f.data_path==path}
    for i,fc in curves.items():
        outside=[]
        for k in fc.keyframe_points:
            if k.co.x<frames[0] or k.co.x>frames[-1]:outside.append(dict(co=tuple(k.co),left=tuple(k.handle_left),right=tuple(k.handle_right),interpolation=k.interpolation,left_type=k.handle_left_type,right_type=k.handle_right_type))
        rows=sorted([r['co'] for r in outside]+[(f,float(v[i])) for f,v in zip(frames,values)]);old={round(r['co'][0],5):r for r in outside};fc.keyframe_points.clear();fc.keyframe_points.add(len(rows));fc.keyframe_points.foreach_set('co',np.array(rows,dtype=np.float32).ravel())
        for k in fc.keyframe_points:
            r=old.get(round(float(k.co.x),5))
            if r:k.interpolation=r['interpolation'];k.handle_left_type=r['left_type'];k.handle_right_type=r['right_type'];k.handle_left=r['left'];k.handle_right=r['right']
            else:k.interpolation='LINEAR'
        fc.update()


def run(bpy,out,edit):
    validate(edit)
    from mathutils import Vector,Matrix
    scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];shaft=bpy.data.objects['leader spear shaft'];root=bpy.data.objects['mounted leader'];support=load('nihang_support');motion=load('nihang_motion')
    if scene.get('leader431_plant'):raise ValueError('PLANT431_REAPPLY')
    if pole.parent is not None:raise ValueError('PLANT431_EXPECTED_WORLD_POLE_OWNER')
    frames=list(range(276,315));names=list(rig.pose.bones.keys());bones=rig.data.bones
    torso=set(['spine03']+[b.name for b in bones['spine03'].children_recursive]);capture={};head_objects=[]
    for ob in rig.children_recursive:
        if ob.type not in {'MESH','CURVE'} or ob.hide_render or ob.parent_type=='BONE' or any(m.type=='ARMATURE' for m in ob.modifiers):continue
        if any(k in ob.name for k in ('crown','cloth course','beard','eyeball','iris','pupil','brow')):head_objects.append(ob)
    def horse_sig():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    for f in list(range(252,392)):
        scene.frame_set(f);bpy.context.view_layer.update()
        row=dict(horse=horse_sig())
        if f in frames:
            ev=shaft.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
            try:low=min((ev.matrix_world@v.co for v in me.vertices),key=lambda p:p.z).copy()
            finally:ev.to_mesh_clear()
            row.update(world=rig.matrix_world.copy(),old={n:rig.pose.bones[n].matrix.copy() for n in names},pole=pole.matrix_world.copy(),low=low,head_objects={o.name:o.matrix_world.copy() for o in head_objects})
        capture[f]=row
    # Actual supported earth surface at source plant, never an analytic guessed Z.
    ref=capture[294];point=ref['low'];scene.frame_set(294);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();origin=point+Vector((0,0,5));ground=None
    for _ in range(64):
        ok,hit,normal,idx,ob,mx=scene.ray_cast(dg,origin,Vector((0,0,-1)),distance=50)
        if not ok:break
        if ob.type=='MESH' and any(k in ob.name.lower() for k in ('hill','mound','terrain','ground','plateau','packed farm track')) and sorted(ob.dimensions)[1]>2:
            ground=float(hit.z)+.004;break
        origin=hit-Vector((0,0,.001))
    if ground is None:raise ValueError('PLANT431_ACTUAL_GROUND')
    desired={};reports=[]
    for f in frames:
        r=capture[f];old=r['old'];height=desired_height(f,r['low'].z,ground,edit['lift'],edit['plant_frame']);delta_world=Vector((0,0,height-r['low'].z));phase=smooth((f-286)/8)*(1-smooth((f-edit['plant_frame']-2)/(314-edit['plant_frame']-2)))
        effort=edit['body_pitch']*phase*(-.22 if f<297 else min(1.,(f-297)/(edit['plant_frame']-297)))
        pivot=old['spine03'].translation;body_delta=Matrix.Translation(pivot)@Matrix.Rotation(effort,4,'X')@Matrix.Translation(-pivot);mats={n:(body_delta@old[n] if n in torso else old[n].copy()) for n in names}
        for side in ('L','R'):
            sh=old['upperarm01.'+side].translation;el=old['lowerarm01.'+side].translation;wr=old['wrist.'+side].translation;new_sh=mats['upperarm01.'+side].translation;hand=old['wrist.'+side].copy();hand.translation=wr+(r['world'].inverted().to_3x3()@delta_world if side=='L' else Vector((0,0,0)));a=(el-sh).length;bb=(wr-el).length
            target=hand.translation;new_el=Vector(support.bend_joint(list(new_sh),list(target),a,bb,list((body_delta@el)-new_sh)))
            for stems,aa,zz,na,nz in [(('upperarm01','upperarm02'),sh,el,new_sh,new_el),(('lowerarm01','lowerarm02'),el,wr,new_el,target)]:
                rot=(zz-aa).normalized().rotation_difference((nz-na).normalized()).to_matrix().to_4x4();d=Matrix.Translation(na)@rot@Matrix.Translation(-aa)
                for stem in stems:
                    n=stem+'.'+side
                    if n in old:mats[n]=d@old[n]
            d=hand@old['wrist.'+side].inverted()
            for n in names:
                if n.endswith('.'+side) and n.startswith(('wrist','finger','metacarpal')):mats[n]=d@old[n]
        # Explicit preserved endpoint transforms and zero source deformation there.
        if f in (276,314):mats={n:old[n].copy() for n in names};delta_world=Vector((0,0,0))
        newpole=r['pole'].copy();newpole.translation+=delta_world;desired[f]=dict(bones=mats,pole=newpole)
        reports.append(dict(frame=f,ground=ground,source_bottom_z=r['low'].z,bottom_z=r['low'].z+delta_world.z,lift_delta=delta_world.z,body_pitch=effort))
    # Bake local pose from complete desired parent matrices, not sequential partial evaluation.
    def moved(n):return any(max(abs(desired[f]['bones'][n][i][j]-capture[f]['old'][n][i][j]) for i in range(4) for j in range(4))>1e-8 for f in frames)
    changed=[n for n in names if moved(n) or (bones[n].parent is not None and moved(bones[n].parent.name))]
    locals_by={n:[] for n in changed}
    for n in changed:
        bone=bones[n];parent=bone.parent;previous=None
        for f in frames:
            kw=dict(parent_matrix=desired[f]['bones'][parent.name],parent_matrix_local=parent.matrix_local) if parent else {}
            basis=bone.convert_local_to_pose(desired[f]['bones'][n],bone.matrix_local,invert=True,**kw);loc,q,scale=basis.decompose();q.normalize()
            if previous is not None and q.dot(previous)<0:q.negate()
            previous=q.copy();locals_by[n].append((loc,q,scale))
        rig.pose.bones[n].rotation_mode='QUATERNION'
        prefix=rig.pose.bones[n].path_from_id()+'.'
        for k,prop in enumerate(('location','rotation_quaternion','scale')):replace_curves(rig,prefix+prop,[v[k] for v in locals_by[n]],frames,bpy)
    for prop in ('location','rotation_quaternion','scale'):
        values=[];previous=None
        for f in frames:
            mx=desired[f]['pole'];parent=pole.parent;basis=(parent.matrix_world@pole.matrix_parent_inverse).inverted()@mx if parent else mx;loc,q,scale=basis.decompose();q.normalize()
            if previous is not None and q.dot(previous)<0:q.negate()
            previous=q.copy();values.append({'location':loc,'rotation_quaternion':q,'scale':scale}[prop])
        pole.rotation_mode='QUATERNION';replace_curves(pole,prop,values,frames,bpy)
    # Face/crown meshes are rigid object children: carry their actual head delta.
    for ob in head_objects:
        values=[];previous=None
        for f in frames:
            r=capture[f];delta=r['world']@desired[f]['bones']['head']@r['old']['head'].inverted()@r['world'].inverted();world=delta@r['head_objects'][ob.name];parentworld=r['world'] if ob.parent==rig else ob.parent.matrix_world;basis=(parentworld@ob.matrix_parent_inverse).inverted()@world if ob.parent else world;loc,q,scale=basis.decompose();q.normalize()
            if previous is not None and q.dot(previous)<0:q.negate()
            previous=q.copy();values.append((loc,q,scale))
        ob.rotation_mode='QUATERNION'
        for k,prop in enumerate(('location','rotation_quaternion','scale')):replace_curves(ob,prop,[v[k] for v in values],frames,bpy)
    errors=[]
    for f in range(252,392):
        scene.frame_set(f);bpy.context.view_layer.update()
        if horse_sig()!=capture[f]['horse']:raise ValueError('PLANT431_HORSE_DRIFT:'+str(f))
        if f not in frames:continue
        error=max(abs(rig.pose.bones[n].matrix[i][j]-desired[f]['bones'][n][i][j]) for n in names for i in range(4) for j in range(4));errors.append(error)
        if error>3e-4:raise ValueError('PLANT431_EVALUATED_POSE:'+str((f,error)))
    scene['leader431_plant']=True;scene.frame_set(333);bpy.context.view_layer.update()
    report=dict(scope='M1only: leader/pole frames276..314, frozen140horse poses exact. No geometry, camera, tail, look, source clock or audio change.',frames=reports,changed_bones=changed,head_attachments=[o.name for o in head_objects],max_evaluated_pose_error=max(errors),actual_ground=ground,recipe=edit)
    (out/'plant431.json').write_text(json.dumps(report,indent=2)+'\n');return dict(scope=report['scope'],report='plant431.json',max_evaluated_pose_error=max(errors),changed_bones=len(changed))
