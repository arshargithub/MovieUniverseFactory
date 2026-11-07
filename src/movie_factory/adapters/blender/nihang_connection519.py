"""Closed exact-source inspection for the moving accepted grip interface.

Readbacks only. Frame evaluation is restored; no input mesh, rig, shader or
animation edits. Base vertices are sampled before geometry-changing modifiers,
so a merge-by-distance topology change cannot masquerade as deformation.
"""
import hashlib,json
import numpy as np
SOURCE='0f3e7357de7681f33d290be69c6b0c53a5a0853874253e712ea2d11338f17924'
FRAMES=tuple(range(264,289))
OWNERS=('MF coherent Nihang body','502 UNBOUND static fist target','504 static wrist bridge input')
BONES=('clavicle.L','shoulder01.L','upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L','wrist.L')

def validate(e):
    if set(e)!={'kind','target','phase'} or e['kind']!='mounted_connection519' or e['target']!='mounted leader' or e['phase'] not in {'inspect','carry','carry_valid520'}:
        raise ValueError('CONNECTION519_CLOSED_INSPECTION')
    return e

def points(ob):
    return np.asarray([ob.matrix_world@v.co for v in ob.data.vertices],float)

def run(bpy,out,e,loader):
    validate(e)
    if e['phase'] in {'carry','carry_valid520'}:return carry(bpy,out,loader,valid_window=e['phase']=='carry_valid520')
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

def carry(bpy,out,loader,valid_window=False):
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
        ev=body.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
        try:
            q=np.asarray([ev.matrix_world@v.co for v in me.vertices]);counts=np.zeros(len(me.edges),int);indices=np.asarray([l.edge_index for l in me.loops],int);np.add.at(counts,indices,1);edges=np.asarray([e.vertices[:] for e in me.edges],int)[counts==1];wr=D@np.r_[W,1.];local=np.linalg.norm(q-wr[:3],axis=1)<.07
            holes=int(np.count_nonzero(np.all(local[edges],axis=1)))
            rows.append(dict(frame=f,vertices=len(me.vertices),local_open_edges=holes,hand_local_error_m=err,shaft_matrix_error=contact,angle_degrees=float(6*np.sin((f-276)*np.pi/24))))
        finally:ev.to_mesh_clear()
    scene.frame_set(276);bpy.context.view_layer.update()
    source_form=float(np.max(abs(points(hand)-(np.c_[local_hand,np.ones(len(local_hand))]@object_base[hand.name].T)[:,:3])))
    report=dict(source=ctx['source'],frames=list(frames),rows=rows,accepted_hand_local_error_m=max_hand,shaft_relative_contact_error=max_contact,other_bone_world_error=max_outside,authored_bone_pose_error=max_pose,anchor_hand_world_error_m=source_form,
        hand_source_data_unchanged=np.array_equal(local_hand,np.asarray([v.co[:] for v in hand.data.vertices],float)),bridge_source_data_unchanged=np.array_equal(local_bridge,np.asarray([v.co[:] for v in bridge.data.vertices],float)),
        flag='NOT_QUALIFIED after pole input change; proof views exclude flag, no whole performance adoption.',
        boundaries=f'Disposable{frames[0]}..{frames[-1]}connection test only; not integrated drop/hoist or accepted full-arm choreography.',artistic_acceptance=False)
    (out/'connection519-carry.json').write_text(json.dumps(report,indent=2)+'\n')
    if max_hand>1e-5 or max_contact>1e-5 or max_outside>1e-5 or max_pose>1e-5 or source_form>1e-5 or not report['hand_source_data_unchanged'] or max(r['local_open_edges'] for r in rows)>0:
        raise ValueError('CONNECTION519_CARRY_GUARD '+str((max_hand,max_contact,max_outside,max_pose,source_form,max(r['local_open_edges'] for r in rows))))
    # Keep the old source-only marker. Add a restricted proof-window permission,
    # earned only after all actual-frame guards, never production/finish authority.
    rig['connection519_verified_window']=VALID_MARKER520 if valid_window else MOVING_MARKER
    if valid_window:rig['connection520_anchor_hand_center']=points(hand).mean(axis=0).tolist()
    return dict(report='connection519-carry.json')
