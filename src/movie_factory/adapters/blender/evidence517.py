"""Closed source-preserving ownership/readback probe. Never an art successor."""
import hashlib
import json
import math

OWNERS = {
    'body': 'MF coherent Nihang body',
    'hand': '502 UNBOUND static fist target',
    'wrist_bridge': '504 static wrist bridge input',
    'shaft': 'leader spear shaft',
}
BONES = ('upperarm01.L', 'lowerarm01.L', 'wrist.L')
RESTORE_LIMITS = dict(world_metres=1e-5, matrix=1e-6, direction=1e-6, screen_pixels=.01)


def capture(bpy, scene, dense=None):
    import numpy as np
    from bpy_extras.object_utils import world_to_camera_view
    deps = bpy.context.evaluated_depsgraph_get()
    result = {}
    for label, name in OWNERS.items():
        ob = bpy.data.objects.get(name)
        if ob is None: raise ValueError('EVIDENCE517_OWNER_MISSING:' + name)
        ev = ob.evaluated_get(deps)
        row = dict(owner=name, type=ob.type, parent=ob.parent.name if ob.parent else None,
                   world=np.asarray(ev.matrix_world).tolist(), hidden=ob.hide_render)
        if ob.type == 'MESH':
            base=np.asarray([v.co[:] for v in ob.data.vertices],dtype=np.float64)
            topology=np.asarray([loop.vertex_index for loop in ob.data.loops],dtype=np.int64)
            row['source_geometry_sha256']=hashlib.sha256(base.tobytes()+topology.tobytes()).hexdigest()
            mesh = ev.to_mesh(preserve_all_data_layers=True, depsgraph=deps)
            try:
                points = np.asarray([ev.matrix_world @ v.co for v in mesh.vertices], dtype=np.float64)
                if len(points) == 0: raise ValueError('EVIDENCE517_EMPTY_MESH')
                if dense is not None:dense[label]=points.copy()
                ids = np.unique(np.linspace(0, len(points)-1, min(64, len(points)), dtype=int))
                row.update(vertices=len(points), geometry_sha256=hashlib.sha256(points.tobytes()).hexdigest(),
                           bounds=[points.min(0).tolist(), points.max(0).tolist()],
                           sample_indices=ids.tolist(), points=points[ids].tolist())
                from mathutils import Vector
                projected = [world_to_camera_view(scene, scene.camera, Vector(p)) for p in points[ids]]
                row['projection'] = [list(p) for p in projected]
                row['inside_camera_samples'] = sum(0<=p.x<=1 and 0<=p.y<=1 and
                    scene.camera.data.clip_start<=p.z<=scene.camera.data.clip_end for p in projected)
                hits=[]
                origins=[];directions=[]
                for point in points[ids]:
                    if scene.camera.data.type == 'ORTHO':
                        direction=(scene.camera.matrix_world.to_3x3() @ Vector((0,0,-1))).normalized()
                        depth=-(scene.camera.matrix_world.inverted() @ Vector(point)).z
                        origin=Vector(point)-direction*depth
                    elif scene.camera.data.type == 'PERSP':
                        origin=scene.camera.matrix_world.translation
                    else:raise ValueError('EVIDENCE517_CAMERA_UNSUPPORTED')
                    delta=Vector(point)-origin
                    depth=-(scene.camera.matrix_world.inverted() @ Vector(point)).z
                    if depth>scene.camera.data.clip_start:
                        origin=origin+delta*(scene.camera.data.clip_start/depth)
                    delta=Vector(point)-origin; length=delta.length
                    hit,_,_,_,obj,_=scene.ray_cast(deps,origin,delta.normalized(),distance=length+1e-4)
                    hits.append(obj.original.name if hit else None)
                    origins.append(list(origin));directions.append(list(delta.normalized()))
                row['first_ray_hit_owners'] = hits
                row['ray_origins']=origins;row['ray_directions']=directions
            finally: ev.to_mesh_clear()
        result[label] = row
    rig = bpy.data.objects['MF coherent Nihang rig']
    for name in BONES:
        if name not in rig.pose.bones: raise ValueError('EVIDENCE517_BONE_MISSING:'+name)
        b=rig.pose.bones[name]
        result['bone:'+name] = dict(owner=rig.name, bone=name,
            world=np.asarray(rig.matrix_world @ b.matrix).tolist(),
            head=list(rig.matrix_world @ b.head),tail=list(rig.matrix_world @ b.tail))
    camera=scene.camera
    result['_camera']=dict(type=camera.data.type,world=np.asarray(camera.matrix_world).tolist(),
        ortho_scale=camera.data.ortho_scale,lens=camera.data.lens,sensor_fit=camera.data.sensor_fit,
        sensor_width=camera.data.sensor_width,sensor_height=camera.data.sensor_height,
        shift_x=camera.data.shift_x,shift_y=camera.data.shift_y,
        clip_start=camera.data.clip_start,clip_end=camera.data.clip_end,
        width=scene.render.resolution_x,height=scene.render.resolution_y,
        pixel_aspect=[scene.render.pixel_aspect_x,scene.render.pixel_aspect_y])
    return result


