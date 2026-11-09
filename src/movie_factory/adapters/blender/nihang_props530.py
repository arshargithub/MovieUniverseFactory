"""Exact-source, read-only spear assembly inspection."""
import hashlib, json
import numpy as np

SOURCE='1b32cdb0ac68d94da9b81a8c6566b0a9d5a72debfa75159e8f0d0b84d9a90007'

def source_contract(sha,rig,scene_range):
    if sha!=SOURCE:raise ValueError('PROPS530_EXACT_MOTION_SOURCE')
    if list(rig.get('hoist530_motion_window',[]))!=[276,376] or list(scene_range)!=[276,376]:raise ValueError('PROPS530_CLIP')

def inspect(bpy,out,loader):
    from mathutils import Vector
    ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
    scene=loader('nihang_support').select_production_scene(bpy)
    source_contract(ctx['source']['sha256'],bpy.data.objects['MF coherent Nihang rig'],[scene.frame_start,scene.frame_end])
    original=scene.frame_current;pole=bpy.data.objects['LEADER spear world contact owner']
    names=['leader spear shaft','leader spear point','363 pole tie 0','363 pole tie 1','363 pole tie 2','MF363 physically solved tied pennant']
    def raw_geometry():
        records={}
        for name in names:
            ob=bpy.data.objects[name]
            if ob.type=='MESH':data=dict(vertices=[list(v.co) for v in ob.data.vertices],polygons=[list(v.vertices) for v in ob.data.polygons])
            elif ob.type=='CURVE':data=dict(splines=[dict(type=s.type,points=[list(p.co) for p in s.points],bezier=[list(p.co) for p in s.bezier_points]) for s in ob.data.splines])
            else:raise ValueError('PROPS530_UNEXPECTED_TYPE:'+name)
            records[name]=hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()
        return records
    before=raw_geometry();rows=[]
    try:
        for f in [252,276,301,310,317,323,330,337,348,352,367,376,391]:
            scene.frame_set(f);bpy.context.view_layer.update();inverse=pole.matrix_world.inverted();objects=[]
            for name in names:
                ob=bpy.data.objects[name];ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
                try:co=np.asarray([inverse@(ev.matrix_world@v.co) for v in me.vertices],float)
                finally:ev.to_mesh_clear()
                objects.append(dict(name=name,type=ob.type,parent=ob.parent.name if ob.parent else None,rotation_mode=ob.rotation_mode,hidden_render=ob.hide_render,hidden_viewport=ob.hide_viewport,hidden_get=ob.hide_get(),matrix=np.asarray(ob.matrix_world).tolist(),basis=np.asarray(ob.matrix_basis).tolist(),parent_inverse=np.asarray(ob.matrix_parent_inverse).tolist(),pole_local_bounds=[co.min(0).tolist(),co.max(0).tolist()],pole_local_centroid=co.mean(0).tolist(),vertex_count=len(co),surface_hash=hashlib.sha256(co.tobytes()).hexdigest(),constraints=[dict(name=c.name,type=c.type,mute=c.mute) for c in ob.constraints],driver_paths=[d.data_path for d in ob.animation_data.drivers] if ob.animation_data else []))
            rows.append(dict(frame=f,pole=np.asarray(pole.matrix_world).tolist(),objects=objects))
    finally:scene.frame_set(original);bpy.context.view_layer.update()
    after=raw_geometry()
    if before!=after:raise ValueError('PROPS530_INSPECTION_RAW_MUTATION')
    report=dict(source=ctx['source'],rows=rows,raw_before=before,raw_after=after,raw_unchanged=True,artistic_acceptance=False,scope='Read-only actual evaluated spearhead/shaft/tie/cloth ownership in pole frame. No pose, visibility, mesh, material or cache changes.')
    (out/'props530.json').write_text(json.dumps(report,indent=2)+'\n')
    return dict(report='props530.json')
