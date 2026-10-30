"""Closed tail ownership diagnostic. Asset scripts and caller code never run."""
import hashlib
import json
import numpy as np


def validate(edit):
    if edit not in ({'kind': 'mounted_tail426_inspect', 'target': 'horse'},
                    {'kind': 'mounted_tail426_build', 'target': 'horse'}):
        raise ValueError('TAIL426_INSPECT_FIELDS')


def inventory(bpy):
    rig = bpy.data.objects['horse.rig']
    scene = bpy.context.scene
    saved = scene.frame_current, scene.frame_subframe
    objects = [o for o in bpy.data.objects if 'tail' in o.name.lower()]
    result = {'objects': {}, 'bones': {}, 'samples': [],
              'scope': 'Read-only actual native ownership; no tail or motion pass.'}
    for o in objects:
        row = dict(type=o.type, hidden=o.hide_render,
                   parent=o.parent.name if o.parent else None,
                   parent_type=o.parent_type, parent_bone=o.parent_bone,
                   modifiers=[dict(name=m.name, type=m.type,
                                   render=m.show_render) for m in o.modifiers])
        if o.type == 'CURVE':
            row.update(bevel_depth=o.data.bevel_depth,
                       splines=len(o.data.splines),
                       points=[[[float(x) for x in p.co] for p in s.points]
                               for s in o.data.splines],
                       materials=[m.name if m else None for m in o.data.materials])
        elif o.type == 'MESH':
            row.update(vertices=len(o.data.vertices))
        result['objects'][o.name] = row
    for p in rig.pose.bones:
        if 'tail' not in p.name.lower():
            continue
        result['bones'][p.name] = dict(
            parent=p.parent.name if p.parent else None,
            head_rest=list(p.bone.head_local), tail_rest=list(p.bone.tail_local),
            constraints=[dict(type=c.type, influence=c.influence,
                              target=getattr(getattr(c, 'target', None), 'name', None),
                              subtarget=getattr(c, 'subtarget', None))
                         for c in p.constraints])
    try:
        for f in range(276, 368):
            scene.frame_set(f)
            bpy.context.view_layer.update()
            result['samples'].append(dict(
                frame=f,
                rig_world=[list(r) for r in rig.matrix_world],
                bones={n: dict(head=list(rig.matrix_world @ rig.pose.bones[n].head),
                               tail=list(rig.matrix_world @ rig.pose.bones[n].tail),
                               matrix=[list(r) for r in rig.matrix_world @ rig.pose.bones[n].matrix])
                       for n in result['bones']},
                objects={o.name: dict(world=[list(r) for r in o.matrix_world],
                                     point0=list(o.matrix_world @ o.data.splines[0].points[0].co.to_3d())
                                     if o.type == 'CURVE' and o.data.splines and o.data.splines[0].points else None)
                         for o in objects}))
    finally:
        scene.frame_set(saved[0], subframe=saved[1])
        bpy.context.view_layer.update()
    return result


def run(bpy, out, edit):
    validate(edit)
    if edit['kind'] == 'mounted_tail426_build':
        return build(bpy, out)
    data = inventory(bpy)
    path = out / 'tail426-inventory.json'
    path.write_text(json.dumps(data, indent=2) + '\n')
    return dict(scope=data['scope'], inventory=dict(path=str(path),
                sha256=hashlib.sha256(path.read_bytes()).hexdigest()),
                object_count=len(data['objects']), bone_count=len(data['bones']))


def camera(bpy, view):
    from mathutils import Vector
    if view not in {'tail426_side', 'tail426_rear'}:
        raise ValueError('TAIL426_VIEW')
    scene = bpy.context.scene
    f = scene.frame_current
    scene.frame_set(276); bpy.context.view_layer.update()
    rig = bpy.data.objects['horse.rig']
    root = rig.matrix_world @ rig.pose.bones['DEF-tail.001'].head
    rotation = rig.matrix_world.to_quaternion()
    scene.frame_set(f); bpy.context.view_layer.update()
    data = bpy.data.cameras.new(view); data.type = 'ORTHO'; data.ortho_scale = 2.65
    ob = bpy.data.objects.new(view, data); scene.collection.objects.link(ob)
    target = root + Vector((0, 0, -.45))
    ob.location = target + rotation @ Vector((3, .4, .1) if view.endswith('side') else (-1.8, 3, .2))
    ob.rotation_euler = (target-ob.location).to_track_quat('-Z', 'Y').to_euler()
    return ob


