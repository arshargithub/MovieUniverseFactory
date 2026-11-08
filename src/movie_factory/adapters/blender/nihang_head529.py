"""Finite accepted616 head-facing derivative; no arbitrary pose input."""
import hashlib,json
import numpy as np

SOURCE529='cf44bbac55ec47cde966b8ab66c6154788ba77ef363401ea4d6c0946a911afe7'
FRAMES529=tuple(range(252,392))

def blend_weight(frame):
    def smooth(x):
        x=min(1.,max(0.,x));return x*x*(3-2*x)
    return smooth((frame-252)/12)*smooth((391-frame)/11)

def head_neck_region(points,clavicle_left,clavicle_right,head_pivot,neck_base):
    """Source-specific skull/cervical envelope anchored above the clavicles.

    Neck01 is inside the neck, not the skin's lower anatomical attachment.
    Use actual collar landmarks; upper-arm joint sites stay outside.
    Residual source-skinned shoulder response is measured separately, never
    misreported as roundoff or as literally unchanged evaluated skin.
    """
    points=np.asarray(points,float);head=np.asarray(head_pivot,float)
    collar=(np.asarray(clavicle_left,float)+clavicle_right)/2
    axis=head-collar;length=np.linalg.norm(axis)
    if length<.05:raise ValueError('HEAD529_COLLAR_ANATOMY_REASSESS')
    axis/=length;v=points-collar;height=v@axis;radius=np.linalg.norm(v-height[:,None]*axis,axis=1)
    # Keep620's actual whole-skull envelope.622's attempt to replace it with
    # a cap at the head-bone pivot incorrectly excluded the lower jaw/chin.
    skull=(points[:,2]>=np.asarray(neck_base)[2]-.025)&(np.linalg.norm(points-head,axis=1)<.32)
    cervical=(height>-.01)&(height<length+.015)&(radius<.15)&(np.linalg.norm(points-head,axis=1)<.32)
    mask=skull|cervical
    return mask,collar,axis

def skin_pixel_bound(displacement_m):
    """Source-specific conservative norm bound at closest640/.82profile."""
    return float(displacement_m)*640/.82

def facing_delta(left,right,chest,pelvis,eye,pupil):
    """Actual bilateral shoulders/up define torso normal; no guessed bone axis.

    Pick the normal's anatomical sign nearest the observed face (a severe
    backward-facing source remains a separate diagnosis). Align yaw only,
    retaining the source head's pitch/roll rather than locking it to the chest.
    """
    side=np.asarray(left,float)-right;up=np.asarray(chest,float)-pelvis
    target=np.cross(side,up);face=np.asarray(pupil,float)-eye
    target[2]=0;face[2]=0
    if min(np.linalg.norm(target),np.linalg.norm(face))<1e-6:raise ValueError('HEAD529_DEGENERATE_FACING')
    target/=np.linalg.norm(target);face/=np.linalg.norm(face)
    if np.dot(target,face)<0:target=-target
    yaw=float(np.arctan2(np.cross(face,target)[2],np.dot(face,target)))
    if abs(yaw)>np.radians(75):raise ValueError('HEAD529_SOURCE_FACING_REASSESS')
    return yaw,target,face

