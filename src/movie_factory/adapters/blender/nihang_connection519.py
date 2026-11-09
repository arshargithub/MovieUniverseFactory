"""Closed exact-source inspection for the moving accepted grip interface.

Exact-source readbacks and bounded connection derivatives preserve accepted local
hand/bridge geometry. Diagnostic failures never earn a verified-motion marker.
Base correspondence excludes geometry-changing modifiers transiently.
"""
import hashlib,json
import numpy as np
SOURCE='0f3e7357de7681f33d290be69c6b0c53a5a0853874253e712ea2d11338f17924'
FRAMES=tuple(range(264,289))
OWNERS=('MF coherent Nihang body','502 UNBOUND static fist target','504 static wrist bridge input')
BONES=('clavicle.L','shoulder01.L','upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L','wrist.L')

def validate(e):
    if e=={'kind':'mounted_connection519','target':'mounted leader','phase':'inspect_owners530'}:return e
    if e=={'kind':'mounted_connection519','target':'mounted leader','phase':'flag_hoist530'}:return e
    if e=={'kind':'mounted_connection519','target':'mounted leader','phase':'inspect_props530'}:return e
    if set(e)=={'kind','target','phase'} and e['kind']=='mounted_connection519' and e['target']=='mounted leader' and e['phase'] in {'head_align529','head_diagnose529','inspect_hoist530','pose_hoist530','arc_pose_hoist530','corrective_pose_hoist530','motion_hoist530'}:return e
    if set(e)!={'kind','target','phase'} or e['kind']!='mounted_connection519' or e['target']!='mounted leader' or e['phase'] not in {'inspect_quality528','exit_boundary528','entry_boundary528','ownership_boundary528','wrist_axis_audit528','wrist_axis528','wrist_curve528','inspect_boundary528','inspect_wrist528','inspect','inspect_staging527','stage_body527','stage_support527','pose_drop527','contact_drop527','lowplant_drop527','inspect_drop524','drop_trial524','drop_diagnose524','drop_precision524','drop_matched524','drop_trace524','drop_sync524','drop_branch524','drop_complete524','drop_rimonly524','drop_precision_rims524','drop_stitched524','drop_ground524','drop_compact524','carry','carry_valid520','diagnose521','carry_weld521','carry_rim521'}:
        raise ValueError('CONNECTION519_CLOSED_INSPECTION')
    return e

def points(ob):
    return np.asarray([ob.matrix_world@v.co for v in ob.data.vertices],float)

