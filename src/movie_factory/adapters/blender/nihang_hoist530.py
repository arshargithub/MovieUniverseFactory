"""Closed source624 hoist study; no arbitrary pose/code payloads."""
import hashlib,json
import numpy as np
SOURCE530='18d2736df0427fc54658125c531a198fe5476c103e29dc6b3ff1039157504eb0'
ARM530=('upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L','wrist.L')
STUDY_FRAMES530=(276,286,296,300,301,302,306,310,314,318,322,326,330,334,340,348,360,367)
VIEWS530={'connection519_hoist_reference530','connection519_hoist_reverse530','connection519_hoist_front530','connection519_hoist_context530'}

def inspect(bpy,out,loader):
    from mathutils import Vector
    ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE530:raise ValueError('HOIST530_EXACT_ACCEPTED_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy);original=scene.frame_current
    rig=bpy.data.objects['MF coherent Nihang rig'];hand=bpy.data.objects['502 UNBOUND static fist target'];body=bpy.data.objects['MF coherent Nihang body'];bridge=bpy.data.objects['504 static wrist bridge input'];carrier=bpy.data.objects['524 coherent spear hand and wrist carrier']
    old=loader('nihang_connection519');arrays={};rows=[]
    def raw(ob):return hashlib.sha256(np.asarray([v.co[:] for v in ob.data.vertices],float).tobytes()).hexdigest()
    before={o.name:raw(o) for o in [body,hand,bridge,carrier]}
    def pts(ob):
        ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());m=ev.to_mesh()
        try:return np.asarray([ev.matrix_world@v.co for v in m.vertices],float)
        finally:ev.to_mesh_clear()
    try:
        for f in STUDY_FRAMES530:
            scene.frame_set(f);bpy.context.view_layer.update()
            names=['502 UNBOUND static fist target','504 static wrist bridge input','524 coherent spear hand and wrist carrier','LEADER spear world contact owner','leader spear shaft','502 static local wood grip collar']
            pre=old.prejoin_index521(bpy,body);arrays[f'pre_{f}']=pre['points']
            for label,o in [('hand',hand),('bridge',bridge),('carrier',carrier)]:arrays[f'{label}_{f}']=pts(o)
            row=dict(frame=f,bones={n:dict(head=list(rig.matrix_world@p.head),tail=list(rig.matrix_world@p.tail),world=np.asarray(rig.matrix_world@p.matrix).tolist(),parent=p.parent.name if p.parent else None) for n,p in rig.pose.bones.items()},objects={n:dict(world=np.asarray(bpy.data.objects[n].matrix_world).tolist(),parent=bpy.data.objects[n].parent.name if bpy.data.objects[n].parent else None) for n in names},pre_topology=pre['topology'],pre_uv=pre['uv'],mask=list(body.modifiers['504 static welded wrist'].node_group.nodes['Vector Math'].inputs[1].default_value))
            S,E,W=[np.array(row['bones'][n]['head']) for n in ('upperarm01.L','lowerarm01.L','wrist.L')];row['elbow_interior_deg']=float(np.degrees(np.arccos(np.clip(np.dot(S-E,W-E)/np.linalg.norm(S-E)/np.linalg.norm(W-E),-1,1))));rows.append(row)
    finally:scene.frame_set(original);bpy.context.view_layer.update()
    if any(before[o.name]!=raw(o) for o in [body,hand,bridge,carrier]):raise ValueError('HOIST530_INSPECTION_CHANGED_RAW')
    # Explicit unaccepted inspection metadata, not a pose/motion qualification.
    rig['hoist530_diagnostic']=SOURCE530
    np.savez_compressed(out/'hoist530-readback.npz',**arrays)
    report=dict(source=ctx['source'],source_unchanged=True,frames=list(STUDY_FRAMES530),rows=rows,artistic_acceptance=False,scope='Read-only native source/owner/joint/skin study. Metadata enables only bounded hoist530diagnostic views, not art/production qualification. No pose/geometry/material authoring.')
    (out/'hoist530-inspection.json').write_text(json.dumps(report,indent=2)+'\n');return dict(report='hoist530-inspection.json',data='hoist530-readback.npz',diagnostic_only=True)

