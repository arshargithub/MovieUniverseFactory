"""Static wrist-rim matching only; original mesh coordinates and fist preserved."""
import numpy as np

def band_weights(points,wrist,axis,full_until,excluded):
    p=np.asarray(points,float);w=np.asarray(wrist,float);n=np.asarray(axis,float);n=n/np.linalg.norm(n)
    if p.ndim!=2 or p.shape[1]!=3 or not -.01<=full_until<=.06:raise ValueError('GRIP503_JOIN_BAND')
    d=p-w;z=d@n;r=np.linalg.norm(d-z[:,None]*n,axis=1)
    t=np.clip((z-full_until)/.025,0,1);weight=1-3*t*t+2*t*t*t
    weight[(z<-.02)|(r>.055)|(np.linalg.norm(d,axis=1)>.1)]=0
    weight[weight<1e-12]=0
    weight[np.asarray(excluded,int)]=0
    return weight

def join(bpy,body,hand,wrist,axis,posed_base,excluded,out):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    import hashlib,json
    w=np.asarray(wrist,float);n=np.asarray(axis,float);n/=np.linalg.norm(n)
    original=np.array([v.co[:] for v in body.data.vertices]);fist=np.array([v.co[:] for v in hand.data.vertices])
    def sample():
        dg=bpy.context.evaluated_depsgraph_get();ob=body.evaluated_get(dg);m=ob.to_mesh(preserve_all_data_layers=True,depsgraph=dg)
        try:
            p=np.array([ob.matrix_world@v.co for v in m.vertices]);counts=np.zeros(len(m.edges),int);ix=np.empty(len(m.loops),int);m.loops.foreach_get('edge_index',ix);np.add.at(counts,ix,1)
            pairs=np.array([e.vertices[:] for e in m.edges]);rim=np.unique(pairs[counts==1]);d=p[rim]-w;z=d@n;r=np.linalg.norm(d-z[:,None]*n,axis=1)
            rim=rim[(z>-.015)&(z<.06)&(r<.05)&(np.linalg.norm(d,axis=1)<.09)]
            return p,rim
        finally:ob.to_mesh_clear()
    before,rim=sample()
    if not 4<=len(rim)<=300:raise ValueError('GRIP503_JOIN_RIM '+str(len(rim)))
    tree=BVHTree.FromPolygons([hand.matrix_world@v.co for v in hand.data.vertices],[p.vertices[:] for p in hand.data.polygons])
    distances=lambda p:[tree.find_nearest(Vector(v))[3] for v in p]
    before_gap=distances(before[rim]);full=float(np.max((before[rim]-w)@n))+.008
    weights=band_weights(posed_base,w,n,full,excluded)
    if not 4<=np.count_nonzero(weights)<=2000:raise ValueError('GRIP503_JOIN_SUPPORT')
    group=body.vertex_groups.new(name='503 static wrist interface only')
    for i in np.flatnonzero(weights):group.add([int(i)],float(weights[i]),'REPLACE')
    mod=body.modifiers.new('503 static wrist rim to unchanged fist','SHRINKWRAP');mod.target=hand;mod.vertex_group=group.name;mod.wrap_method='NEAREST_SURFACEPOINT';mod.wrap_mode='ON_SURFACE';mod.offset=0
    bpy.context.view_layer.update();after,after_rim=sample()
    if len(before)!=len(after) or not np.array_equal(rim,after_rim):raise ValueError('GRIP503_JOIN_TOPOLOGY')
    delta=np.linalg.norm(after-before,axis=1);frozen=np.linalg.norm(before-w,axis=1)>.1;gap=distances(after[rim]);fist_error=float(np.max(np.abs(np.array([v.co[:] for v in hand.data.vertices])-fist)));base_error=float(np.max(np.abs(np.array([v.co[:] for v in body.data.vertices])-original)))
    report=dict(frame=276,rim_vertices=len(rim),rim_before_world=before[rim].tolist(),rim_after_world=after[rim].tolist(),maximum_gap_before_m=float(max(before_gap)),maximum_gap_after_m=float(max(gap)),full_weight_until_m=full,weighted_base_vertices=int(np.count_nonzero(weights)),maximum_surface_movement_m=float(max(delta)),outside_support_movement_m=float(max(delta[frozen])),fist_vertex_error=fist_error,original_body_coordinate_error=base_error,unbound=True,scope='Static modifier-only forearm rim match. No original vertex/rig/fist changes, motion or art qualification.')
    (out/'join503.json').write_text(json.dumps(report,indent=2)+'\n')
    if max(gap)>.0003 or max(delta)>.045 or max(delta[frozen])>1e-5 or fist_error or base_error:raise ValueError('GRIP503_JOIN_PROTECTION '+str((max(gap),max(delta),max(delta[frozen]),fist_error,base_error)))
    # Geometry is already closed and guarded. Reconcile only its surface data
    # across the same finite forearm band; source fist/material stay untouched.
    transfer=body.modifiers.new('503 wrist skin continuity','DATA_TRANSFER')
    transfer.object=hand;transfer.use_object_transform=True;transfer.vertex_group=group.name
    transfer.use_loop_data=True;transfer.data_types_loops={'UV','CUSTOM_NORMAL'}
    expected='502 featureless pigment only'
    if expected not in hand.data.uv_layers or not body.data.uv_layers.active:raise ValueError('GRIP503_UV_ROLE_MISSING')
    uv_before=dict(active=hand.data.uv_layers.active.name if hand.data.uv_layers.active else None,render=[u.name for u in hand.data.uv_layers if u.active_render])
    hand.data.uv_layers.active_index=list(hand.data.uv_layers.keys()).index(expected)
    hand.data.uv_layers[expected].active_render=True
    transfer.loop_mapping='POLYINTERP_NEAREST';transfer.layers_uv_select_src=expected;transfer.layers_uv_select_dst=body.data.uv_layers.active.name
    report['uv_roles']=dict(before=uv_before,source=expected,destination=body.data.uv_layers.active.name,render_after=[u.name for u in hand.data.uv_layers if u.active_render],scope='Previous wrong render-layer use is only a hypothesis until this actual report exists.')
    transfer.mix_mode='REPLACE';transfer.mix_factor=1.
    bpy.context.view_layer.update();finished,finished_rim=sample()
    if not np.array_equal(rim,finished_rim) or np.max(np.abs(finished-after))>1e-6:raise ValueError('GRIP503_SURFACE_CHANGED_GEOMETRY')
    report['surface_transfer']=dict(types=['UV','CUSTOM_NORMAL'],same_vertex_group=group.name,source=hand.name,source_material_unchanged=True,geometry_error=float(np.max(np.abs(finished-after))),scope='Appearance only in existing support band; actual images required, no artistic acceptance.')
    (out/'join503.json').write_text(json.dumps(report,indent=2)+'\n')
    return report
