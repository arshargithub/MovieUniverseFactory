"""Fixed-budget actual-skin hand fitting, not bone-proxy or artistic acceptance."""
import importlib.util,json,math,time
from pathlib import Path
import numpy as np
BOUNDS=[(-.04,.015),(-.035,.015)]+[(.6,1.6),(.25,1.65),(.05,1.)]*4+[(.35,.95)]
GUARD_DEFINITION={'pose':1e-5,'frozen':1e-5,'pole':1e-5,'horse':0}

def failure_tools():
    spec=importlib.util.spec_from_file_location('mf_failure438',Path(__file__).parents[2]/'failure_recovery438.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module

def validate(e):
    if set(e) not in ({'kind','target','seed'},{'kind','target','seed','expected_fit'}) or e['kind']!='mounted_spear436_skinfit' or e['target']!='mounted leader':raise ValueError('SPEAR436_FIELDS')
    if not isinstance(e['seed'],list) or len(e['seed'])!=15 or any(type(x) not in (int,float) or not math.isfinite(x) or not lo<=x<=hi for x,(lo,hi) in zip(e['seed'],BOUNDS)):raise ValueError('SPEAR436_SEED')
    if 'expected_fit' in e and (not isinstance(e['expected_fit'],list) or len(e['expected_fit'])!=15 or
       any(type(x) not in (int,float) or not math.isfinite(x) or not lo<=x<=hi for x,(lo,hi) in zip(e['expected_fit'],BOUNDS))):raise ValueError('SPEAR438_EXPECTED_FIT')
    return e

def bake_channels(bones,desired,frames,changed,make_matrix):
    """Reconstruct each local channel against its achieved, not ideal, parent.

    The desired matrices never change. Actual Blender evaluation remains the veto.
    """
    def depth(name):
        count=0;parent=bones[name].parent
        while parent is not None:count+=1;parent=parent.parent
        return count
    order=sorted(changed,key=depth);rows={n:[] for n in changed};previous={};worst=0.
    for frame in frames:
        target=desired[frame];achieved={n:m.copy() for n,m in target.items()}
        for name in order:
            bone=bones[name];parent=bone.parent
            kwargs=dict(parent_matrix=achieved[parent.name],parent_matrix_local=parent.matrix_local) if parent else {}
            basis=bone.convert_local_to_pose(target[name],bone.matrix_local,invert=True,**kwargs)
            loc,q,scale=basis.decompose();q.normalize()
            if name in previous and q.dot(previous[name])<0:q.negate()
            previous[name]=q.copy();rows[name].append((loc,q,scale))
            achieved[name]=bone.convert_local_to_pose(make_matrix(loc,q,scale),bone.matrix_local,**kwargs)
            worst=max(worst,max(abs(achieved[name][i][j]-target[name][i][j]) for i in range(4) for j in range(4)))
    return rows,dict(predicted_max_pose_error=worst,order=order,scope='Representation prediction only; desired matrices unchanged, actual native evaluation required.')

def parameters(x):return dict(shift=list(x[:2]),angles=[list(x[2+i*3:5+i*3]) for i in range(4)],thumb_ip=float(x[-1]))

def load(name):
    spec=importlib.util.spec_from_file_location('skin436_'+name,Path(__file__).with_name(name+'.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

def run(bpy,out,edit):
    validate(edit)
    failure=failure_tools();context=failure.native_context(out,__file__)
    scene=load('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];body=bpy.data.objects['MF coherent Nihang body'];horse=bpy.data.objects['horse.rig'];pole=bpy.data.objects['LEADER spear world contact owner'];shaft=bpy.data.objects['leader spear shaft'];bones=rig.data.bones;names=list(bones.keys());frames=list(range(252,392));hand_names=[n for n in names if n.endswith('.L') and n.startswith(('wrist','finger','metacarpal'))];changed=['upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L']+hand_names;support=load('nihang_support');align=load('nihang_spear434');fk=load('nihang_spear435');replace=load('nihang_plant431').replace_curves
    if rig.get('spear436_fit'):raise ValueError('SPEAR436_REAPPLY')
    across=(bones['finger2-1.L'].head_local-bones['finger5-1.L'].head_local).normalized();long=(bones['finger3-1.L'].head_local-bones['wrist.L'].head_local).normalized();palm=-across.cross(long).normalized()
    for digit in range(2,6):
        a=bones[f'finger{digit}-1.L'];b=bones[f'finger{digit}-2.L'];curve=(b.tail_local-b.head_local).normalized()-(a.tail_local-a.head_local).normalized()
        if curve.dot(palm)<.05:raise ValueError('SPEAR436_NATIVE_FRAME')
    def sig():return np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f4').tobytes()
    saved={}
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();saved[f]=dict(bones={n:rig.pose.bones[n].matrix.copy() for n in names},horse=sig(),pole=pole.matrix_world.copy())
    scene.frame_set(333);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();ev=shaft.evaluated_get(dg);mesh=ev.to_mesh()
    try:pts=np.asarray([tuple(ev.matrix_world@v.co) for v in mesh.vertices])
    finally:ev.to_mesh_clear()
    center=pts.mean(axis=0);_,_,vt=np.linalg.svd(pts-center,full_matrices=False);axis=vt[0];d=pts-center;radius=float(np.median(np.linalg.norm(d-(d@axis)[:,None]*axis,axis=1)))
    ev=body.evaluated_get(dg);mesh=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg);regions={};count=len(mesh.vertices);matrix=np.asarray(body.matrix_world);groups={g.index:g.name for g in body.vertex_groups}
    try:
        for digit in range(1,6):regions[str(digit)]=np.array([v.index for v in mesh.vertices if sum(g.weight for g in v.groups if groups.get(g.group,'').endswith('.L') and groups[g.group].startswith(f'finger{digit}-'))>.3],dtype=int)
        regions['palm']=np.array([v.index for v in mesh.vertices if sum(g.weight for g in v.groups if groups.get(g.group,'').endswith('.L') and groups[g.group].startswith(('wrist','metacarpal')))>.45],dtype=int)
    finally:ev.to_mesh_clear()
    if any(len(ids)<30 for ids in regions.values()):raise ValueError('SPEAR436_REGION')
    old=saved[333]['bones'];start=time.monotonic();history=[];cache={};coords=np.empty(count*3,dtype=np.float32)
    def apply(mats):
        for n in changed:
            bone=bones[n];parent=bone.parent;basis=bone.convert_local_to_pose(mats[n],bone.matrix_local,invert=True,parent_matrix=mats[parent.name],parent_matrix_local=parent.matrix_local) if parent else mats[n];loc,q,scale=basis.decompose();q.normalize();pb=rig.pose.bones[n];pb.rotation_mode='QUATERNION';pb.location=loc;pb.rotation_quaternion=q;pb.scale=scale
        bpy.context.view_layer.update()
    def evaluate(x):
        key=tuple(round(float(z),9) for z in x)
        if key in cache:return cache[key]
        try:mats,pose=fk.pose_matrices(old,bones,parameters(x),support,align);apply(mats)
        except ValueError:return (1e12,dict(infeasible=True))
        dg=bpy.context.evaluated_depsgraph_get();ev=body.evaluated_get(dg);mesh=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
        try:
            if len(mesh.vertices)!=count:raise ValueError('SPEAR436_TOPOLOGY')
            mesh.vertices.foreach_get('co',coords);world=coords.reshape(-1,3).astype(float)@matrix[:3,:3].T+matrix[:3,3]
        finally:ev.to_mesh_clear()
        stats={};penalties=[];gap=0.
        for label,ids in regions.items():
            delta=world[ids]-center;t=delta@axis;sdf=np.linalg.norm(delta-t[:,None]*axis,axis=1)-radius;pen=np.maximum((-.0005-sdf)*1000,0);penalties.extend(pen);minimum=float(sdf.min());stats[label]=dict(minimum=minimum,deep_vertices=int((sdf<-.003).sum()))
            if label!='palm':gap+=max(0,(minimum-.001)*1000)**2
        penalties=np.asarray(penalties);score=1000*float(penalties.max())**2+100*float(np.mean(penalties**2))+2*gap+.025*np.sum((np.array(x[:2])*1000)**2)+.03*np.sum((np.array(x[2:14])-np.tile([1.2,1.05,.42],4))**2)
        row=dict(evaluation=len(history)+1,score=float(score),parameters=list(map(float,x)),stats=stats,axis_degrees=pose['axis_degrees'],elapsed_seconds=time.monotonic()-start);history.append(row);cache[key]=(float(score),row)
        if len(history)%10==0:(out/'skin436-progress.json').write_text(json.dumps(dict(evaluations=len(history),latest=row,best=min(history,key=lambda z:z['score'])),indent=2))
        return cache[key]
    best=np.asarray(edit['seed'],dtype=float);best_score,best_row=evaluate(best)
    # Fixed numeric search budget: one native candidate, not hidden LLM cycles.
    # Every evaluation/parameter vector is retained. Artist review stays separate.
    for factor in [1.,.5,.25,.125]:
        step=np.array([.004,.004]+[.12,.12,.10]*4+[.10])*factor
        for sweep in range(2):
            for i in range(15):
                for direction in [-1,1]:
                    trial=best.copy();trial[i]=np.clip(trial[i]+direction*step[i],*BOUNDS[i]);score,row=evaluate(trial)
                    if score<best_score:best,best_score,best_row=trial,score,row
    # A rejected bake must not erase the final actual numeric fit or search history.
    checkpoint=out/'skin436-checkpoint.json'
    failure.atomic_json(checkpoint,dict(schema=1,qualified=False,context=context,phase='fit_complete_before_bake',
        parameters=parameters(best),vector=list(map(float,best)),score=float(best_score),history=history))
    if 'expected_fit' in edit and np.max(np.abs(best-np.asarray(edit['expected_fit'])))>1e-12:
        raise ValueError('SPEAR438_FIT_TARGET_CHANGED')
    desired={};pose_records=[]
    for f in frames:
        desired[f],pose=fk.pose_matrices(saved[f]['bones'],bones,parameters(best),support,align);pose_records.append(dict(frame=f,**pose))
    from mathutils import Matrix
    channel_rows,prediction=bake_channels(bones,desired,frames,changed,Matrix.LocRotScale)
    failure.atomic_json(out/'bake436-prediction.json',prediction)
    for n in changed:
        values=channel_rows[n]
        rig.pose.bones[n].rotation_mode='QUATERNION';prefix=rig.pose.bones[n].path_from_id()+'.'
        for i,prop in enumerate(('location','rotation_quaternion','scale')):replace(rig,prefix+prop,[r[i] for r in values],frames,bpy)
    error=0.;frozen=0.;pole_error=0.;worst=dict(pose=None,frozen=None,pole=None)
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update()
        if sig()!=saved[f]['horse']:
            import hashlib
            failure.write_guard(out,context,'SPEAR436_PRESERVATION','post_bake',dict(horse=dict(value=1,threshold=0,
                frame=f,entity='horse.rig',space='exact float32 matrix signature',
                expected=hashlib.sha256(saved[f]['horse']).hexdigest(),actual=hashlib.sha256(sig()).hexdigest())))
            raise ValueError('SPEAR436_HORSE_CHANGED')
        for n in names:
            m=rig.pose.bones[n].matrix;error=max(error,max(abs(m[i][j]-desired[f][n][i][j]) for i in range(4) for j in range(4)))
            worst['pose']=failure.maximum(worst['pose'],failure.matrix_error(m,desired[f][n],f,n))
            if n not in changed:frozen=max(frozen,max(abs(m[i][j]-saved[f]['bones'][n][i][j]) for i in range(4) for j in range(4)))
            if n not in changed:worst['frozen']=failure.maximum(worst['frozen'],failure.matrix_error(m,saved[f]['bones'][n],f,n))
        pole_error=max(pole_error,max(abs(pole.matrix_world[i][j]-saved[f]['pole'][i][j]) for i in range(4) for j in range(4)))
        worst['pole']=failure.maximum(worst['pole'],failure.matrix_error(pole.matrix_world,saved[f]['pole'],f,pole.name))
    metrics={k:dict(v,threshold=GUARD_DEFINITION[k],space='native matrix entries, original maximum-absolute-entry guard') for k,v in worst.items()}
    import hashlib
    metrics['horse']=dict(value=0,threshold=0,frame=frames[-1],entity='horse.rig',space='exact float32 signatures across140frames',
        expected=hashlib.sha256(saved[frames[-1]]['horse']).hexdigest(),actual=hashlib.sha256(sig()).hexdigest())
    failure.write_guard(out,context,'SPEAR436_PRESERVATION','post_bake',metrics,
        checkpoint=dict(path=checkpoint.name,sha256=__import__('hashlib').sha256(checkpoint.read_bytes()).hexdigest()))
    if max(error,frozen,pole_error)>1e-5:raise ValueError('SPEAR436_PRESERVATION')
    rig['spear436_fit']=1;scene.frame_set(333);bpy.context.view_layer.update();load('nihang_hand433').run(bpy,out,dict(kind='mounted_hand433_control',target='mounted leader',state='inspect',side='BOTH'));report=dict(scope='Actual-skin numeric fit candidate. Direction/joint/thumb/reference/context/phase review still required; no artistic or whole-grasp acceptance.',source_spear_radius=radius,search=dict(evaluations=len(history),fixed_sweeps=8,history=history,best=best_row),parameters=parameters(best),frames=pose_records,max_pose_error=error,max_frozen_error=frozen,max_pole_error=pole_error,changed_bones=changed);(out/'skin436.json').write_text(json.dumps(report,indent=2)+'\n');return dict(report='skin436.json',surface_report='hand433.json',scope=report['scope'])