def smooth530(t):
    t=min(1.,max(0.,float(t)));return t*t*(3-2*t)

def family_clock530(frame):
    """Reference-aligned rise, brief high carry, recovery; native clock unchanged."""
    if frame<=310:return 301.,0.
    if frame<323:
        t=(frame-310)/13;return 301-25*smooth530(t),55*smooth530((t-.12)/.88)
    if frame<=337:return 276.,55.
    t=smooth530((frame-337)/15);return 276+10*t,55*(1-t)

def hinge530(shoulder,low_elbow,low_wrist,high_elbow,high_wrist,t):
    """Fixed-length two-link interpolation; returns actual elbow and wrist.

    Endpoint positions are native readback in one actual moving shoulder frame.
    No anatomical acceptance or arbitrary model-provided pose code.
    """
    s,e0,w0,e1,w1=[np.asarray(x,float) for x in (shoulder,low_elbow,low_wrist,high_elbow,high_wrist)]
    if not 0<=t<=1:raise ValueError('HOIST530_HINGE_TIME')
    a=np.linalg.norm(e0-s);b=np.linalg.norm(w0-e0);w=w0*(1-t)+w1*t;d=np.linalg.norm(w-s)
    if not abs(a-b)+1e-6<d<a+b-1e-6:raise ValueError('HOIST530_UNREACHABLE_HINGE')
    u=(w-s)/d;hint=(e0*(1-t)+e1*t)-s;v=hint-u*np.dot(hint,u);nv=np.linalg.norm(v)
    if nv<1e-6:raise ValueError('HOIST530_AMBIGUOUS_HINGE_SIDE')
    x=(a*a-b*b+d*d)/(2*d);y=np.sqrt(max(0,a*a-x*x));e=s+u*x+(v/nv)*y
    return e,w


