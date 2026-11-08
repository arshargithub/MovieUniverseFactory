"""Finite source-bound wrist diagnostic; no arbitrary input or authoring."""
import hashlib
import json
import numpy as np

SOURCE600 = '206b3f0aa2cc46d618b36f91c4506b50e834974b9e8c183fed5c0facf4d89c3f'
FRAMES = (276,286,296,301)
SOURCE605 = 'c2fa590eeee1ea96c844c56faede95ad3106e954f7b5f93c912cfb1af118e7a0'
SOURCE611 = '3b2f9ef3ab4df96bcb99c0cf3b426f535da5c7ea885abe27f5143f51e647a317'
QUALITY_SOURCES528={
    '1bab3d4982a909eaae4d88e9c290b133b69d2632c1c82d7d88f40cbbfa2c876c',
    'ab1f4bffc861e45d7b2630196160878d5adf8b1e17108ad23036e491c7a06ccc',
}


def inspect_quality(bpy,out,loader):
    """Actual baseline/current change witnesses, without a pose perturbation."""
    ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
    if ctx['source']['sha256'] not in QUALITY_SOURCES528:raise ValueError('WRIST528_QUALITY_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy);original=scene.frame_current
    try:
        scene.frame_set(276);bpy.context.view_layer.update()
        capture=loader('evidence517').capture(bpy,scene)
        owners={capture[k]['owner']:capture[k] for k in ('body','hand','wrist_bridge','shaft')}
        rig=bpy.data.objects['MF coherent Nihang rig']
        owners['MF coherent Nihang body']['armature_pose']={n:np.asarray(rig.matrix_world@p.matrix).tolist() for n,p in rig.pose.bones.items()}
        owners['MF coherent Nihang body']['dependent_head_artifacts']={o.name:dict(parent=o.parent.name,world=np.asarray(o.matrix_world).tolist()) for o in bpy.data.objects if o.parent==rig and o.name.startswith(('pupil.','iris.','eyeball.','brow.','MF Nihang ','MF347 integrated beard'))}
        for name,row in owners.items():
            ob=bpy.data.objects[name]
            row['materials']=[m.name if m else None for m in ob.data.materials]
            if ob.type=='CURVE':row['curve_points']=[[list(p.co) for p in spline.points] for spline in ob.data.splines]
        horse=bpy.data.objects['horse.rig']
        # Same six-decimal representation as the qualified worker snapshot;
        # full source-time horse identity is independently checked by616.
        def rounded(matrix):
            values=np.round(np.asarray(matrix,float),6)
            values[values==0]=0.  # Canonicalize signed zero, not nonzero motion.
            return values.tolist()
        owners['horse.rig']=dict(type='ARMATURE',world=rounded(horse.matrix_world),bones={p.name:dict(matrix=rounded(p.matrix),basis=rounded(p.matrix_basis)) for p in horse.pose.bones})
        (out/'quality528.json').write_text(json.dumps(dict(source=ctx['source'],frame=276,owners=owners,artistic_acceptance=False,
            scope='Read-only evaluated geometry/pose/ownership at276. No perturbation, raw source edits or artistic qualification; horse uses existing snapshot precision.'),indent=2)+'\n')
    finally:
        scene.frame_set(original);bpy.context.view_layer.update()
    return dict(report='quality528.json',diagnostic_only=True)


def inspect(bpy, out, loader, boundary=False):
    ctx = loader('nihang_spear436').failure_tools().native_context(out, __file__)
    if ctx['source']['sha256'] != (SOURCE611 if boundary else SOURCE600):
        raise ValueError('WRIST528_EXACT_DIAGNOSTIC_SOURCE')
    scene = loader('nihang_support').select_production_scene(bpy)
    original = scene.frame_current
    rig = bpy.data.objects['MF coherent Nihang rig']
    hand = bpy.data.objects['502 UNBOUND static fist target']
    body = bpy.data.objects['MF coherent Nihang body']
    bridge = bpy.data.objects['504 static wrist bridge input']
    vertices = np.asarray([v.co[:] for v in hand.data.vertices], float)
    digest = hashlib.sha256(vertices.tobytes()).hexdigest()
    hand.data.calc_loop_triangles()  # Read-only tessellation; source has mixed n-gons.
    arrays = dict(hand_raw=vertices, hand_triangles=np.asarray([p.vertices[:] for p in hand.data.loop_triangles],int))
    rows = []
    try:
        for f in ([252,264,274,275,276,277,294,300,301,302,303,304,312,324] if boundary else FRAMES):
            scene.frame_set(f); bpy.context.view_layer.update()
            row = dict(frame=f, hand_world=np.asarray(hand.matrix_world).tolist(),
                       bones={n:dict(head=list(rig.matrix_world@rig.pose.bones[n].head),
                                     tail=list(rig.matrix_world@rig.pose.bones[n].tail))
                              for n in ('upperarm01.L','lowerarm01.L','lowerarm02.L','wrist.L')})
            if boundary:
                row['bone_matrices']={n:np.asarray(rig.matrix_world@p.matrix).tolist() for n,p in rig.pose.bones.items()}
                names=['502 UNBOUND static fist target','504 static wrist bridge input','524 coherent spear hand and wrist carrier','LEADER spear world contact owner','leader spear shaft']
                names += [o.name for o in bpy.data.objects if o.parent==rig and o.name.startswith(('pupil.','iris.','eyeball.','brow.','MF Nihang ','MF347 '))]
                row['objects']={n:dict(matrix=np.asarray(bpy.data.objects[n].matrix_world).tolist(),parent=bpy.data.objects[n].parent.name if bpy.data.objects[n].parent else None,hide_render=bpy.data.objects[n].hide_render) for n in names}
            for label, ob in [('bridge',bridge), ('body',body)]:
                ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()); me=ev.to_mesh()
                try:
                    arrays[f'{label}_{f}']=np.asarray([ev.matrix_world@v.co for v in me.vertices],float)
                finally: ev.to_mesh_clear()
            rows.append(row)
    finally:
        scene.frame_set(original); bpy.context.view_layer.update()
    unchanged=np.array_equal(vertices,np.asarray([v.co[:] for v in hand.data.vertices],float))
    if not unchanged: raise ValueError('WRIST528_DIAGNOSTIC_MUTATION')
    np.savez_compressed(out/'wrist528-readback.npz',**arrays)
    report=dict(source=ctx['source'],frames=[r['frame'] for r in rows],rows=rows,hand_hash=digest,
                source_unchanged=unchanged,artistic_acceptance=False,
                hand_properties={k:hand[k] for k in hand.keys() if isinstance(hand[k],(str,int,float))},
                hand_deltas=json.loads(rig['staging527_hand_deltas']),
                scope='Read-only source600 wrist/forearm geometry and actual phase matrices.')
    (out/'wrist528-inspection.json').write_text(json.dumps(report,indent=2)+'\n')
    return dict(report='wrist528-inspection.json',data='wrist528-readback.npz')


