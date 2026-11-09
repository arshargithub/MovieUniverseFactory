"""Read actual330owners on exact accepted-before and retained-flag natives."""
import hashlib,json
import numpy as np
SOURCES={'18d2736df0427fc54658125c531a198fe5476c103e29dc6b3ff1039157504eb0','d1129db05ea6dec12712fa39472e08fabc85acf56c1c32845796f83721a8209a'}

def source_allowed(sha,frame):
    if sha not in SOURCES or frame!=330:raise ValueError('OWNERS530_EXACT_SOURCE_FRAME')

def run(bpy,out,loader):
    scene=loader('nihang_support').select_production_scene(bpy)
    ctx=loader('nihang_spear436').failure_tools().native_context(out,__file__)
    source_allowed(ctx['source']['sha256'],scene.frame_current)
    drop=loader('nihang_drop524');body=bpy.data.objects['MF coherent Nihang body'];bridge=bpy.data.objects['504 static wrist bridge input']
    def frozen():
        h=hashlib.sha256()
        for name in ['MF coherent Nihang rig','horse.rig','MF coherent Nihang body','502 UNBOUND static fist target','504 static wrist bridge input','524 coherent spear hand and wrist carrier','leader spear point','MF363 physically solved tied pennant']:
            ob=bpy.data.objects[name];h.update(np.asarray(ob.matrix_world,dtype='<f8').tobytes())
            if ob.type=='ARMATURE':h.update(np.asarray([p.matrix[:] for p in ob.pose.bones],dtype='<f8').tobytes())
            if ob.type=='MESH':
                h.update(np.asarray([v.co[:] for v in ob.data.vertices],dtype='<f8').tobytes())
                if ob.data.shape_keys:h.update(np.asarray([k.value for k in ob.data.shape_keys.key_blocks],dtype='<f8').tobytes())
        return h.hexdigest()
    before=frozen()
    drop.synchronize(bpy,body,bridge)
    cap=loader('evidence517').capture(bpy,scene);owners={cap[k]['owner']:cap[k] for k in ['body','hand','wrist_bridge','shaft']}
    for row in owners.values():
        for key in ['projection','inside_camera_samples','first_ray_hit_owners','ray_origins','ray_directions']:row.pop(key,None)
    rig=bpy.data.objects['MF coherent Nihang rig'];owners[body.name]['armature_pose']={n:np.asarray(rig.matrix_world@p.matrix).tolist() for n,p in rig.pose.bones.items()}
    horse=bpy.data.objects['horse.rig'];owners[horse.name]=dict(type='ARMATURE',world=np.asarray(horse.matrix_world).tolist(),bones={p.name:dict(matrix=np.asarray(p.matrix).tolist(),basis=np.asarray(p.matrix_basis).tolist()) for p in horse.pose.bones})
    for name in ['leader spear point','MF363 physically solved tied pennant']:
        ob=bpy.data.objects[name];ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());me=ev.to_mesh()
        try:points=np.asarray([ev.matrix_world@v.co for v in me.vertices],dtype='<f8')
        finally:ev.to_mesh_clear()
        if not len(points) or not np.isfinite(points).all():raise ValueError('OWNERS530_EMPTY_OR_NONFINITE')
        owners[name]=dict(owner=name,type=ob.type,parent=ob.parent.name if ob.parent else None,world=np.asarray(ev.matrix_world).tolist(),hidden=ob.hide_render,vertices=len(points),geometry_sha256=hashlib.sha256(points.tobytes()).hexdigest(),bounds=[points.min(0).tolist(),points.max(0).tolist()],source_surface=drop.source_surface_hash(ob))
    after=frozen()
    if before!=after:raise ValueError('OWNERS530_READ_MUTATION')
    report=dict(source=ctx['source'],frame=330,owners=owners,frozen_before=before,frozen_after=after,source_unchanged=True,scope='Actual source-bound read-only owner/frame capture for before/current change inventory. No pose, mesh, visibility, material or cache authoring and no artistic acceptance.',artistic_acceptance=False)
    (out/'owners530.json').write_text(json.dumps(report,indent=2)+'\n')
    return dict(report='owners530.json')
