"""Exact634-pole cloth rebake; preserve the spearhead and complete actor.

No arm, grasp, horse, source mesh or production-camera authoring.
"""
import hashlib,json
import numpy as np

SOURCE='1b32cdb0ac68d94da9b81a8c6566b0a9d5a72debfa75159e8f0d0b84d9a90007'
FRAMES=tuple(range(252,392))
SURFACE_FRAMES={276,301,310,317,323,330,337,348,352,367,376}

def validate_source(sha,rig,scene_range):
    if sha!=SOURCE:raise ValueError('FLAG530_EXACT_SOURCE')
    if list(rig.get('hoist530_motion_window',[]))!=[276,376] or list(scene_range)!=[276,376]:raise ValueError('FLAG530_CLIP')

def run(bpy,out,loader):
    from mathutils import Vector
    scene=loader('nihang_support').select_production_scene(bpy)
    fail=loader('nihang_spear436').failure_tools();ctx=fail.native_context(out,__file__)
    rig=bpy.data.objects['MF coherent Nihang rig'];horse=bpy.data.objects['horse.rig']
    validate_source(ctx['source']['sha256'],rig,[scene.frame_start,scene.frame_end])
    pole=bpy.data.objects['LEADER spear world contact owner'];point=bpy.data.objects['leader spear point']
    body=bpy.data.objects['MF coherent Nihang body'];bridge=bpy.data.objects['504 static wrist bridge input']
    names=['MF coherent Nihang body','502 UNBOUND static fist target','504 static wrist bridge input','524 coherent spear hand and wrist carrier']
    actors=[bpy.data.objects[n] for n in names];drop=loader('nihang_drop524')
    def digest(v):return hashlib.sha256(np.asarray(v,dtype='<f8').tobytes()).hexdigest()
    def armature(ob):return digest([ob.matrix_world[:]]+[p.matrix[:] for p in ob.pose.bones])
    def evaluated(ob):
        ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
        try:return digest([list(ev.matrix_world@v.co) for v in me.vertices])
        finally:ev.to_mesh_clear()
    def raw():return {o.name:dict(mesh=digest([v.co[:] for v in o.data.vertices]),surface=drop.source_surface_hash(o)) for o in actors}
    raw_before=raw();point_geometry=digest([v.co[:] for v in point.data.vertices]);point_surface=drop.source_surface_hash(point);before={};mats=[]
    for f in range(230,377):
        scene.frame_set(max(252,f));bpy.context.view_layer.update();mats.append(np.asarray(pole.matrix_world).tolist())
    current=hashlib.sha256(np.asarray(mats,dtype='<f8').tobytes()).hexdigest()
    for f in FRAMES:
        scene.frame_set(f);drop.synchronize(bpy,body,bridge)
        before[f]=dict(actor=armature(rig),horse=armature(horse),pole=digest(pole.matrix_world),point=digest(point.matrix_world),objects={o.name:digest(o.matrix_world) for o in actors},shape_values={o.name:{k.name:float(k.value) for k in o.data.shape_keys.key_blocks} for o in actors if o.data.shape_keys},mask=list(body.modifiers['504 static welded wrist'].node_group.nodes['Vector Math'].inputs[1].default_value),surfaces={o.name:evaluated(o) for o in actors} if f in SURFACE_FRAMES else {})
    text=bpy.data.texts.get('MF363 cloth provenance DATA.json');flag=bpy.data.objects.get('MF363 physically solved tied pennant')
    if not text or not flag or flag.parent!=pole:raise ValueError('FLAG530_STALE_SOURCE_REQUIRED')
    old=json.loads(text.as_string())
    if old.get('pole_matrix_sha256')==current:raise ValueError('FLAG530_INPUT_NOT_CHANGED')
    ties=loader('nihang_flag457').tie_names([dict(name=o.name,type=o.type,parent=o.parent.name if o.parent else None) for o in scene.objects if o.name.startswith('363 pole tie ')])
    removed=[flag.name,*ties]
    for name in removed:bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
    text.name='MF530 retained stale cloth provenance DATA.json';scene['flag363']=0
    result=loader('nihang_flag363').run(bpy,out,final_frame=376)
    provenance=json.loads(bpy.data.texts['MF363 cloth provenance DATA.json'].as_string())
    rows=[]
    for f in FRAMES:
        scene.frame_set(f);drop.synchronize(bpy,body,bridge);old_state=before[f]
        shape_values={o.name:{k.name:float(k.value) for k in o.data.shape_keys.key_blocks} for o in actors if o.data.shape_keys}
        row=dict(frame=f,actor_unchanged=armature(rig)==old_state['actor'],horse_unchanged=armature(horse)==old_state['horse'],pole_unchanged=digest(pole.matrix_world)==old_state['pole'],point_transform_unchanged=digest(point.matrix_world)==old_state['point'],object_transforms_unchanged=all(digest(o.matrix_world)==old_state['objects'][o.name] for o in actors),shape_values_unchanged=shape_values==old_state['shape_values'],mask_unchanged=list(body.modifiers['504 static welded wrist'].node_group.nodes['Vector Math'].inputs[1].default_value)==old_state['mask'],sampled_surfaces_unchanged=all(evaluated(o)==old_state['surfaces'][o.name] for o in actors) if old_state['surfaces'] else None)
        rows.append(row)
    point_geometry_unchanged=point_geometry==digest([v.co[:] for v in point.data.vertices])
    preserved=raw_before==raw() and point_geometry_unchanged and point_surface==drop.source_surface_hash(point) and all(all(v is not False for k,v in r.items() if k!='frame') for r in rows)
    cache_ok=provenance['pole_matrix_sha256']==current and provenance['frames']==[230,376] and provenance['input_source_frames']==[252,376]
    report=dict(source=ctx['source'],guard_status='PASS' if preserved and cache_ok else 'FAIL',rows=rows,raw_before=raw_before,raw_after=raw(),point_geometry_unchanged=point_geometry_unchanged,old_provenance=old,new_provenance=provenance,removed_stale_objects=removed,maximum_pin_error=max(r['pin_error'] for r in result['records']),maximum_edge_stretch=max(r['maximum_edge_stretch'] for r in result['records']),artistic_acceptance=False,scope='Current634pole Blender CLOTH230..376with original363limits; source spearhead shape/material/transform unchanged.140frame actor/horse/hand/pole/shape/mask guards and11actual evaluated actor surface controls. No Director motion or production acceptance.')
    (out/'flag530.json').write_text(json.dumps(report,indent=2)+'\n')
    if not preserved or not cache_ok:raise ValueError('FLAG530_PRESERVATION')
    scene.frame_set(330);bpy.context.view_layer.update();rig['flag530_current_pole']=current
    return dict(report='flag530.json')