def run(bpy,out,loader,capture_failed_guard=False):
    from mathutils import Matrix,Vector
    ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE529:raise ValueError('HEAD529_EXACT_ACCEPTED_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy)
    frames=(276,296,301,302) if capture_failed_guard else FRAMES529
    rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];body=bpy.data.objects['MF coherent Nihang body'];hand=bpy.data.objects['502 UNBOUND static fist target']
    head=rig.pose.bones['head'];subtree={head.name,*[p.name for p in head.children_recursive]}
    heads=[o for o in bpy.data.objects if o.parent==rig and o.name.startswith(('pupil.','iris.','eyeball.','brow.','MF Nihang ','MF347 integrated beard'))]
    if len(heads)!=17:raise ValueError('HEAD529_RECONCILE_HEAD_OWNERS')
    protected=[bpy.data.objects[n] for n in ['502 UNBOUND static fist target','504 static wrist bridge input','524 coherent spear hand and wrist carrier','LEADER spear world contact owner','leader spear shaft']]
    def raw(ob):return hashlib.sha256(np.asarray([v.co[:] for v in ob.data.vertices],float).tobytes()).hexdigest()
    def points(ob):
        ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ev.to_mesh()
        try:return np.asarray([ev.matrix_world@v.co for v in m.vertices],float)
        finally:ev.to_mesh_clear()
    def hs():return hashlib.sha256(np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],float).tobytes()).hexdigest()
    def center(ob):return ob.matrix_world@Vector(np.asarray([v.co[:] for v in ob.data.vertices],float).mean(0))
    raw_before={o.name:raw(o) for o in [body,hand,*heads] if o.type=='MESH'}
    surfaces={o.name:loader('nihang_drop524').source_surface_hash(o) for o in [body,hand,*heads] if o.type=='MESH'}
    def owners():
        capture=loader('evidence517').capture(bpy,scene)
        rows={capture[k]['owner']:capture[k] for k in ('body','hand','wrist_bridge','shaft')}
        for name,row in rows.items():
            # A frozen geometry owner is not a promise of identical ray hits
            # when the head moves. Actual visibility is separately reviewed.
            for key in ['projection','inside_camera_samples','first_ray_hit_owners','ray_origins','ray_directions']:row.pop(key,None)
            ob=bpy.data.objects[name];row['materials']=[m.name if m else None for m in ob.data.materials]
            if ob.type=='CURVE':row['curve_points']=[[list(p.co) for p in s.points] for s in ob.data.splines]
        rows[body.name]['armature_pose']={n:np.asarray(rig.matrix_world@p.matrix).tolist() for n,p in rig.pose.bones.items()}
        rows[body.name]['dependent_head_artifacts']={o.name:dict(parent=rig.name,world=np.asarray(o.matrix_world).tolist()) for o in heads}
        def rounded(m):
            a=np.round(np.asarray(m,float),6);a[a==0]=0.;return a.tolist()
        rows[horse.name]=dict(type='ARMATURE',world=rounded(horse.matrix_world),bones={p.name:dict(matrix=rounded(p.matrix),basis=rounded(p.matrix_basis)) for p in horse.pose.bones})
        return rows
    scene.frame_set(276);bpy.context.view_layer.update();before_owners=owners()
    states={}
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();H=rig.matrix_world@head.matrix
        eye=sum((center(bpy.data.objects[n]) for n in ['eyeball.L','eyeball.R']),Vector())/2
        pupil=sum((center(bpy.data.objects[n]) for n in ['pupil.L','pupil.R']),Vector())/2
        pos=lambda n:np.asarray(rig.matrix_world@rig.pose.bones[n].head,float)
        yaw,target,face=facing_delta(pos('upperarm01.L'),pos('upperarm01.R'),pos('spine01'),pos('spine05'),eye,pupil)
        bp=points(body);neck=np.asarray([pos(n) for n in ['neck01','neck02','neck03']]);base=neck[np.argmin(neck[:,2])]
        # A finite anatomical collar-to-skull envelope, not all influenced skin.
        # Independent hand/arm matrices and hand/spear surfaces stay protected.
        allowed,collar,neck_axis=head_neck_region(bp,pos('clavicle.L'),pos('clavicle.R'),np.asarray(H.translation),base)
        if not (100<int(allowed.sum())<len(bp)//2):raise ValueError('HEAD529_HEAD_REGION_REASSESS')
        states[f]=dict(head=H.copy(),yaw=yaw*blend_weight(f),weight=blend_weight(f),target=target,face=face,body_outside=bp[~allowed],outside_mask=~allowed,head_region_count=int(allowed.sum()),neck_base=base,collar=collar,neck_axis=neck_axis,
          bones={n:(rig.matrix_world@p.matrix).copy() for n,p in rig.pose.bones.items() if n not in subtree},horse=hs(),hand=hashlib.sha256(points(hand).tobytes()).hexdigest(),objects={o.name:o.matrix_world.copy() for o in heads+protected},eye=eye.copy(),pupil=pupil.copy())
        if f in {276,296,301,302}:states[f]['full_body_before']=bp
    for ob in [rig,*heads]:
        if ob.animation_data and ob.animation_data.action:ob.animation_data.action=ob.animation_data.action.copy()
    rows=[];footprints={}
    for f in frames:
        scene.frame_set(f);s=states[f];W=s['head'];D=Matrix.Translation(W.translation)@Matrix.Rotation(s['yaw'],4,'Z')@Matrix.Translation(-W.translation)
        head.rotation_mode='QUATERNION';head.matrix=rig.matrix_world.inverted()@D@W;bpy.context.view_layer.update()
        for prop in ['location','rotation_quaternion','scale']:head.keyframe_insert(data_path=prop,frame=f,group='529 head follows torso facing')
        actual=(rig.matrix_world@head.matrix)@W.inverted()
        for ob in heads:
            ob.rotation_mode='QUATERNION';ob.matrix_world=actual@s['objects'][ob.name]
            for prop in ['location','rotation_quaternion','scale']:ob.keyframe_insert(data_path=prop,frame=f,group='529 carried head artifacts')
        bpy.context.view_layer.update()
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update();s=states[f];bp=points(body)
        if len(bp)!=len(s['outside_mask']):raise ValueError('HEAD529_TOPOLOGY_CHANGED')
        eye=sum((center(bpy.data.objects[n]) for n in ['eyeball.L','eyeball.R']),Vector())/2;pupil=sum((center(bpy.data.objects[n]) for n in ['pupil.L','pupil.R']),Vector())/2
        face=np.asarray(pupil-eye,float);face[2]=0;face/=np.linalg.norm(face)
        outside=float(np.max(abs(bp[s['outside_mask']]-s['body_outside'])))
        if 'full_body_before' in s:
            footprints[f'before_{f}']=s['full_body_before'];footprints[f'after_{f}']=bp;footprints[f'outside_mask_{f}']=s['outside_mask']
        outside_indices=np.flatnonzero(s['outside_mask']);per_point=np.max(abs(bp[s['outside_mask']]-s['body_outside']),axis=1);worst=int(np.argmax(per_point));witness=dict(evaluated_vertex=int(outside_indices[worst]),before=s['body_outside'][worst].tolist(),after=bp[outside_indices[worst]].tolist(),head_pivot=s['head'].translation[:],neck_base=s['neck_base'].tolist(),source_distance_to_head_m=float(np.linalg.norm(s['body_outside'][worst]-np.asarray(s['head'].translation))),source_height_above_neck_base_m=float(s['body_outside'][worst,2]-s['neck_base'][2]))
        # Same source f32 transport scale; not an anatomical relaxation.
        scale=float(np.max(abs(s['body_outside'])));limit=min(1e-5,max(1e-6,4*float(np.spacing(np.float32(scale)))))
        norm=float(np.linalg.norm(bp[s['outside_mask']]-s['body_outside'],axis=1).max())
        pixels=skin_pixel_bound(norm)  # Conservative closest head/torso evidence profile.
        boneerr=max(float(np.max(abs(np.asarray(rig.matrix_world@rig.pose.bones[n].matrix)-np.asarray(M)))) for n,M in s['bones'].items())
        properr=max(float(np.max(abs(np.asarray(o.matrix_world)-np.asarray(s['objects'][o.name])))) for o in protected)
        H=rig.matrix_world@head.matrix;delta=H@s['head'].inverted()
        ownererr=max(float(np.max(abs(np.asarray(o.matrix_world)-np.asarray(delta@s['objects'][o.name])))) for o in heads)
        expected=np.asarray(Matrix.Rotation(s['yaw'],3,'Z'))@s['face']
        rows.append(dict(frame=f,blend_weight=s['weight'],applied_yaw_deg=float(np.degrees(s['yaw'])),before_forward=s['face'].tolist(),torso_forward=s['target'].tolist(),after_forward=face.tolist(),facing_error_deg=float(np.degrees(np.arccos(np.clip(np.dot(face,s['target']),-1,1)))),expected_facing_error_deg=float(np.degrees(np.arccos(np.clip(np.dot(face,expected),-1,1)))),outside_head_max_error_m=outside,outside_guard_witness=witness,outside_points_above_roundoff=int(sum(per_point>limit)),roundoff_limit_m=limit,outside_original_roundoff_guard='PASS' if outside<=limit else 'FAIL',outside_skinning_norm_m=norm,outside_skinning_pixel_upper_bound=pixels,non_head_bone_matrix_error=boneerr,protected_object_matrix_error=properr,head_owner_matrix_error=ownererr,horse_unchanged=hs()==s['horse'],hand_world_unchanged=hashlib.sha256(points(hand).tobytes()).hexdigest()==s['hand'],head_region_vertices=s['head_region_count'],neck_base_world=s['neck_base'].tolist(),collar_anchor_world=s['collar'].tolist(),neck_axis_world=s['neck_axis'].tolist()))
    raw_ok=all(raw_before[o.name]==raw(o) and surfaces[o.name]==loader('nihang_drop524').source_surface_hash(o) for o in [body,hand,*heads] if o.type=='MESH')
    ok=raw_ok and all(r['expected_facing_error_deg']<.25 and (r['facing_error_deg']<.25 if r['blend_weight']==1 else True) and r['outside_skinning_pixel_upper_bound']<.25 and r['non_head_bone_matrix_error']<1e-6 and r['protected_object_matrix_error']<1e-6 and r['head_owner_matrix_error']<1e-5 and r['horse_unchanged'] and r['hand_world_unchanged'] for r in rows)
    report=dict(source=ctx['source'],guard_status='PASS' if ok else 'FAIL',known_failures=[] if ok else ['Head-facing or protected-domain guard failed.'],frames=list(frames),capture_failed_guard=capture_failed_guard,rows=rows,raw_geometry_and_surfaces_unchanged=raw_ok,head_owners=[o.name for o in heads],allowed_bones=sorted(subtree),artistic_acceptance=False,scope='Head yaw follows anatomical torso normal; original head pitch/roll retained. Head subtree/17carried artifacts and head-neck skin change; small residual source-skinned shoulder response is separately bounded and visually reviewed. Raw geometry/materials, all non-head bone poses, accepted arms/fist/drop/horse/camera remain frozen. Numeric guards do not qualify naturalness.')
    scene.frame_set(276);bpy.context.view_layer.update();after_owners=owners()
    for name,value in [('before-owners529.json',before_owners),('after-owners529.json',after_owners)]:
        (out/name).write_text(json.dumps(value,indent=2)+'\n')
    report['owner_readbacks']=dict(before='before-owners529.json',after='after-owners529.json',scope='Actual before/current276geometry/pose; view-dependent ray hits omitted from frozen-geometry selectors, actual visibility reviewed in images.')
    report['skin_coupling529']=dict(profile=dict(width=640,orthographic_scale_m=.82),maximum_projected_upper_bound_px=.25,original_roundoff_failures=[r['frame'] for r in rows if r['outside_original_roundoff_guard']=='FAIL'],scope='Outside-region source-skinned response is bounded below quarter pixel at closest head/torso profile, with exact raw data/non-head poses and hand/prop/horse preserved. Original roundoff failure retained, not called numerical noise. Physical appearance still needs actual visual review; no universal tolerance or art acceptance.')
    (out/'head529.json').write_text(json.dumps(report,indent=2)+'\n')
    np.savez_compressed(out/'head529-footprints.npz',**footprints)
    if not ok and not capture_failed_guard:raise ValueError('HEAD529_PRESERVATION')
    scene.frame_set(296);bpy.context.view_layer.update();return dict(report='head529.json',diagnostic_only=True)