def curve(bpy, out, loader):
    """One finite40degree wrist-heel hypothesis on the exact rejected600pose.

    Distal fist coordinates are fixed. This changes heel shape keys and the
    existing bridge, not the accepted source master or finger articulation.
    """
    from mathutils import Vector
    from mathutils.kdtree import KDTree
    ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE600:raise ValueError('WRIST528_EXACT_CURVE_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy);drop=loader('nihang_drop524')
    math=loader('wrist528_math');rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig']
    hand=bpy.data.objects['502 UNBOUND static fist target'];body=bpy.data.objects['MF coherent Nihang body']
    bridge=bpy.data.objects['504 static wrist bridge input'];carrier=bpy.data.objects['524 coherent spear hand and wrist carrier']
    frames=list(range(276,302));V=np.asarray([v.co[:] for v in hand.data.vertices],float)
    if hand.data.shape_keys or len(V)!=62087:raise ValueError('WRIST528_HAND_SOURCE')
    def boundary(ob):
        count=np.zeros(len(ob.data.edges),int);np.add.at(count,np.asarray([l.edge_index for l in ob.data.loops],int),1)
        return np.asarray([e.vertices[:] for e in ob.data.edges],int)[count==1]
    rim=np.unique(boundary(hand));c=V[rim].mean(0);_,_,vh=np.linalg.svd(V[rim]-c,full_matrices=False);n=vh[-1]
    if n@np.array((.89095755,-.21571033,-.39957939))<0:n=-n
    if len(rim)!=501 or np.linalg.norm(c-np.array((7.056540826,-29.026903682,4.977404196)))>1e-6:raise ValueError('WRIST528_RIM_SOURCE')
    parts=drop.boundary_components(boundary(bridge));prox=np.asarray(next(x['indices'] for x in parts if len(x['indices'])==48),int);dist=np.asarray(next(x['indices'] for x in parts if len(x['indices'])==501),int)
    keep=np.asarray([i for i in range(len(bridge.data.vertices)) if i not in set(dist)],int)
    bw=np.asarray([bridge.matrix_world@v.co for v in bridge.data.vertices],float)
    weight=drop.bridge_weights(bw,[e.vertices[:] for e in bridge.data.edges],prox,dist)
    def points(ob):
        ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
        try:return np.asarray([ev.matrix_world@v.co for v in me.vertices],float)
        finally:ev.to_mesh_clear()
    def horse_hash():return hashlib.sha256(np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f8').tobytes()).hexdigest()
    source={}
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update()
        source[f]=dict(body=points(body),horse=horse_hash(),arm=np.asarray([rig.matrix_world@rig.pose.bones[x].matrix for x in loader('nihang_drop524').ARM]))
    hand.shape_key_add(name='Basis');keys=[];rows=[]
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();M=hand.matrix_world.copy();A=np.asarray(M.to_3x3())
        E=np.asarray(rig.matrix_world@rig.pose.bones['lowerarm01.L'].head);W=np.asarray(rig.matrix_world@rig.pose.bones['wrist.L'].head)
        toward=np.linalg.solve(A,E-W);toward/=np.linalg.norm(toward)
        mismatch=float(np.degrees(np.arccos(np.clip(n@toward,-1,1))))
        angle=40*drop.smooth((mismatch-40)/45)
        warped,measurement=math.bend(V,c,n,toward,angle_degrees=angle,length=.055)
        bkey=bridge.data.shape_keys.key_blocks[f'527 connector {f}'];ckey=carrier.data.shape_keys.key_blocks[f'527 coherent connector {f}']
        oldworld=points(bridge);inv=M.inverted();local=np.asarray([inv@Vector(p) for p in oldworld])
        tree=KDTree(len(rim))
        for j,i in enumerate(rim):tree.insert(Vector(V[i]),j)
        tree.balance();nearest=np.asarray([rim[tree.find(Vector(p))[1]] for p in local],int)
        corrected=oldworld+weight[:,None]*((warped-V)[nearest]@A.T)
        bkey.data.foreach_set('co',np.asarray([bridge.matrix_world.inverted()@Vector(p) for p in corrected]).ravel())
        if np.max(abs(np.asarray(carrier.matrix_world)-np.asarray(M)))>1e-6:raise ValueError('WRIST528_CARRIER_FRAME')
        ckey.data.foreach_set('co',np.vstack([warped,np.asarray([inv@Vector(p) for p in corrected[keep]])]).ravel())
        hkey=hand.shape_key_add(name=f'528 heel {f}');hkey.data.foreach_set('co',warped.ravel());keys.append(hkey)
        for frame,value in [(275,0),(f-1,0),(f,1),(f+1,0),(302,0)]:hkey.value=value;hkey.keyframe_insert(data_path='value',frame=frame)
        rows.append(dict(frame=f,initial_cap_forearm_angle_deg=mismatch,heel_bend=measurement))
    for f,row in zip(frames,rows):
        scene.frame_set(f);bpy.context.view_layer.update();after=points(body);before=source[f]['body'];M=hand.matrix_world
        evhand=points(hand);kd=KDTree(len(after))
        for j,p in enumerate(after):kd.insert(Vector(p),j)
        kd.balance();err=max(kd.find(Vector(p))[2] for p in evhand)
        # Donor vertices are baked in world-like local coordinates. The object's
        # translation is not its anatomical centre; measure the actual hand.
        far=np.linalg.norm(before-evhand.mean(0),axis=1)>.20
        other=float(np.max(np.linalg.norm(after[far]-before[far],axis=1))) if len(after)==len(before) else float('inf')
        row.update(fist_surface_error_m=err,outside_wrist_max_error_m=other,horse_unchanged=source[f]['horse']==horse_hash(),
                   arm_matrix_max_error=float(np.max(abs(source[f]['arm']-np.asarray([rig.matrix_world@rig.pose.bones[x].matrix for x in drop.ARM])))))
    report=dict(source=ctx['source'],frames=frames,rows=rows,raw_hand_unchanged=bool(np.array_equal(V,np.asarray([v.co[:] for v in hand.data.vertices],float))),
                protected_region='Exact identity for every accepted raw vertex at least55mm distal to measured source cap; actual digit coverage additionally requires images.',
                artistic_acceptance=False,scope='Unaccepted40degree local wrist-heel articulation and conforming bridge; source motion/digits/horse frozen.')
    (out/'wrist528-curve.json').write_text(json.dumps(report,indent=2)+'\n')
    if not report['raw_hand_unchanged'] or max(r['fist_surface_error_m'] for r in rows)>.00004 or max(r['outside_wrist_max_error_m'] for r in rows)>1e-6 or max(r['arm_matrix_max_error'] for r in rows)>1e-6 or not all(r['horse_unchanged'] for r in rows):raise ValueError('WRIST528_CURVE_PRESERVATION')
    scene.frame_set(296);bpy.context.view_layer.update()
    return dict(report='wrist528-curve.json',diagnostic_only=True)


def axis(bpy,out,loader,capture_failed_guard=False):
    """Decouple skinning wrist orientation from the unchanged rigid clasp."""
    from mathutils import Matrix,Quaternion,Vector
    from mathutils.kdtree import KDTree
    ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE605:raise ValueError('WRIST528_AXIS_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy);drop=loader('nihang_drop524');old=loader('nihang_connection519')
    rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];body=bpy.data.objects['MF coherent Nihang body']
    hand=bpy.data.objects['502 UNBOUND static fist target'];bridge=bpy.data.objects['504 static wrist bridge input'];carrier=bpy.data.objects['524 coherent spear hand and wrist carrier']
    frames=list(range(276,302));source={};wanted={};rows=[];M=rig.matrix_world
    def points(ob):
        ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
        try:return np.asarray([ev.matrix_world@v.co for v in me.vertices],float)
        finally:ev.to_mesh_clear()
    def horse_hash():return hashlib.sha256(np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f8').tobytes()).hexdigest()
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();W=M@rig.pose.bones['wrist.L'].head
        fore=M.to_3x3()@(rig.pose.bones['lowerarm02.L'].tail-rig.pose.bones['lowerarm02.L'].head)
        current=(M@rig.pose.bones['wrist.L'].matrix).to_3x3().col[1]
        angle=float(current.angle(fore));factor=max(0.,(angle-np.radians(25))/angle) if angle>1e-8 else 0.
        rotation=Quaternion((1,0,0,0)).slerp(current.rotation_difference(fore),factor).to_matrix().to_4x4()
        desired={n:p.matrix.copy() for n,p in rig.pose.bones.items()}
        desired['wrist.L']=M.inverted()@Matrix.Translation(W)@rotation@Matrix.Translation(-W)@M@desired['wrist.L']
        wanted[f]=desired
        source[f]=dict(pre=old.prejoin_index521(bpy,body),body=points(body),bridge=points(bridge),hand=points(hand),horse=horse_hash(),all_bones={n:np.asarray(p.matrix) for n,p in rig.pose.bones.items()},
                       arm=np.asarray([M@rig.pose.bones[n].matrix for n in drop.ARM if n!='wrist.L']))
        if f==295:
            states=[(mod,mod.show_viewport) for mod in body.modifiers]
            try:
                for mod,_ in states:mod.show_viewport=mod.type=='ARMATURE'
                bpy.context.view_layer.update();base=points(body)
                if len(base)!=len(body.data.vertices):raise ValueError('WRIST528_WEIGHT_BASE_INDEX')
                target=np.asarray((7.534122944,-28.278398514,4.838206291));ids=np.argsort(np.linalg.norm(base-target,axis=1))[:8]
                groups={g.index:g.name for g in body.vertex_groups}
                weight_witness=[dict(index=int(i),distance_m=float(np.linalg.norm(base[i]-target)),point=base[i].tolist(),
                                    weights={groups[g.group]:float(g.weight) for g in body.data.vertices[int(i)].groups if g.weight>1e-8}) for i in ids]
            finally:
                for mod,value in states:mod.show_viewport=value
                bpy.context.view_layer.update()
        rows.append(dict(frame=f,before_joint_axis_angle_deg=float(np.degrees(angle)),correction_fraction=factor))
    # A measured stray finger3-1.L weight reaches the opposite hand. Preserve
    # descendant world poses with compensating local channels rather than
    # widening the allowed body region or deleting inherited skin weights.
    changed={'wrist.L'} | {p.name for p in rig.pose.bones['wrist.L'].children_recursive}
    channels,_=loader('nihang_spear436').bake_channels(rig.data.bones,wanted,frames,changed,Matrix.LocRotScale)
    counts=np.zeros(len(bridge.data.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in bridge.data.loops],int),1)
    edges=np.asarray([e.vertices[:] for e in bridge.data.edges],int)[counts==1];parts=drop.boundary_components(edges)
    prox=np.asarray(next(x['indices'] for x in parts if len(x['indices'])==48),int);dist=np.asarray(next(x['indices'] for x in parts if len(x['indices'])==501),int)
    keep=np.asarray([i for i in range(len(bridge.data.vertices)) if i not in set(dist)],int);bw=np.asarray([bridge.matrix_world@v.co for v in bridge.data.vertices],float)
    weight=drop.bridge_weights(bw,[e.vertices[:] for e in bridge.data.edges],prox,dist)
    nearest=np.argmin(np.linalg.norm(bw[:,None,:]-bw[prox][None,:,:],axis=2),axis=1)
    for f in frames:
        scene.frame_set(f)
        for name in sorted(changed):
            pb=rig.pose.bones[name];pb.rotation_mode='QUATERNION';pb.location,pb.rotation_quaternion,pb.scale=channels[name][f-frames[0]]
            for prop in ('location','rotation_quaternion','scale'):pb.keyframe_insert(data_path=prop,frame=f,group='528 distal wrist orientation')
        bpy.context.view_layer.update();pre=old.prejoin_index521(bpy,body);before=source[f]['pre']
        if pre['topology']!=before['topology'] or pre['uv']!=before['uv']:raise ValueError('WRIST528_AXIS_PREJOIN_IDENTITY '+str(f))
        tree=KDTree(len(before['points']))
        for j,p in enumerate(before['points']):tree.insert(Vector(p),j)
        tree.balance();mates=np.asarray([tree.find(Vector(p))[1] for p in source[f]['bridge'][prox]],int)
        if max(tree.find(Vector(p))[2] for p in source[f]['bridge'][prox])>3e-5:raise ValueError('WRIST528_AXIS_PROX_SOURCE')
        displacement=pre['points'][mates]-before['points'][mates]
        corrected=source[f]['bridge']+(1-weight[:,None])*displacement[nearest]
        bkey=bridge.data.shape_keys.key_blocks[f'527 connector {f}'];bkey.data.foreach_set('co',np.asarray([bridge.matrix_world.inverted()@Vector(p) for p in corrected]).ravel())
        ckey=carrier.data.shape_keys.key_blocks[f'527 coherent connector {f}'];values=np.asarray([p.co[:] for p in ckey.data],float);values[len(hand.data.vertices):]=np.asarray([hand.matrix_world.inverted()@Vector(p) for p in corrected[keep]]);ckey.data.foreach_set('co',values.ravel())
    for f,row in zip(frames,rows):
        scene.frame_set(f);bpy.context.view_layer.update();after=points(body);h=points(hand);before=source[f]['body']
        if len(after)!=len(before):raise ValueError('WRIST528_AXIS_FINAL_TOPOLOGY')
        far=np.linalg.norm(before-h.mean(0),axis=1)>.20
        elbow=np.asarray(M@rig.pose.bones['lowerarm01.L'].head);wrist=np.asarray(M@rig.pose.bones['wrist.L'].head)
        outside=loader('wrist528_math').outside_interface(before,h.mean(0),elbow,wrist)
        shifts=np.linalg.norm(after-before,axis=1);bad=np.flatnonzero(far)[int(np.argmax(shifts[far]))]
        kd=KDTree(len(after))
        for j,p in enumerate(after):kd.insert(Vector(p),j)
        kd.balance();a=(M@rig.pose.bones['wrist.L'].matrix).to_3x3().col[1];t=M.to_3x3()@(rig.pose.bones['lowerarm02.L'].tail-rig.pose.bones['lowerarm02.L'].head)
        row.update(after_joint_axis_angle_deg=float(np.degrees(a.angle(t))),outside_wrist_max_error_m=float(shifts[far].max()),
                   outside_allowed_interface_max_error_m=float(shifts[outside].max()),
                   outside_roundoff_limit_m=loader('wrist528_math').pose_roundoff_limit(before),
                   original_radius_witness=dict(index=int(bad),before=before[bad].tolist(),after=after[bad].tolist(),
                       lower_forearm_elbow=elbow.tolist(),wrist=wrist.tolist(),outside_anatomical_interface=bool(outside[bad])),
                   hand_world_max_error_m=float(np.max(np.linalg.norm(h-source[f]['hand'],axis=1))),fist_surface_error_m=max(kd.find(Vector(p))[2] for p in h),
                   horse_unchanged=horse_hash()==source[f]['horse'],arm_matrix_max_error=float(np.max(abs(source[f]['arm']-np.asarray([M@rig.pose.bones[n].matrix for n in drop.ARM if n!='wrist.L'])))))
        changes={n:float(np.max(abs(np.asarray(rig.pose.bones[n].matrix)-matrix))) for n,matrix in source[f]['all_bones'].items()}
        row['changed_bones']={n:error for n,error in changes.items() if error>1e-7}
    report=dict(source=ctx['source'],frames=frames,rows=rows,artistic_acceptance=False,
                scope='Distal skinning wrist orientation, lower-forearm skin and bridge support. Source605visible hand, upper/lower bone poses, horse/rearing and masters unchanged.25degrees is a method target, not human acceptance. Original20cmradius measurement retained; anatomical forearm capsule is75mmradius.')
    protected_ok=(max(r['hand_world_max_error_m'] for r in rows)<=1e-6 and max(r['fist_surface_error_m'] for r in rows)<=.00004 and max(r['arm_matrix_max_error'] for r in rows)<=1e-6 and all(r['horse_unchanged'] for r in rows))
    outside=max(r['outside_allowed_interface_max_error_m'] for r in rows)
    outside_ok=all(r['outside_allowed_interface_max_error_m']<=r['outside_roundoff_limit_m'] for r in rows)
    report.update(guard_status='PASS' if protected_ok and outside_ok else 'FAIL',weight_witness=weight_witness,
                  original_one_micrometre_guard_passed=outside<=1e-6,
                  capture_only=bool(capture_failed_guard),known_failures=[] if outside_ok else ['Outside-interface body preservation failed; not qualified.'])
    (out/'wrist528-axis.json').write_text(json.dumps(report,indent=2)+'\n')
    if not protected_ok or (not outside_ok and not (capture_failed_guard and outside<=.001)):raise ValueError('WRIST528_AXIS_PRESERVATION')
    rig['wrist528_guard_status']=report['guard_status']
    scene.frame_set(296);bpy.context.view_layer.update();return dict(report='wrist528-axis.json',diagnostic_only=True)