def restoration(before, after, dense_before, dense_after):
    """Numerical repeatability only; never a contact/anatomy tolerance."""
    import numpy as np
    checks={}; maxima={}
    expected={k for k,v in before.items() if v.get('type')=='MESH'}
    if set(before)!=set(after) or set(dense_before)!=expected or set(dense_after)!=expected:
        return dict(status='FAIL',reason='Owner set changed.',checks={},maxima={})
    for owner in dense_before:
        a,b=dense_before[owner],dense_after[owner]
        same=a.shape==b.shape and len(a)==before[owner]['vertices'] and bool(np.isfinite(a).all() and np.isfinite(b).all())
        error=float(np.max(np.abs(a-b))) if same else None
        maxima[owner+':dense_world_metres']=error;checks[owner+':dense']=same and error<=RESTORE_LIMITS['world_metres']
        checks[owner+':source_geometry_present']='source_geometry_sha256' in before[owner] and 'source_geometry_sha256' in after[owner]
    for owner,a in before.items():
        b=after[owner];checks[owner+':fields']=set(a)==set(b)
        for key,value in a.items():
            if key not in b:continue
            if key=='geometry_sha256':continue  # Every evaluated point compared above.
            if key in {'world','points','bounds','head','tail','ray_origins','ray_directions','projection'}:
                x,y=np.asarray(value,float),np.asarray(b[key],float)
                if x.shape!=y.shape or not np.isfinite(x).all() or not np.isfinite(y).all():
                    checks[owner+':'+key]=False;continue
                error=float(np.max(np.abs(x-y)));maxima[owner+':'+key]=error
                if key=='projection':
                    camera=before['_camera'];pixels=float(np.max(np.abs(x[:,:2]-y[:,:2])*[camera['width'],camera['height']]))
                    maxima[owner+':screen_pixels']=pixels
                    ok=pixels<=RESTORE_LIMITS['screen_pixels'] and float(np.max(np.abs(x[:,2]-y[:,2])))<=RESTORE_LIMITS['world_metres']
                else:
                    limit=RESTORE_LIMITS['matrix'] if key=='world' else RESTORE_LIMITS['direction'] if key=='ray_directions' else RESTORE_LIMITS['world_metres']
                    ok=error<=limit
                checks[owner+':'+key]=ok
            else:checks[owner+':'+key]=value==b[key]
    return dict(status='PASS' if all(checks.values()) else 'FAIL',checks=checks,maxima=maxima,limits=RESTORE_LIMITS,
        scope='Evaluated numerical restoration; source coordinates/topology/hierarchy and ray-hit labels remain exact. No artistic tolerance.')


def probe(bpy, scene, out):
    """Transient2degree control, restored before render; no saved native mutation."""
    from mathutils import Matrix
    import numpy as np
    dense_before={};dense_perturbed={};dense_after={}
    before=capture(bpy,scene,dense_before);bone=bpy.data.objects['MF coherent Nihang rig'].pose.bones['upperarm01.L']
    saved=bone.matrix_basis.copy()
    try:
        bone.matrix_basis=saved @ Matrix.Rotation(math.radians(2),4,'X')
        bpy.context.view_layer.update();perturbed=capture(bpy,scene,dense_perturbed)
    finally:
        bone.matrix_basis=saved;bpy.context.view_layer.update()
    after=capture(bpy,scene,dense_after)
    check=restoration(before,after,dense_before,dense_after)
    filename='readback517.npz';path=out/filename
    np.savez_compressed(path,**{phase+'__'+name:points for phase,group in [('before',dense_before),('perturbed',dense_perturbed),('restored',dense_after)] for name,points in group.items()})
    def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()
    return dict(frame=scene.frame_current,before=before,perturbed=perturbed,restored=after,
        control='Transient upperarm localX2degree; no pose candidate or motion qualification.',
        source_only_marker=bpy.data.objects['MF coherent Nihang rig'].get('grip481_source_form_only'),
        changed_entities=[k for k in before if digest(before[k])!=digest(perturbed[k])],
        restoration_exact=digest(before)==digest(after),restoration=check,
        dense_readback=dict(file=filename,sha256=hashlib.sha256(path.read_bytes()).hexdigest()),
        frozen_after_restore=check['status']=='PASS',artistic_acceptance=False)