def build(bpy, out):
    """Replace only rigid overlay hair; preserve native dock/rig/skin exactly."""
    from pathlib import Path
    import importlib.util
    spec = importlib.util.spec_from_file_location('tail_response426', Path(__file__).with_name('tail_response426.py'))
    solver = importlib.util.module_from_spec(spec); spec.loader.exec_module(solver)
    scene = bpy.context.scene; rig = bpy.data.objects['horse.rig']
    old = [o for o in bpy.data.objects if o.name.startswith('horse tail fullness292')]
    if len(old) != 45 or any(o.parent != rig or o.parent_bone != 'DEF-tail.001' for o in old):
        raise ValueError('TAIL426_OWNER_CHANGED')
    if bpy.data.objects.get('MF426 rooted full tail'):
        raise ValueError('TAIL426_PRESERVE_DERIVATIVE')
    saved = scene.frame_current
    states = []; cores = []
    # Primary pose hashes and body skin are explicitly checked before/after.
    def primary():
        horse = bpy.data.objects['horse']; deps = bpy.context.evaluated_depsgraph_get()
        ev = horse.evaluated_get(deps); mesh = ev.to_mesh()
        co = np.empty(len(mesh.vertices)*3, np.float32); mesh.vertices.foreach_get('co', co)
        ev.to_mesh_clear()
        return hashlib.sha256(co.tobytes() + np.array(rig.matrix_world, np.float32).tobytes()
                              + np.array([p.matrix[:] for p in rig.pose.bones], np.float32).tobytes()).hexdigest()
    for f in range(276, 368):
        scene.frame_set(f); bpy.context.view_layer.update()
        cores.append([list(rig.matrix_world @ rig.pose.bones['DEF-tail.%03d' % n].head) for n in range(1,6)]
                     + [list(rig.matrix_world @ rig.pose.bones['DEF-tail.005'].tail)])
        states.append(primary())
    core = np.asarray(cores)
    chain = solver.response(core)
    rng = np.random.default_rng(426)
    strand_count = 528; points = len(chain[0]); u = np.linspace(0,1,points)
    angles = np.repeat(rng.uniform(0,2*np.pi,44),12) + rng.normal(0,.10,strand_count)
    radii = np.clip(np.repeat(np.sqrt(rng.uniform(0,1,44)),12) + rng.normal(0,.035,strand_count), .02, 1.)
    root_fade = np.clip(u/.14,0,1); root_fade = root_fade*root_fade*(3-2*root_fade)
    spread = (.055*(1-u)**.5 + .035*np.sin(np.pi*u))*root_fade + .009*(1-root_fade)
    clump_phase=np.repeat(rng.uniform(0,2*np.pi,44),12)
    clump_wave=.009*np.sin(u[None]*np.pi*3+clump_phase[:,None])*np.sin(np.pi*u)[None]**.8
    offsets = np.stack([np.cos(angles)[:,None]*radii[:,None]*spread,
                        np.sin(angles)[:,None]*radii[:,None]*spread*.8],axis=-1)
    offsets[:,:,0]+=clump_wave
    data = bpy.data.curves.new('426 coherent tail clumps','CURVE');data.dimensions='3D'
    data.bevel_depth=.00085;data.bevel_resolution=1;data.resolution_u=2
    material = old[0].data.materials[0].copy();material.name='426 same-film tail fiber'
    data.materials.append(material)
    ob = bpy.data.objects.new('MF426 rooted full tail',data);scene.collection.objects.link(ob)
    # World-space trajectories avoid inheriting the pelvis rotation twice.
    def positions(i):
        side, normal = solver.frames(chain[i])
        p = chain[i][None] + side[None]*offsets[:,:,0,None] + normal[None]*offsets[:,:,1,None]
        # Stable, uneven tips rather than a cut-off cylindrical brush.
        trims = .025*(1+np.sin(np.arange(strand_count)*2.399963))
        p[:,-1] += (p[:,-2]-p[:,-1])*trims[:,None]*8
        return p
    base = positions(0)
    for k in range(strand_count):
        spline=data.splines.new('NURBS');spline.points.add(points-1);spline.order_u=4;spline.use_endpoint_u=True
        for j,p in enumerate(spline.points):
            p.co=(*base[k,j],1);p.radius=float((.10+.9*(1-u[j])**.55)*rng.uniform(.8,1.15))
    ob.shape_key_add(name='Basis')
    for i,f in enumerate(range(277,368),1):
        key=ob.shape_key_add(name=f'426 frame {f}')
        coords=np.concatenate([positions(i).reshape(-1,3),np.ones((strand_count*points,1))],axis=1)
        # Curve KeyBlock coordinates are XYZ, not homogeneous points.
        for p,co in zip(key.data,coords):p.co=co[:3]
        key.value=0;key.keyframe_insert('value',frame=f-1)
        key.value=1;key.keyframe_insert('value',frame=f)
        if f<367:key.value=0;key.keyframe_insert('value',frame=f+1)
    ad=data.shape_keys.animation_data
    if ad and ad.action:
        for layer in ad.action.layers:
            for strip in layer.strips:
                for slot in ad.action.slots:
                    bag=strip.channelbag(slot)
                    if bag:
                        for fc in bag.fcurves:
                            for k in fc.keyframe_points:k.interpolation='LINEAR'
    for old_ob in old:old_ob.hide_render=True;old_ob.hide_viewport=True
    after=[]
    for f in range(276,368):
        scene.frame_set(f);bpy.context.view_layer.update();after.append(primary())
    if states != after:raise ValueError('TAIL426_PRIMARY_DRIFT')
    scene.frame_set(saved);bpy.context.view_layer.update()
    length=np.linalg.norm(np.diff(chain[:,5:],axis=1),axis=2)
    report=dict(scope='Tail-only candidate; original native dock/body/rig action exact in92 evaluated frames.',
                source_overlay_hidden=[o.name for o in old],strands=strand_count,points=points,
                primary92_exact=True,root_error=float(np.max(abs(chain[:,:6]-core))),
                distal_segment_error=float(np.max(abs(length-.058))),
                min_tip_z=float(chain[:,-1,2].min()),method='Adapted207 kinematic dock plus gravity/damped length-constrained distal hair; world-space coherent clumps.',
                limitations=['Art/continuous AV not established by numeric checks.','No general tail-body or ground collision solver; actual pose/frame review required.'])
    np.savez_compressed(out/'tail426-chain.npz',core=core,chain=chain,frames=np.arange(276,368))
    (out/'tail426-build.json').write_text(json.dumps(report,indent=2)+'\n')
    return report