def pose(bpy,out,loader,arc=False,corrective=False,continuous=False):
    """Three independently inspected poses only; cannot qualify continuous motion."""
    from mathutils import Matrix,Vector,Quaternion,Euler
    from mathutils.kdtree import KDTree
    ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE530:raise ValueError('HOIST530_EXACT_ACCEPTED_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy);rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig'];body=bpy.data.objects['MF coherent Nihang body'];hand=bpy.data.objects['502 UNBOUND static fist target'];bridge=bpy.data.objects['504 static wrist bridge input'];carrier=bpy.data.objects['524 coherent spear hand and wrist carrier'];pole=bpy.data.objects['LEADER spear world contact owner'];shaft=bpy.data.objects['leader spear shaft'];collar=bpy.data.objects['502 static local wood grip collar']
    old=loader('nihang_connection519');drop=loader('nihang_drop524');frames=tuple(range(302,377)) if continuous else (314,330,348);changed={ARM530[0],*[p.name for p in rig.pose.bones[ARM530[0]].children_recursive]};parent=rig.pose.bones[ARM530[0]].parent.name;carried=[hand,bridge,pole]+([collar] if collar.parent!=pole else [])
    def pts(o):
        ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
        try:return np.asarray([ev.matrix_world@v.co for v in me.vertices],float)
        finally:ev.to_mesh_clear()
    def raw(o):return hashlib.sha256(np.asarray([v.co[:] for v in o.data.vertices],float).tobytes()).hexdigest()
    def hs():return hashlib.sha256(np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],float).tobytes()).hexdigest()
    def local_channels(owner):
        mode=owner.rotation_mode
        if continuous and mode not in {'QUATERNION','XYZ','XZY','YXZ','YZX','ZXY','ZYX'}:raise ValueError('HOIST530_UNSUPPORTED_ROTATION_REPRESENTATION:'+owner.name+':'+mode)
        prop='rotation_quaternion' if mode=='QUATERNION' else 'rotation_euler'
        return dict(mode=mode,rotation_property=prop,location=list(owner.location),rotation=list(getattr(owner,prop)),scale=list(owner.scale))
    def restore_channels(owner,values,f):
        if owner.rotation_mode!=values['mode']:raise ValueError('HOIST530_SOURCE_MODE_CHANGED:'+owner.name)
        owner.location=values['location'];owner.scale=values['scale'];setattr(owner,values['rotation_property'],values['rotation'])
        for prop in ['location',values['rotation_property'],'scale']:owner.keyframe_insert(data_path=prop,frame=f,group='530 exact source outside clip')
    original_keys={o.name:[k.name for k in o.data.shape_keys.key_blocks][1:] for o in [hand,bridge,carrier]}
    geom={o.name:(raw(o),drop.source_surface_hash(o)) for o in [body,hand,bridge,carrier]};states={}
    for f in range(252,392):
        scene.frame_set(f);bpy.context.view_layer.update();ce=carrier.evaluated_get(bpy.context.evaluated_depsgraph_get())
        if continuous and max(np.ptp(np.asarray(ce.bound_box),axis=0))<.03:raise ValueError('HOIST530_CARRIER_BOUND_UNAVAILABLE')
        states[f]=dict(bone_channels={n:local_channels(rig.pose.bones[n]) for n in changed} if continuous else {},object_channels={o.name:local_channels(o) for o in carried} if continuous else {},carrier_world=carrier.matrix_world.copy(),carrier_bounds=[Vector(x) for x in ce.bound_box],mask_value=list(body.modifiers['504 static welded wrist'].node_group.nodes['Vector Math'].inputs[1].default_value),key_values={o.name:{n:o.data.shape_keys.key_blocks[n].value for n in original_keys[o.name]} for o in [hand,bridge,carrier]},rig_world=rig.matrix_world.copy(),bones={n:(rig.matrix_world@p.matrix).copy() for n,p in rig.pose.bones.items()},horse=hs(),hand=hashlib.sha256(pts(hand).tobytes()).hexdigest(),objects={o.name:o.matrix_world.copy() for o in carried},shaft=shaft.matrix_world.copy())
    scene.frame_set(330);bpy.context.view_layer.update()
    capture=loader('evidence517').capture(bpy,scene)
    def owner_capture():
        cap=loader('evidence517').capture(bpy,scene);rows={cap[k]['owner']:cap[k] for k in ('body','hand','wrist_bridge','shaft')}
        for row in rows.values():
            for k in ['projection','inside_camera_samples','first_ray_hit_owners','ray_origins','ray_directions']:row.pop(k,None)
        rows[body.name]['armature_pose']={n:np.asarray(rig.matrix_world@p.matrix).tolist() for n,p in rig.pose.bones.items()}
        def rnd(m):
            a=np.round(np.asarray(m,float),6);a[a==0]=0.;return a.tolist()
        rows[horse.name]=dict(type='ARMATURE',world=rnd(horse.matrix_world),bones={p.name:dict(matrix=rnd(p.matrix),basis=rnd(p.matrix_basis)) for p in horse.pose.bones});return rows
    before_owners=owner_capture()
    edges=np.asarray([e.vertices[:] for e in bridge.data.edges],int);counts=np.zeros(len(edges),int);np.add.at(counts,np.asarray([l.edge_index for l in bridge.data.loops],int),1);parts=drop.boundary_components(edges[counts==1]);prox=np.asarray(next(x['indices'] for x in parts if len(x['indices'])==48),int);dist=np.asarray(next(x['indices'] for x in parts if len(x['indices'])==501),int);keep=np.array([i for i in range(len(bridge.data.vertices)) if i not in set(dist)],int)
    if len(carrier.data.vertices)!=len(hand.data.vertices)+len(keep):raise ValueError('HOIST530_CARRIER_LAYOUT')
    scene.frame_set(301);bpy.context.view_layer.update();pre301=old.prejoin_index521(bpy,body);bw301=pts(bridge);tree301=KDTree(len(pre301['points']))
    for i,p in enumerate(pre301['points']):tree301.insert(Vector(p),i)
    tree301.balance();fixed_mates=np.array([tree301.find(Vector(p))[1] for p in bw301[prox]],int)
    if max(tree301.find(Vector(p))[2] for p in bw301[prox])>4e-5:raise ValueError('HOIST530_ACCEPTED301_RIM')
    original_scene_range=[scene.frame_start,scene.frame_end]
    refs={};wanted={};mask=body.modifiers['504 static welded wrist'].node_group.nodes['Vector Math'].inputs[1]
    samples={};source_cache={}
    if corrective:
        if not arc:raise ValueError('HOIST530_CORRECTIVE_REQUIRES_ACTUAL_OWNER_ARC')
        scene.frame_set(301);bpy.context.view_layer.update();canonical_wrist=(rig.matrix_world@rig.pose.bones['wrist.L'].matrix).translation;canonical_pole=pole.matrix_world.to_quaternion()
        for sample in [301,276,286]:
            scene.frame_set(sample);bpy.context.view_layer.update();source_cache[sample]=dict(bones={n:(rig.matrix_world@p.matrix).copy() for n,p in rig.pose.bones.items()},pole=pole.matrix_world.copy());w=(rig.matrix_world@rig.pose.bones['wrist.L'].matrix).translation;q=pole.matrix_world.to_quaternion()@canonical_pole.inverted();delta=Matrix.Translation(w)@q.to_matrix().to_4x4()@Matrix.Translation(-canonical_wrist);inv=delta.inverted();samples[sample]={k:np.asarray([inv@Vector(p) for p in pts(o)]) for k,o in [('hand',hand),('bridge',bridge)]}
    if continuous:
        if not arc or not corrective:raise ValueError('HOIST530_MOTION_REQUIRES_SOURCE_CORRECTIVE_ARC')
        scene.frame_set(301);bpy.context.view_layer.update();cached_inputs=dict(hand=pts(hand),bridge=pts(bridge),objects={o.name:o.matrix_world.copy() for o in carried},hand_matrix=hand.matrix_world.copy(),carrier_matrix=carrier.matrix_world.copy(),shaft_matrix=shaft.matrix_world.copy(),mask=body.matrix_world@Vector(mask.default_value))
    for f in frames:
        rf,angle=family_clock530(f)
        if arc:
            def endpoint(sample,lift):
                if continuous:b=source_cache[sample]['bones'];sample_pole=source_cache[sample]['pole']
                else:
                    scene.frame_set(sample);bpy.context.view_layer.update();b={n:(rig.matrix_world@p.matrix).copy() for n,p in rig.pose.bones.items()};sample_pole=pole.matrix_world.copy()
                h=states[f]['bones'][parent]@b[parent].inverted();s=states[f]['bones'][ARM530[0]].translation;h=Matrix.Translation(s-h@b[ARM530[0]].translation)@h;e=h@b['lowerarm01.L'].translation;w=h@b['wrist.L'].translation;axis=(e-s).cross(w-e).normalized();u=Matrix.Translation(s)@Matrix.Rotation(np.radians(lift),4,axis)@Matrix.Translation(-s);forward=Matrix.Translation(u@e-e)@h
                result={n:(u@h if n.startswith('upperarm') else forward)@b[n] for n in changed};result['__pole__']=forward@sample_pole;return result
            high=endpoint(276,55.)
            if f<=337:a=endpoint(301,0.);z=high;t=smooth530((f-310)/13)
            else:a=high;z=endpoint(286,0.);t=smooth530((f-337)/15)
            S=a[ARM530[0]].translation;e,w=hinge530(S,a['lowerarm01.L'].translation,a['wrist.L'].translation,z['lowerarm01.L'].translation,z['wrist.L'].translation,t);Enew=Vector(e);Wnew=Vector(w)
            target={};align={}
            for name,at,v0,v1 in [(ARM530[0],S,a['lowerarm01.L'].translation-S,Enew-S),('lowerarm01.L',Enew,a['wrist.L'].translation-a['lowerarm01.L'].translation,Wnew-Enew)]:
                qa=a[name].to_quaternion();qb=z[name].to_quaternion();q=qa.slerp(qb,t);pred=(q@qa.inverted())@v0;fix=pred.rotation_difference(v1);align[name]=fix;q=fix@q;target[name]=Matrix.LocRotScale(at,q,a[name].to_scale().lerp(z[name].to_scale(),t))
            target['wrist.L']=Matrix.LocRotScale(Wnew,a['wrist.L'].to_quaternion().slerp(z['wrist.L'].to_quaternion(),t),a['wrist.L'].to_scale().lerp(z['wrist.L'].to_scale(),t))
            Tu=target[ARM530[0]]@a[ARM530[0]].inverted();Tl=target['lowerarm01.L']@a['lowerarm01.L'].inverted()
            if continuous:B=source_cache[301]['bones'];base_pole=source_cache[301]['pole']
            else:
                scene.frame_set(301);bpy.context.view_layer.update();B={n:(rig.matrix_world@p.matrix).copy() for n,p in rig.pose.bones.items()};base_pole=pole.matrix_world.copy()
            prop_q=a['__pole__'].to_quaternion().slerp(z['__pole__'].to_quaternion(),t);prop_delta=prop_q@base_pole.to_quaternion().inverted();F=Matrix.Translation(Wnew)@prop_delta.to_matrix().to_4x4()@Matrix.Translation(-B['wrist.L'].translation);target_world={}
            for n in changed:target_world[n]=(Tu@a[n] if n.startswith('upperarm') else Tl@a[n] if n.startswith('lowerarm') else F@B[n])
            target_world['wrist.L']=target['wrist.L'];rf=301.;angle=None
            if np.max(abs(np.linalg.svd(np.asarray(F)[:3,:3])[1]-1))>2e-5:raise ValueError('HOIST530_NONRIGID_ACCEPTED_HAND')
        else:
            scene.frame_set(int(rf),subframe=rf-int(rf));bpy.context.view_layer.update();B={n:(rig.matrix_world@p.matrix).copy() for n,p in rig.pose.bones.items()};H=states[f]['bones'][parent]@B[parent].inverted();S0=H@B[ARM530[0]].translation;S=states[f]['bones'][ARM530[0]].translation;H=Matrix.Translation(S-S0)@H;E=H@B['lowerarm01.L'].translation;W=H@B['wrist.L'].translation;axis=(E-S).cross(W-E).normalized();U=Matrix.Translation(S)@Matrix.Rotation(np.radians(angle),4,axis)@Matrix.Translation(-S);Enew=U@E;F=Matrix.Translation(Enew-E)@H
        pre=pre301 if continuous else old.prejoin_index521(bpy,body);bw=cached_inputs['bridge'] if continuous else pts(bridge);mates=fixed_mates
        if pre['topology']!=pre301['topology']:raise ValueError('HOIST530_FIXED_BODY_RIM_IDENTITY')
        weight=drop.bridge_weights(bw,edges,prox,dist);nearest=np.argmin(np.linalg.norm(bw[:,None,:]-bw[prox][None,:,:],axis=2),axis=1)
        hand_matrix=cached_inputs['hand_matrix'] if continuous else hand.matrix_world.copy();wrist_ref=B['wrist.L'];refs[f]=dict(reference_frame=rf,upper_rotation_deg=angle,body_pre=pre,hand=cached_inputs['hand'] if continuous else pts(hand),bridge=bw,mates=mates,weight=weight,nearest=nearest,objects=cached_inputs['objects'] if continuous else {o.name:o.matrix_world.copy() for o in carried},hand_matrix=hand_matrix,carrier_matrix=cached_inputs['carrier_matrix'] if continuous else carrier.matrix_world.copy(),shaft_matrix=cached_inputs['shaft_matrix'] if continuous else shaft.matrix_world.copy(),mask=cached_inputs['mask'] if continuous else body.matrix_world@Vector(mask.default_value),F=F)
        if corrective:
            first,last=(301,276) if f<=337 else (276,286)
            refs[f]['hand']=samples[first]['hand']*(1-t)+samples[last]['hand']*t
            refs[f]['bridge']=samples[first]['bridge']*(1-t)+samples[last]['bridge']*t
        wanted[f]={n:states[f]['rig_world'].inverted()@m for n,m in states[f]['bones'].items()}
        for n in changed:wanted[f][n]=states[f]['rig_world'].inverted()@(target_world[n] if arc else (U@H if n.startswith('upperarm') else F)@B[n])
    if rig.animation_data and rig.animation_data.action:rig.animation_data.action=rig.animation_data.action.copy()
    channels,_=loader('nihang_spear436').bake_channels(rig.data.bones,wanted,list(frames),changed,Matrix.LocRotScale)
    scene.frame_set(301);bpy.context.view_layer.update();previous_q={o.name:o.rotation_quaternion.copy() if o.rotation_mode=='QUATERNION' else o.matrix_basis.to_quaternion() for o in carried+[carrier]};previous_euler={o.name:o.rotation_euler.copy() for o in carried}
    bone_euler={n:rig.pose.bones[n].rotation_euler.copy() for n in changed}
    if continuous:
        for n in changed:
            seed=states[301]['bone_channels'][n]
            if seed['mode']=='QUATERNION' and channels[n][0][1].dot(Quaternion(seed['rotation']))<0:
                for _,q,_ in channels[n]:q.negate()
    keys={};expected={};pose_rows=[]
    for f in frames:
        if continuous and f%8==0:print('HOIST530_AUTHOR',f,flush=True)
        scene.frame_set(f);bpy.context.view_layer.update();r=refs[f]
        for n in sorted(changed):
            p=rig.pose.bones[n];loc,q,scale=channels[n][list(frames).index(f)];p.location=loc;p.scale=scale
            if not continuous:p.rotation_mode='QUATERNION'
            prop='rotation_quaternion' if p.rotation_mode=='QUATERNION' else 'rotation_euler'
            if prop=='rotation_quaternion':p.rotation_quaternion=q
            else:p.rotation_euler=q.to_euler(p.rotation_mode,bone_euler[n]);bone_euler[n]=p.rotation_euler.copy()
            for field in ['location',prop,'scale']:p.keyframe_insert(data_path=field,frame=f,group='530 bounded hoist')
        bpy.context.view_layer.update()
        for o in carried:
            if continuous and o==bridge:continue # Vertex-space bridge, not a second rigid owner.
            if not continuous:o.rotation_mode='QUATERNION'
            o.matrix_world=r['F']@r['objects'][o.name]
            prop='rotation_quaternion' if o.rotation_mode=='QUATERNION' else 'rotation_euler'
            if continuous:
                if prop=='rotation_quaternion':
                    if o.rotation_quaternion.dot(previous_q[o.name])<0:o.rotation_quaternion.negate()
                    previous_q[o.name]=o.rotation_quaternion.copy()
                else:o.rotation_euler.make_compatible(previous_euler[o.name]);previous_euler[o.name]=o.rotation_euler.copy()
            for field in ['location',prop,'scale']:o.keyframe_insert(data_path=field,frame=f,group='530 accepted grasp and pole assembly')
        if not continuous:
            carrier.matrix_world=r['F']@r['carrier_matrix']
            for prop in ['location','rotation_quaternion','scale']:carrier.keyframe_insert(data_path=prop,frame=f,group='530 coherent hand carrier')
        # The carrier already belongs to the donor. Its posed local vertices are
        # solved below using the actual inherited matrix, without rekeying it.

        mask.default_value=body.matrix_world.inverted()@r['F']@r['mask'];mask.keyframe_insert(data_path='default_value',frame=f)
        bpy.context.view_layer.update();pre=old.prejoin_index521(bpy,body)
        if (pre['topology'],pre['uv'])!=(r['body_pre']['topology'],r['body_pre']['uv']):raise ValueError('HOIST530_PREJOIN_IDENTITY')
        bw=np.array([r['F']@Vector(p) for p in r['bridge']]);delta=pre['points'][r['mates']]-bw[prox];corrected=bw+(1-r['weight'][:,None])*delta[r['nearest']];hw=np.array([r['F']@Vector(p) for p in r['hand']]);expected[f]=hw
        values={hand.name:np.array([hand.matrix_world.inverted()@Vector(p) for p in hw]),bridge.name:np.array([bridge.matrix_world.inverted()@Vector(p) for p in corrected]),carrier.name:np.array([carrier.matrix_world.inverted()@Vector(p) for p in np.vstack([hw,corrected[keep]])])}
        for o in [hand,bridge,carrier]:
            if not o.data.shape_keys:raise ValueError('HOIST530_EXPECTED_SOURCE_KEYS')
            for name in original_keys[o.name]:
                k=o.data.shape_keys.key_blocks[name]
                for t in ([f] if continuous else [f-1,f,f+1]):
                    k.value=0. if t==f else states[t]['key_values'][o.name][name];k.keyframe_insert(data_path='value',frame=t)
            k=o.shape_key_add(name=f'530 diagnostic pose {f}');k.data.foreach_set('co',values[o.name].ravel())
            for t,value in [(251,0),(f-1,0),(f,1),(f+1,0),(392,0)]:k.value=value;k.keyframe_insert(data_path='value',frame=t)
        drop.synchronize(bpy,body,bridge)
        S,E,W=[rig.matrix_world@rig.pose.bones[n].head for n in ['upperarm01.L','lowerarm01.L','wrist.L']];v1=S-E;v2=W-E
        pose_error=max(float(np.max(abs(np.asarray(rig.matrix_world@rig.pose.bones[n].matrix)-np.asarray(states[f]['rig_world']@wanted[f][n])))) for n in changed)
        shaft_error=float(np.max(abs(np.asarray(shaft.matrix_world)-np.asarray(r['F']@r['shaft_matrix']))))
        pose_rows.append(dict(pose_matrix_error=pose_error,shaft_matrix_error=shaft_error,frame=f,reference_family_frame=r['reference_frame'],upper_rotation_deg=r['upper_rotation_deg'],elbow_interior_deg=float(np.degrees(v1.angle(v2))),shoulder=list(S),elbow=list(E),wrist=list(W),head=list(rig.matrix_world@rig.pose.bones['head'].head)))
    if continuous:
        # Preserve original evaluated integer-frame state outside the authored
        # interval in its original channel representation, without decomposing
        # old world matrices or reviving the unqualified tail as part of this clip.
        for f in range(252,392):
            if f in frames:continue
            scene.frame_set(f)
            for n in changed:restore_channels(rig.pose.bones[n],states[f]['bone_channels'][n],f)
            for o in carried:
                if o!=bridge:restore_channels(o,states[f]['object_channels'][o.name],f)
            mask.default_value=states[f]['mask_value'];mask.keyframe_insert(data_path='default_value',frame=f)
            for o in [hand,bridge,carrier]:
                for name in original_keys[o.name]:k=o.data.shape_keys.key_blocks[name];k.value=states[f]['key_values'][o.name][name];k.keyframe_insert(data_path='value',frame=f)
    guards=[]
    for f in range(252,392):
        if continuous and f%16==0:print('HOIST530_GUARD',f,flush=True)
        scene.frame_set(f);drop.synchronize(bpy,body,bridge);s=states[f];nonarm=max(float(np.max(abs(np.asarray(rig.matrix_world@rig.pose.bones[n].matrix)-np.asarray(m)))) for n,m in s['bones'].items() if n not in changed);hand_world=pts(hand)
        if f in frames:
            expected_hand_error=float(np.linalg.norm(hand_world-expected[f],axis=1).max());surface=pts(body);tree=KDTree(len(surface))
            for i,p in enumerate(surface):tree.insert(Vector(p),i)
            tree.balance();enclosure=max(tree.find(Vector(p))[2] for p in hand_world)
        else:expected_hand_error=0.;enclosure=0.
        outside_arm=max(float(np.max(abs(np.asarray(rig.matrix_world@rig.pose.bones[n].matrix)-np.asarray(m)))) for n,m in s['bones'].items() if n in changed) if f not in frames else 0.
        actual_anchor=pts(collar).mean(0);S=rig.matrix_world@rig.pose.bones[ARM530[0]].head;P=rig.matrix_world@rig.pose.bones[parent].matrix;normalized=P.to_3x3().inverted()@(Vector(actual_anchor)-S)
        outside_shape=all(o.data.shape_keys.key_blocks[n].value==s['key_values'][o.name][n] for o in [hand,bridge,carrier] for n in original_keys[o.name]) if f not in frames else True
        carrier_bound=max(((carrier.matrix_world@v)-(s['carrier_world']@v)).length for v in s['carrier_bounds']) if f not in frames else 0.
        mask_error=max(abs(float(x)-float(y)) for x,y in zip(mask.default_value,s['mask_value'])) if f not in frames else 0.
        outside_objects=max(float(np.max(abs(np.asarray(bpy.data.objects[n].matrix_world)-np.asarray(m)))) for n,m in s['objects'].items()) if f not in frames else 0.
        guards.append(dict(frame=f,outside_object_matrix_error=outside_objects,outside_source_shape_values_unchanged=outside_shape,outside_carrier_affine_bound_m=carrier_bound,outside_mask_error=mask_error,outside_authored_arm_matrix_error=outside_arm,actual_grip_anchor=list(actual_anchor),body_relative_grip_anchor=list(normalized),nonarm_matrix_error=nonarm,horse_unchanged=hs()==s['horse'],source_hand_unchanged_outside_poses=hashlib.sha256(hand_world.tobytes()).hexdigest()==s['hand'] if f not in frames else None,hand_expected_error_m=expected_hand_error,enclosure_error_m=enclosure))
    raw_ok=all(geom[o.name]==(raw(o),drop.source_surface_hash(o)) for o in [body,hand,bridge,carrier]);ok=raw_ok and all(x['pose_matrix_error']<2e-5 and x['shaft_matrix_error']<2e-5 for x in pose_rows) and all((not continuous or (x['outside_authored_arm_matrix_error']<1e-6 and x['outside_object_matrix_error']<1e-6 and x['outside_source_shape_values_unchanged'] and x['outside_carrier_affine_bound_m']<2e-5 and x['outside_mask_error']<1e-6)) and x['nonarm_matrix_error']<1e-6 and x['horse_unchanged'] and x['hand_expected_error_m']<2e-5 and x['enclosure_error_m']<4e-5 and (x['source_hand_unchanged_outside_poses'] is not False) for x in guards)
    scene.frame_set(330);bpy.context.view_layer.update();after_owners=owner_capture()
    for name,v in [('before-owners530.json',before_owners),('after-owners530.json',after_owners)]: (out/name).write_text(json.dumps(v,indent=2)+'\n')
    prop_inventory=[dict(name=o.name,type=o.type,parent=o.parent.name if o.parent else None,parent_bone=o.parent_bone,hidden=o.hide_render,world=np.asarray(o.matrix_world).tolist(),modifiers=[dict(name=m.name,type=m.type) for m in o.modifiers]) for o in bpy.data.objects if any(t in o.name.lower() for t in ['spear','pennant','pole tie','leader standard'])]
    report=dict(prop_inventory=prop_inventory,source_wrist_corrective=corrective,corrective_frames=[301,276,286] if corrective else [],method='endpoint_hinge' if arc else 'reverse_family',source=ctx['source'],guard_status='PASS' if ok else 'FAIL',known_failures=[] if ok else ['Source, grasp interface or frozen-domain guard failed.'],poses=list(frames),pose_rows=pose_rows,rows=guards,raw_geometry_surfaces_unchanged=raw_ok,changed_bones=sorted(changed),artistic_acceptance=False,continuous_motion=continuous,original_scene_range=original_scene_range,declared_motion_clip=[276,376] if continuous else None,scope='Three diagnostic poses only. Source624drop/head/grip shape and horse protected; no between-pose motion or final flag/cache qualification.')
    (out/'hoist530.json').write_text(json.dumps(report,indent=2)+'\n')
    rig['hoist530_diagnostic']=SOURCE530
    if continuous:
        if 'hoist530_pose_only' in rig:del rig['hoist530_pose_only']
        rig['hoist530_motion_window']=[276,376];scene.frame_start=276;scene.frame_end=376
        report['scope']='Bounded24fps hoist performance clip276..376only, with accepted entry and one second after352recovery. Source poses outside authored302..376are preserved at checked integer frames; they are not a qualified continuation of this clip. All consumers must honor the declared clip range. No Director AV, flag/cache or whole character/production acceptance.'
        (out/'hoist530.json').write_text(json.dumps(report,indent=2)+'\n')
    else:rig['hoist530_pose_only']='301,314,330,348'
    if not ok:raise ValueError('HOIST530_POSE_PRESERVATION')
    return dict(report='hoist530.json',diagnostic_only=True)