def run(bpy,out,e,loader):
    validate(e)
    if e['phase']=='inspect_owners530':return loader('nihang_owners530').run(bpy,out,loader)
    if e['phase']=='flag_hoist530':return loader('nihang_flag530').run(bpy,out,loader)
    if e['phase']=='inspect_props530':return loader('nihang_props530').inspect(bpy,out,loader)
    if e['phase']=='pose_hoist530':return loader('nihang_hoist530').pose(bpy,out,loader)
    if e['phase']=='arc_pose_hoist530':return loader('nihang_hoist530').pose(bpy,out,loader,arc=True)
    if e['phase']=='corrective_pose_hoist530':return loader('nihang_hoist530').pose(bpy,out,loader,arc=True,corrective=True)
    if e['phase']=='motion_hoist530':return loader('nihang_hoist530').pose(bpy,out,loader,arc=True,corrective=True,continuous=True)
    if e['phase']=='inspect_hoist530':return loader('nihang_hoist530').inspect(bpy,out,loader)
    if e['phase']=='head_align529':return loader('nihang_head529').run(bpy,out,loader)
    if e['phase']=='head_diagnose529':return loader('nihang_head529').run(bpy,out,loader,capture_failed_guard=True)
    if e['phase']=='inspect_wrist528':return loader('nihang_wrist528').inspect(bpy,out,loader)
    if e['phase']=='inspect_quality528':return loader('nihang_wrist528').inspect_quality(bpy,out,loader)
    if e['phase']=='exit_boundary528':return loader('nihang_ownership528').run(bpy,out,loader,entry=True,exit=True)
    if e['phase']=='entry_boundary528':return loader('nihang_ownership528').run(bpy,out,loader,entry=True)
    if e['phase']=='ownership_boundary528':return loader('nihang_ownership528').run(bpy,out,loader)
    if e['phase']=='inspect_boundary528':return loader('nihang_wrist528').inspect(bpy,out,loader,boundary=True)
    if e['phase']=='wrist_curve528':return loader('nihang_wrist528').curve(bpy,out,loader)
    if e['phase']=='wrist_axis528':return loader('nihang_wrist528').axis(bpy,out,loader)
    if e['phase']=='wrist_axis_audit528':return loader('nihang_wrist528').axis(bpy,out,loader,capture_failed_guard=True)
    if e['phase']=='stage_body527':return loader('nihang_staging527').stage_body(bpy,out,loader)
    if e['phase']=='stage_support527':return loader('nihang_staging527').stage_body(bpy,out,loader,right_support=True)
    if e['phase']=='lowplant_drop527':return loader('nihang_pose527').run(bpy,out,loader,contact=True,low_plant=True)
    if e['phase']=='contact_drop527':return loader('nihang_pose527').run(bpy,out,loader,contact=True)
    if e['phase']=='pose_drop527':return loader('nihang_pose527').run(bpy,out,loader)
    if e['phase']=='inspect_staging527':return loader('nihang_staging527').inspect(bpy,out,loader)
    if e['phase']=='inspect_drop524':return inspect_drop524(bpy,out,loader)
    if e['phase']=='drop_trial524':return loader('nihang_drop524').run(bpy,out,loader)
    if e['phase']=='drop_compact524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True,matched=True,complete=True,stitched=True,ground_fit=True,compact=True)
    if e['phase']=='drop_ground524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True,matched=True,complete=True,stitched=True,ground_fit=True)
    if e['phase']=='drop_stitched524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True,matched=True,complete=True,stitched=True)
    if e['phase']=='drop_precision_rims524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True,matched=True,complete=True,distal_only=True,precise_rims=True)
    if e['phase']=='drop_rimonly524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True,matched=True,complete=True,distal_only=True)
    if e['phase']=='drop_complete524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True,matched=True,trace=True,complete=True)
    if e['phase']=='drop_branch524':return loader('nihang_drop524').run(bpy,out,loader,precision=True,matched=True,trace=True,sync=True,branch_trace=True)
    if e['phase']=='drop_sync524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True,matched=True,trace=True,sync=True)
    if e['phase']=='drop_trace524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True,matched=True,trace=True)
    if e['phase']=='drop_matched524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True,matched=True)
    if e['phase']=='drop_precision524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True,precision=True)
    if e['phase']=='drop_diagnose524':return loader('nihang_drop524').run(bpy,out,loader,diagnostic=True)
    if e['phase'] in {'carry','carry_valid520','diagnose521','carry_weld521','carry_rim521'}:return carry(bpy,out,loader,valid_window=e['phase']!='carry',diagnostic=e['phase']=='diagnose521',weld=e['phase'] in {'carry_weld521','carry_rim521'},rim=e['phase']=='carry_rim521')
    fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE:raise ValueError('CONNECTION519_EXACT_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy);original=scene.frame_current
    body,hand,bridge=[bpy.data.objects[n] for n in OWNERS];rig=bpy.data.objects['MF coherent Nihang rig']
    original_data={ob.name:hashlib.sha256(np.asarray([v.co[:] for v in ob.data.vertices],float).tobytes()).hexdigest() for ob in (body,hand,bridge)}
    states=[(m,m.show_viewport) for m in body.modifiers];arrays={};rows=[]
    try:
        # Keep actual armature deformation, exclude pose-dependent geometry joins.
        for m,_ in states:
            if m.type!='ARMATURE':m.show_viewport=False
        for f in FRAMES:
            scene.frame_set(f);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();ev=body.evaluated_get(dg);me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
            try:
                if len(me.vertices)!=len(body.data.vertices):raise ValueError('CONNECTION519_BASE_TOPOLOGY')
                arrays[f'body{f}']=np.asarray([ev.matrix_world@v.co for v in me.vertices],float)
            finally:ev.to_mesh_clear()
            bones={n:np.asarray(rig.matrix_world@rig.pose.bones[n].matrix).tolist() for n in BONES if n in rig.pose.bones}
            arrays[f'hand{f}']=points(hand);arrays[f'bridge{f}']=points(bridge)
            rows.append(dict(frame=f,bones=bones,shaft=np.asarray(bpy.data.objects['leader spear shaft'].matrix_world).tolist(),
                hand=np.asarray(hand.matrix_world).tolist(),bridge=np.asarray(bridge.matrix_world).tolist()))
    finally:
        for m,v in states:m.show_viewport=v
        scene.frame_set(original);bpy.context.view_layer.update()
    groups={g.index:g.name for g in body.vertex_groups};arrays['arm_weights']=np.asarray([sum(g.weight for g in v.groups if groups.get(g.group,'').endswith('.L') and groups.get(g.group,'').startswith(('upperarm','lowerarm','wrist'))) for v in body.data.vertices])
    for ob in (body,hand,bridge):
        if original_data[ob.name]!=hashlib.sha256(np.asarray([v.co[:] for v in ob.data.vertices],float).tobytes()).hexdigest():raise ValueError('CONNECTION519_SOURCE_EDIT')
    report=dict(source=ctx['source'],frames=list(FRAMES),rows=rows,body_base_vertices=len(body.data.vertices),
        hand_vertices=len(hand.data.vertices),bridge_vertices=len(bridge.data.vertices),
        restored_frame=original,source_geometry_unchanged=True,modifiers_restored=all(m.show_viewport==v for m,v in states),
        objects=[dict(name=o.name,parent=o.parent.name if o.parent else None,modifiers=[dict(name=m.name,type=m.type) for m in o.modifiers]) for o in (body,hand,bridge)],
        artistic_acceptance=False,scope='Read-only evaluated base correspondence and arm/hand/shaft ownership264..288; not a moving grip.')
    np.savez_compressed(out/'connection519.npz',**arrays)
    (out/'connection519.json').write_text(json.dumps(report,indent=2)+'\n')
    return dict(report='connection519.json')

DROP_SOURCE524='1bab3d4982a909eaae4d88e9c290b133b69d2632c1c82d7d88f40cbbfa2c876c'

def inspect_drop524(bpy,out,loader):
    """Read the accepted connection, source chain and pole/ground interface.

    No mesh, pose keys, modifier settings or object transforms are authored.
    The prior frame is restored, including on an inspection exception.
    """
    fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__)
    if ctx['source']['sha256']!=DROP_SOURCE524:raise ValueError('DROP524_EXACT_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy);original=scene.frame_current
    rig=bpy.data.objects['MF coherent Nihang rig']
    objects=[bpy.data.objects[n] for n in OWNERS]
    hashes={o.name:hashlib.sha256(np.asarray([v.co[:] for v in o.data.vertices],float).tobytes()).hexdigest() for o in objects}
    rows=[]
    try:
        for frame in (276,281,288,294,300,303,306):
            scene.frame_set(frame);bpy.context.view_layer.update()
            bones={n:dict(matrix=np.asarray(rig.matrix_world@b.matrix).tolist(),head=list(rig.matrix_world@b.head),tail=list(rig.matrix_world@b.tail),parent=b.parent.name if b.parent else None) for n,b in rig.pose.bones.items() if n in BONES or n in ('root','spine01','spine02','neck01','wrist.R')}
            owners=[]
            for o in bpy.data.objects:
                if o.name in OWNERS or any(t in o.name.lower() for t in ('spear','flag','collar','hill','terrain','ground','mound')):
                    owners.append(dict(name=o.name,type=o.type,parent=o.parent.name if o.parent else None,matrix=np.asarray(o.matrix_world).tolist(),bounds=[list(o.matrix_world@__import__('mathutils').Vector(v)) for v in o.bound_box],modifiers=[dict(name=m.name,type=m.type,viewport=m.show_viewport,render=m.show_render) for m in o.modifiers]))
            rows.append(dict(frame=frame,bones=bones,owners=owners))
        group=bpy.data.objects[OWNERS[0]].modifiers['504 static welded wrist'].node_group
        graph=dict(nodes=[dict(name=n.name,type=n.bl_idname) for n in group.nodes],links=[dict(source=l.from_node.name,source_socket=l.from_socket.name,target=l.to_node.name,target_socket=l.to_socket.name) for l in group.links])
    finally:
        scene.frame_set(original);bpy.context.view_layer.update()
    if any(hashes[o.name]!=hashlib.sha256(np.asarray([v.co[:] for v in o.data.vertices],float).tobytes()).hexdigest() for o in objects):raise ValueError('DROP524_SOURCE_CHANGED')
    report=dict(source=ctx['source'],rows=rows,weld_graph=graph,restored_frame=original,source_geometry_unchanged=True,artistic_acceptance=False,scope='Read-only accepted571 chain, spear and terrain bounds; no drop authored or qualified.')
    (out/'drop524-source.json').write_text(json.dumps(report,indent=2)+'\n')
    return dict(report='drop524-source.json')

SOURCE_FRAMES=FRAMES
MOVING_MARKER='connection519-exact509-264:288'
VALID_FRAMES520=tuple(range(276,301))
VALID_MARKER520='connection520-exact509-276:300'
ARM=('upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L','wrist.L')

def rigid_arc(angle,axis,origin):
    axis=np.asarray(axis,float);axis/=np.linalg.norm(axis);x,y,z=axis
    K=np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
    r=np.eye(3)+np.sin(angle)*K+(1-np.cos(angle))*(K@K)
    m=np.eye(4);m[:3,:3]=r;m[:3,3]=np.asarray(origin)-r@origin
    return m

def carry(bpy,out,loader,valid_window=False,diagnostic=False,weld=False,rim=False):
    """A small proof articulation, NOT the reference drop or full rear action.

    The exact accepted static arm at276 is carried by its existing shoulder
    parent. A six-degree elbow arc in each direction exposes moving contact.
    Only the five left support bones and existing visible hand/bridge/shaft
    transforms get proof keys. Original source remains untouched.
    """
    from mathutils import Matrix
    frames=VALID_FRAMES520 if valid_window else FRAMES
    fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE:raise ValueError('CONNECTION519_EXACT_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy);scene.frame_set(276);bpy.context.view_layer.update()
    body,hand,bridge=[bpy.data.objects[n] for n in OWNERS];rig=bpy.data.objects['MF coherent Nihang rig']
    pole=bpy.data.objects['LEADER spear world contact owner'];collar=bpy.data.objects.get('502 static local wood grip collar')
    carried=[hand,bridge,pole]+([collar] if collar and collar.parent!=pole else [])
    base={n:np.asarray(rig.matrix_world@b.matrix,float).copy() for n,b in rig.pose.bones.items()}
    parent=rig.pose.bones['upperarm01.L'].parent.name;P0=base[parent];S=base['upperarm01.L'][:3,3];E=base['lowerarm01.L'][:3,3];W=base['wrist.L'][:3,3]
    axis=np.cross(E-S,W-E);axis/=np.linalg.norm(axis)
    object_base={o.name:np.asarray(o.matrix_world,float).copy() for o in carried}
    local_body=np.asarray([v.co[:] for v in body.data.vertices],float).copy()
    rim_node=None;rim_report=None
    weld_node=None;old_weld=None;max_fist_surface=0.;max_outside_surface=0.;weld_rows=[]
    if weld:
        group=body.modifiers['504 static welded wrist'].node_group
        nodes=[n for n in group.nodes if n.bl_idname=='GeometryNodeMergeByDistance']
        if len(nodes)!=1:raise ValueError('CONNECTION521_WELD_GRAPH')
        weld_node=nodes[0];old_weld=float(weld_node.inputs['Distance'].default_value)
        if abs(old_weld-1e-5)>1e-10:raise ValueError('CONNECTION521_WELD_SOURCE_VALUE')
        if not rim:weld_node.inputs['Distance'].default_value=3e-5
    local_hand=np.asarray([v.co[:] for v in hand.data.vertices],float).copy();local_bridge=np.asarray([v.co[:] for v in bridge.data.vertices],float).copy()
    hand_normal_attr=hand.data.attributes.get('505 premerge tangent reference')
    bridge_normal_attr=bridge.data.attributes.get('505 premerge tangent reference')
    original={};desired={};deltas={};rig_matrices={}
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();rig_matrices[f]=np.asarray(rig.matrix_world,float).copy()
        original[f]={n:rig.matrix_world@b.matrix.copy() for n,b in rig.pose.bones.items()}
        P=np.asarray(original[f][parent]);parent_delta=P@np.linalg.inv(P0)
        angle=np.radians(6)*np.sin((f-276)*np.pi/24)
        arc=rigid_arc(angle,axis,E);D=parent_delta@arc;deltas[f]=D
        wanted={n:rig.matrix_world.inverted()@m for n,m in original[f].items()}
        for n in ARM:
            m=(parent_delta if n.startswith('upperarm') else D)@base[n]
            wanted[n]=rig.matrix_world.inverted()@Matrix(m.tolist())
        desired[f]=wanted
    channels,_=loader('nihang_spear436').bake_channels(rig.data.bones,desired,list(frames),set(ARM),Matrix.LocRotScale)
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update()
        for n in ARM:
            bone=rig.pose.bones[n];loc,quat,scale=channels[n][list(frames).index(f)];bone.rotation_mode='QUATERNION';bone.location=loc;bone.rotation_quaternion=quat;bone.scale=scale
            for prop in ['location','rotation_quaternion','scale']:bone.keyframe_insert(data_path=prop,frame=f,group='519connection proof only')
        bpy.context.view_layer.update()
        for ob in carried:
            ob.rotation_mode='QUATERNION';ob.matrix_world=Matrix((deltas[f]@object_base[ob.name]).tolist())
            for prop in ['location','rotation_quaternion','scale']:ob.keyframe_insert(data_path=prop,frame=f,group='519rigid accepted grip carry')
    if rim:rim_node,rim_report=proximal_rim_weld521(bpy,body,bridge,scene,out)
    boundary_details=[]
    rows=[];max_hand=0.;max_contact=0.;max_outside=0.;max_pose=0.;loops0=None;anchor_count=None
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();D=deltas[f]
        actual=points(hand);expected=(np.c_[local_hand,np.ones(len(local_hand))]@(D@object_base[hand.name]).T)[:,:3]
        err=float(np.max(abs(actual-expected)));max_hand=max(max_hand,err)
        pole_expected=D@object_base[pole.name];contact=float(np.max(abs(np.asarray(pole.matrix_world)-pole_expected)));max_contact=max(max_contact,contact)
        for n,m in original[f].items():
            if n in ARM or (n.endswith('.L') and n.startswith(('finger','metacarpal'))):continue
            max_outside=max(max_outside,float(np.max(abs(np.asarray(rig.matrix_world@rig.pose.bones[n].matrix)-np.asarray(m)))))
        for n in ARM:max_pose=max(max_pose,float(np.max(abs(np.asarray(rig.pose.bones[n].matrix)-np.asarray(desired[f][n])))))
        if rim:
            identity=prejoin_index521(bpy,body)
            if identity['topology']!=rim_report['topology_digest'] or identity['uv']!=rim_report['uv_digest']:raise ValueError('CONNECTION521_PREJOIN_IDENTITY_DRIFT')
        ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
        try:
            q=np.asarray([ev.matrix_world@v.co for v in me.vertices]);counts=np.zeros(len(me.edges),int);indices=np.asarray([l.edge_index for l in me.loops],int);np.add.at(counts,indices,1);edges=np.asarray([e.vertices[:] for e in me.edges],int)[counts==1];wr=D@np.r_[W,1.];local=np.linalg.norm(q-wr[:3],axis=1)<.07
            holes=int(np.count_nonzero(np.all(local[edges],axis=1)))
            corrected_q=q.copy() if weld else None
            if diagnostic and f in {276,299,300}:
                chosen=edges[np.all(local[edges],axis=1)]
                vids=np.unique(chosen);cloud=q[vids]
                nearest={}
                for ob in [hand,bridge]:
                    donor=points(ob)
                    dist=np.linalg.norm(cloud[:,None,:]-donor[None,:,:],axis=2) if len(cloud) else np.empty((0,len(donor)))
                    nearest[ob.name]=dist.min(axis=1).tolist() if len(cloud) else []
                groups={g.index:g.name for g in body.vertex_groups}
                weights=[sorted([(groups.get(g.group,'unknown'),float(g.weight)) for g in me.vertices[int(i)].groups],key=lambda x:-x[1])[:4] for i in vids]
                boundary_details.append(dict(frame=f,local_vertex_indices=vids.tolist(),world_points=cloud.tolist(),edges=chosen.tolist(),nearest_donor_m=nearest,evaluated_vertex_groups=weights,wrist_world=wr[:3].tolist(),hand_center=points(hand).mean(axis=0).tolist()))
            rows.append(dict(frame=f,vertices=len(me.vertices),local_open_edges=holes,hand_local_error_m=err,shaft_matrix_error=contact,angle_degrees=float(6*np.sin((f-276)*np.pi/24))))
        finally:ev.to_mesh_clear()
        if weld:
            from mathutils import Vector
            from mathutils.kdtree import KDTree
            # Exact same-pose source-distance counterfactual, not different indices.
            if rim:rim_node.mute=True
            else:weld_node.inputs['Distance'].default_value=old_weld
            bpy.context.view_layer.update()
            ev0=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me0=ev0.to_mesh()
            try:original_q=np.asarray([ev0.matrix_world@v.co for v in me0.vertices])
            finally:ev0.to_mesh_clear()
            if rim:rim_node.mute=False
            else:weld_node.inputs['Distance'].default_value=3e-5
            bpy.context.view_layer.update()
            trees=[]
            for cloud in [corrected_q,original_q]:
                tree=KDTree(len(cloud))
                for i,p in enumerate(cloud):tree.insert(Vector(p),i)
                tree.balance();trees.append(tree)
            fist_error=max(trees[0].find(Vector(p))[2] for p in actual)
            outside=0.
            for cloud,tree in [(original_q,trees[0]),(corrected_q,trees[1])]:
                protected=cloud[np.linalg.norm(cloud-wr[:3],axis=1)>.12]
                outside=max(outside,max((tree.find(Vector(p))[2] for p in protected),default=0.))
            max_fist_surface=max(max_fist_surface,fist_error);max_outside_surface=max(max_outside_surface,outside)
            weld_rows.append(dict(frame=f,original_vertices=len(original_q),corrected_vertices=len(corrected_q),final_fist_surface_error_m=fist_error,outside_wrist_surface_error_m=outside))
    scene.frame_set(276);bpy.context.view_layer.update()
    source_form=float(np.max(abs(points(hand)-(np.c_[local_hand,np.ones(len(local_hand))]@object_base[hand.name].T)[:,:3])))
    report=dict(source=ctx['source'],frames=list(frames),rows=rows,accepted_hand_local_error_m=max_hand,shaft_relative_contact_error=max_contact,other_bone_world_error=max_outside,authored_bone_pose_error=max_pose,anchor_hand_world_error_m=source_form,
        hand_source_data_unchanged=np.array_equal(local_hand,np.asarray([v.co[:] for v in hand.data.vertices],float)),bridge_source_data_unchanged=np.array_equal(local_bridge,np.asarray([v.co[:] for v in bridge.data.vertices],float)),
        flag='NOT_QUALIFIED after pole input change; proof views exclude flag, no whole performance adoption.',
        boundaries=f'Disposable{frames[0]}..{frames[-1]}connection test only; not integrated drop/hoist or accepted full-arm choreography.',artistic_acceptance=False)
    report.update(body_source_data_unchanged=np.array_equal(local_body,np.asarray([v.co[:] for v in body.data.vertices],float)),weld_correction=dict(applied=weld,proximal_rim_only=rim,rim_selection=rim_report,original_local_distance=old_weld,corrected_local_distance=3e-5 if weld else None,max_final_fist_surface_error_m=max_fist_surface,max_outside_wrist_surface_error_m=max_outside_surface,rows=weld_rows))
    (out/'connection519-carry.json').write_text(json.dumps(report,indent=2)+'\n')
    protected_fail=max_hand>1e-5 or max_contact>1e-5 or max_outside>1e-5 or max_pose>1e-5 or source_form>1e-5 or not report['hand_source_data_unchanged'] or not report['bridge_source_data_unchanged'] or not report['body_source_data_unchanged'] or max_fist_surface>1e-5 or max_outside_surface>1e-5
    if diagnostic:
        if protected_fail:raise ValueError('CONNECTION521_PROTECTED_DOMAIN_FAILURE')
        report.update(diagnostic_only=True,boundary_details=boundary_details,guard_passed=False,verified_motion=False)
        (out/'connection521-diagnostic.json').write_text(json.dumps(report,indent=2)+'\n')
        rig['connection521_diagnostic_only']='failed-boundary521-276:300'
        rig['connection520_anchor_hand_center']=points(hand).mean(axis=0).tolist()
        return dict(report='connection521-diagnostic.json',diagnostic_only=True)
    if protected_fail or max(r['local_open_edges'] for r in rows)>0:
        raise ValueError('CONNECTION519_CARRY_GUARD '+str(dict(hand=max_hand,contact=max_contact,outside_bones=max_outside,pose=max_pose,anchor=source_form,open_edges=max(r['local_open_edges'] for r in rows),final_fist_surface=max_fist_surface,outside_surface=max_outside_surface)))
    # Keep the old source-only marker. Add a restricted proof-window permission,
    # earned only after all actual-frame guards, never production/finish authority.
    rig['connection519_verified_window']=VALID_MARKER520 if valid_window else MOVING_MARKER
    if valid_window:rig['connection520_anchor_hand_center']=points(hand).mean(axis=0).tolist()
    return dict(report='connection519-carry.json')


def close_points521(points,cloud,limit=2e-5):
    """Exact small rim neighborhood, never a broad wrist/finger radius."""
    points=np.asarray(points,float);cloud=np.asarray(cloud,float)
    if points.ndim!=2 or cloud.ndim!=2 or points.shape[1]!=3 or cloud.shape[1]!=3 or not len(cloud):raise ValueError('CONNECTION521_RIM_POINTS')
    return np.min(np.linalg.norm(points[:,None,:]-cloud[None,:,:],axis=2),axis=1)<=limit

def proximal_rim_weld521(bpy,body,bridge,scene,out):
    from pathlib import Path
    root=Path(__file__).resolve().parents[4]
    path=root/'.runtime/factory-native/grip521-c567-diagnoseConnection/connection521-diagnostic.json'
    if hashlib.sha256(path.read_bytes()).hexdigest()!='b790d889b5d92053584d54f51990747ac694bab8b4d1a1f58917c68ff76d8219':raise ValueError('CONNECTION521_RIM_EVIDENCE_CHANGED')
    recorded=json.loads(path.read_text());cloud=np.asarray(next(r for r in recorded['boundary_details'] if r['frame']==300)['world_points'],float)
    if len(cloud)!=45:raise ValueError('CONNECTION521_RIM_EVIDENCE_SIZE')
    scene.frame_set(300);bpy.context.view_layer.update()
    pre=prejoin_index521(bpy,body);base=pre['points'];selected=close_points521(base,cloud);indices=np.flatnonzero(selected)
    bp=points(bridge);bridge_mask=close_points521(bp,cloud);counts=[len(indices),int(bridge_mask.sum())]
    report=dict(frame=300,raw_body_vertices=len(body.data.vertices),prejoin_vertices=len(base),matched_prejoin_vertices=counts[0],matched_bridge_vertices=counts[1],topology_digest=pre['topology'],uv_digest=pre['uv'],modifiers=[dict(name=m.name,type=m.type) for m in body.modifiers])
    (out/'connection521-rim-map.json').write_text(json.dumps(report,indent=2)+'\n')
    if not all(10<=n<=128 for n in counts):raise ValueError('CONNECTION521_RIM_SELECTION '+str(counts))
    mates=np.linalg.norm(base[selected][:,None,:]-bp[bridge_mask][None,:,:],axis=2)
    mate_error=float(max(mates.min(axis=0).max(),mates.min(axis=1).max()))
    if mate_error>2e-5:raise ValueError('CONNECTION521_UNPAIRED_RIM')
    attr_name='connection521_proximal_rim'
    if bridge.data.attributes.get(attr_name):raise ValueError('CONNECTION521_RIM_ATTRIBUTE_ALREADY_EXISTS')
    attr=bridge.data.attributes.new(attr_name,'BOOLEAN','POINT');attr.data.foreach_set('value',bridge_mask.tolist());bridge.data.update()
    group=body.modifiers['504 static welded wrist'].node_group
    join=next(n for n in group.nodes if n.bl_idname=='GeometryNodeJoinGeometry')
    body_links=[l for l in group.links if l.from_node.bl_idname=='NodeGroupInput' and l.to_node==join and l.from_socket.type=='GEOMETRY']
    if len(body_links)!=1:raise ValueError('CONNECTION521_PREJOIN_INPUT_GRAPH')
    body_source=body_links[0].from_socket;body_dest=body_links[0].to_socket
    store=group.nodes.new('GeometryNodeStoreNamedAttribute');store.data_type='BOOLEAN';store.domain='POINT';store.inputs['Name'].default_value=attr_name
    group.links.remove(body_links[0]);group.links.new(body_source,store.inputs['Geometry']);group.links.new(store.outputs['Geometry'],body_dest)
    index=group.nodes.new('GeometryNodeInputIndex');field=None
    for i in indices:
        cmp=group.nodes.new('ShaderNodeMath');cmp.operation='COMPARE';cmp.inputs[1].default_value=int(i);cmp.inputs[2].default_value=.1;group.links.new(index.outputs['Index'],cmp.inputs[0])
        if field is None:field=cmp.outputs[0]
        else:
            union=group.nodes.new('ShaderNodeMath');union.operation='MAXIMUM';group.links.new(field,union.inputs[0]);group.links.new(cmp.outputs[0],union.inputs[1]);field=union.outputs[0]
    group.links.new(field,next(x for x in store.inputs if x.name=='Value' and x.type=='BOOLEAN'))
    output=next(n for n in group.nodes if n.bl_idname=='NodeGroupOutput' and n.is_active_output)
    links=[l for l in group.links if l.to_socket==output.inputs['Geometry']];sources=[l.from_socket for l in links]
    if len(sources)!=1:raise ValueError('CONNECTION521_TAG_PROOF_OUTPUT')
    for link in links:group.links.remove(link)
    test_link=group.links.new(store.outputs['Geometry'],output.inputs['Geometry'])
    try:
        bpy.context.view_layer.update();ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=bpy.context.evaluated_depsgraph_get())
        try:
            tag=me.attributes.get(attr_name)
            if not tag:raise ValueError('CONNECTION521_TAG_NOT_PROPAGATED')
            mask=np.asarray([v.value for v in tag.data],bool);q=np.asarray([ev.matrix_world@v.co for v in me.vertices])
            if len(q)!=len(base) or not np.array_equal(np.flatnonzero(mask),indices):raise ValueError('CONNECTION521_RIM_TAG_PROPAGATION')
            tag_error=float(np.max(abs(q[mask]-base[selected])))
            if tag_error>1e-6:raise ValueError('CONNECTION521_RIM_TAG_POSITION')
        finally:ev.to_mesh_clear()
    finally:
        group.links.remove(test_link)
        for source in sources:group.links.new(source,output.inputs['Geometry'])
        bpy.context.view_layer.update()
    old=next(n for n in group.nodes if n.bl_idname=='GeometryNodeMergeByDistance');links=[l for l in group.links if l.from_socket==old.outputs['Geometry']];dest=[l.to_socket for l in links]
    if not 1<=len(dest)<=4:raise ValueError('CONNECTION521_WELD_OUTPUT_GRAPH')
    node=group.nodes.new('GeometryNodeMergeByDistance');node.name='521 proximal rim only';node.inputs['Distance'].default_value=3e-5
    field=group.nodes.new('GeometryNodeInputNamedAttribute');field.data_type='BOOLEAN';field.inputs['Name'].default_value=attr_name
    for link in links:group.links.remove(link)
    group.links.new(old.outputs['Geometry'],node.inputs['Geometry']);group.links.new(field.outputs['Attribute'],node.inputs['Selection'])
    for socket in dest:group.links.new(node.outputs['Geometry'],socket)
    bpy.context.view_layer.update()
    report.update(selected_prejoin_indices=indices.tolist(),maximum_mate_error_m=mate_error,tag_position_error_m=tag_error,hand_attributes_modified=False,raw_body_attributes_modified=False,original_weld_distance=float(old.inputs['Distance'].default_value),method='Second merge on evaluated prejoin body/bridge rim; topology/UV verified every frame, original broad weld unchanged.')
    (out/'connection521-rim-map.json').write_text(json.dumps(report,indent=2)+'\n')
    return node,report

def prejoin_index521(bpy,body):
    """Stable evaluated input after masks/subdivision, before all joins."""
    states=[(m,m.show_viewport) for m in body.modifiers];index=next(i for i,m in enumerate(body.modifiers) if m.name=='504 static welded wrist')
    try:
        for i,(m,_) in enumerate(states):
            if i>=index:m.show_viewport=False
        bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();ev=body.evaluated_get(dg);me=ev.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
        try:
            if not 1<len(me.vertices)<1_000_000 or not me.uv_layers.active:raise ValueError('CONNECTION521_PREJOIN_IDENTITY')
            topology=hashlib.sha256(np.asarray([len(me.vertices)],dtype='<i4').tobytes()+np.asarray([e.vertices[:] for e in me.edges],dtype='<i4').tobytes()+np.asarray([l.vertex_index for l in me.loops],dtype='<i4').tobytes()).hexdigest()
            uv=hashlib.sha256(np.asarray([x.uv[:] for x in me.uv_layers.active.data],dtype='<f4').tobytes()).hexdigest()
            counts=np.zeros(len(me.edges),int);np.add.at(counts,np.asarray([l.edge_index for l in me.loops],int),1)
            return dict(points=np.asarray([ev.matrix_world@v.co for v in me.vertices]),topology=topology,uv=uv,
                        boundary_edges=np.asarray([e.vertices[:] for e in me.edges],int)[counts==1])
        finally:ev.to_mesh_clear()
    finally:
        for m,v in states:m.show_viewport=v
        bpy.context.view_layer.update()
