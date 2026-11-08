"""Exact611 attachment-only boundary derivative; no pose or horse edits."""
import hashlib,json
import numpy as np
SOURCE='3b2f9ef3ab4df96bcb99c0cf3b426f535da5c7ea885abe27f5143f51e647a317'


def run(bpy,out,loader,entry=False,exit=False):
    from mathutils import Matrix,Vector
    from mathutils.kdtree import KDTree
    ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
    if ctx['source']['sha256']!=SOURCE:raise ValueError('OWNERSHIP528_EXACT_SOURCE')
    scene=loader('nihang_support').select_production_scene(bpy)
    rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig']
    body=bpy.data.objects['MF coherent Nihang body'];hand=bpy.data.objects['502 UNBOUND static fist target']
    bridge=bpy.data.objects['504 static wrist bridge input'];carrier=bpy.data.objects['524 coherent spear hand and wrist carrier']
    old=loader('nihang_connection519');drop=loader('nihang_drop524');frames=list(range(252,392 if exit else 325))
    props=[bpy.data.objects[n] for n in [hand.name,bridge.name,'LEADER spear world contact owner','502 static local wood grip collar']]
    reins=[o for o in bpy.data.objects if o.name.startswith('leader supported rein292')]
    heads=[o for o in bpy.data.objects if o.parent==rig and o.name.startswith(('pupil.','iris.','eyeball.','brow.','MF Nihang ','MF347 integrated beard'))]
    if not {'pupil.L','pupil.R','eyeball.L','eyeball.R'}<=set(o.name for o in heads):raise ValueError('OWNERSHIP528_HEAD_OWNERS')
    def points(ob):
        ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
        try:return np.asarray([ev.matrix_world@v.co for v in me.vertices],float)
        finally:ev.to_mesh_clear()
    def hs():return hashlib.sha256(np.asarray([horse.matrix_world[:]]+[p.matrix[:] for p in horse.pose.bones],dtype='<f8').tobytes()).hexdigest()
    def rigsig():return np.asarray([rig.matrix_world[:]]+[p.matrix[:] for p in rig.pose.bones],float)
    states={};V=np.asarray([v.co[:] for v in hand.data.vertices],float)
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update()
        states[f]=dict(wrist=rig.matrix_world@rig.pose.bones['wrist.L'].matrix,head=rig.matrix_world@rig.pose.bones['head'].matrix,
                       objects={o.name:o.matrix_world.copy() for o in props+heads},hand=points(hand),bridge=points(bridge),
                       rig=rigsig(),horse=hs(),right_wrist=rig.matrix_world@rig.pose.bones['wrist.R'].matrix,
                       reins={o.name:[np.asarray([o.matrix_world@Vector(p.co[:3]) for p in spline.points]) for spline in o.data.splines] for o in reins})
    edges=np.asarray([e.vertices[:] for e in bridge.data.edges],int);count=np.zeros(len(edges),int)
    np.add.at(count,np.asarray([l.edge_index for l in bridge.data.loops],int),1)
    parts=drop.boundary_components(edges[count==1]);prox=np.asarray(next(x['indices'] for x in parts if len(x['indices'])==48),int)
    dist=np.asarray(next(x['indices'] for x in parts if len(x['indices'])==501),int)
    keep=np.asarray([i for i in range(len(bridge.data.vertices)) if i not in set(dist)],int)
    endpoint={}
    mask=body.modifiers['504 static welded wrist'].node_group.nodes['Vector Math'].inputs[1]
    for f in [276,301]:
        scene.frame_set(f);bpy.context.view_layer.update();pre=old.prejoin_index521(bpy,body);bw=states[f]['bridge'];tree=KDTree(len(pre['points']))
        for i,p in enumerate(pre['points']):tree.insert(Vector(p),i)
        tree.balance();mates=np.asarray([tree.find(Vector(p))[1] for p in bw[prox]],int)
        if max(tree.find(Vector(p))[2] for p in bw[prox])>3e-5:raise ValueError('OWNERSHIP528_SOURCE_RIM')
        weight=drop.bridge_weights(bw,edges,prox,dist)
        nearest=np.argmin(np.linalg.norm(bw[:,None,:]-bw[prox][None,:,:],axis=2),axis=1)
        endpoint[f]=dict(pre=pre,mates=mates,weight=weight,nearest=nearest,mask=body.matrix_world@Vector(mask.default_value))
    pose_bridge={}
    if entry:pose_bridge['entry']=loader('wrist528_continuity').entry(bpy,scene,rig,loader)
    if exit:pose_bridge['exit']=loader('wrist528_continuity').exit(bpy,scene,rig,loader)
    if pose_bridge:
        for f in frames:
            scene.frame_set(f);bpy.context.view_layer.update();states[f]['source_rig']=states[f]['rig']
            states[f]['rig']=rigsig();states[f]['wrist']=rig.matrix_world@rig.pose.bones['wrist.L'].matrix
            states[f]['head']=rig.matrix_world@rig.pose.bones['head'].matrix
    newkeys={name:{} for name in ['hand','bridge','carrier']};expected={};rows=[]
    for f in frames:
        scene.frame_set(f);bpy.context.view_layer.update()
        if 276<=f<=301 and not (exit and f==301):
            expected[f]=states[f]['hand'];continue
        edge=276 if f<276 else 301;s=states[edge];e=endpoint[edge]
        D=Matrix.Identity(4) if f==301 else states[f]['wrist']@s['wrist'].inverted();H=states[f]['head']@s['head'].inverted()
        for ob in props+heads:
            ob.rotation_mode='QUATERNION';ob.matrix_world=(H if ob in heads else D)@s['objects'][ob.name]
            for channel in ['location','rotation_quaternion','scale']:ob.keyframe_insert(data_path=channel,frame=f,group='528 coherent boundary ownership')
        if (entry and f<276) or (exit and 301<f<=324):
            R=(rig.matrix_world@rig.pose.bones['wrist.R'].matrix)@states[f]['right_wrist'].inverted()
            for ob in reins:
                for spline,world in zip(ob.data.splines,states[f]['reins'][ob.name]):
                    wrist=states[f]['right_wrist'].translation
                    end=0 if (Vector(world[0])-wrist).length<(Vector(world[-1])-wrist).length else len(world)-1
                    weights=np.linspace(0,1,len(world));weights=weights[::-1] if end==0 else weights
                    for point,p,w in zip(spline.points,world,weights):
                        p=Vector(p);q=ob.matrix_world.inverted()@(p+(R@p-p)*float(w*w));point.co=(*q,1);point.keyframe_insert(data_path='co',frame=f)
        mask.default_value=body.matrix_world.inverted()@D@e['mask'];mask.keyframe_insert(data_path='default_value',frame=f)
        bpy.context.view_layer.update();pre=old.prejoin_index521(bpy,body)
        if pre['topology']!=e['pre']['topology'] or pre['uv']!=e['pre']['uv']:raise ValueError('OWNERSHIP528_PREJOIN_IDENTITY')
        bw=np.asarray([D@Vector(p) for p in s['bridge']]);delta=pre['points'][e['mates']]-bw[prox]
        corrected=bw+(1-e['weight'][:,None])*delta[e['nearest']]
        expected[f]=np.asarray([D@Vector(p) for p in s['hand']])
        hw=(np.asarray([v.co[:] for v in hand.data.shape_keys.key_blocks['528 heel 301'].data]) if f==301 else np.asarray([hand.matrix_world.inverted()@Vector(p) for p in expected[f]]))
        values={'hand':hw,'bridge':np.asarray([bridge.matrix_world.inverted()@Vector(p) for p in corrected]),
                'carrier':np.vstack([hw,np.asarray([hand.matrix_world.inverted()@Vector(p) for p in corrected[keep]])])}
        for name,ob in [('hand',hand),('bridge',bridge),('carrier',carrier)]:
            prefix={'hand':'528 heel ','bridge':'527 connector ','carrier':'527 coherent connector '}[name]
            k=ob.data.shape_keys.key_blocks[prefix+'301'] if f==301 else ob.shape_key_add(name=f'528 boundary {f}')
            k.data.foreach_set('co',values[name].ravel());newkeys[name][f]=k
    # Preserve all26 existing in-window keys and set an explicit one-hot clock
    # across real surrounding frames; no endpoint holds or manufactured motion.
    for name,ob,prefix in [('hand',hand,'528 heel '),('bridge',bridge,'527 connector '),('carrier',carrier,'527 coherent connector ')]:
        keys={f:(ob.data.shape_keys.key_blocks[prefix+str(f)] if 276<=f<=301 else newkeys[name][f]) for f in frames}
        for f,k in keys.items():
            for t,value in [(251,0),(f-1,0),(f,1),(f+1,0),(frames[-1]+1,0)]:
                k.value=value;k.keyframe_insert(data_path='value',frame=t)
    for f in frames:
        scene.frame_set(f);drop.synchronize(bpy,body,bridge);h=points(hand);surface=points(body);tree=KDTree(len(surface))
        for i,p in enumerate(surface):tree.insert(Vector(p),i)
        tree.balance();enclosure=max(tree.find(Vector(p))[2] for p in h)
        rows.append(dict(frame=f,hand_expected_error_m=float(np.linalg.norm(h-expected[f],axis=1).max()),
                         enclosure_error_m=enclosure,rig_matrix_error=float(np.max(abs(rigsig()-states[f]['rig']))),horse_unchanged=hs()==states[f]['horse']))
    ok=(np.array_equal(V,np.asarray([v.co[:] for v in hand.data.vertices],float)) and
        max(r['hand_expected_error_m'] for r in rows)<2e-5 and max(r['enclosure_error_m'] for r in rows)<4e-5 and
        max(r['rig_matrix_error'] for r in rows)==0 and all(r['horse_unchanged'] for r in rows))
    working_error=max(float(np.max(abs(states[f]['rig']-states[f].get('source_rig',states[f]['rig'])))) for f in range(276,301 if exit else 302))
    ok=ok and working_error==0
    report=dict(source=ctx['source'],frames=frames,rows=rows,guard_status='PASS' if ok else 'FAIL',pose_bridge=pose_bridge,working_window_pose_error=working_error,
                known_failures=[] if ok else ['Attachment preservation/enclosure failed.'],head_owners=[o.name for o in heads],
                raw_hand_unchanged=bool(np.array_equal(V,np.asarray([v.co[:] for v in hand.data.vertices],float))),artistic_acceptance=False,
                scope=('Entry/exit pose bridges,301arm roll, coherent attachments252..391.276..300working poses,276..301clasp and horse frozen; later hoist/flag performance unqualified.' if exit else ('Entry252..275local-channel bridge and coherent attachments;276..301working poses/hand and horse frozen. Exit remains unqualified.' if entry else 'Attachment-only252..324, exact276..301hand and all rig/horse poses. Temporal pose jumps remain unqualified.')))
    (out/'ownership528.json').write_text(json.dumps(report,indent=2)+'\n')
    if not ok:raise ValueError('OWNERSHIP528_PRESERVATION')
    scene.frame_set(296);bpy.context.view_layer.update();return dict(report='ownership528.json',diagnostic_only=True)
