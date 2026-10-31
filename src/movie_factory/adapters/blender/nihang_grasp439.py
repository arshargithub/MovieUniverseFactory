"""Explicit reference-led whole grasp; static target precedes temporal transfer.

Only bounded authored parameters. No optimizer, scripts, weights, mesh or prop edits.
"""
import importlib.util
import json
import math
from pathlib import Path

import numpy as np

KIND = 'mounted_grasp439_pose'
GUARD_DEFINITION = dict(pose=1e-5, frozen=1e-5, pole=1e-5, horse=0)


def validate(e):
    if set(e) != {'kind', 'target', 'phase', 'shift', 'angles', 'thumb', 'adduction'}:
        raise ValueError('GRASP439_FIELDS')
    if e['kind'] != KIND or e['target'] != 'mounted leader' or e['phase'] not in {'static', 'transfer'}:
        raise ValueError('GRASP439_SCOPE')
    def vector(v, n, lo, hi):
        return isinstance(v, list) and len(v) == n and all(
            type(x) in (int, float) and math.isfinite(x) and lo <= x <= hi for x in v)
    if not vector(e['shift'], 2, -.04, .015):
        raise ValueError('GRASP439_SHIFT')
    if not isinstance(e['angles'], list) or len(e['angles']) != 4 or any(
            not vector(row, 3, 0, 1.7) for row in e['angles']):
        raise ValueError('GRASP439_ANGLES')
    if not isinstance(e['thumb'], list) or len(e['thumb']) != 3 or any(
            not vector(row, 3, -1, 1) or np.linalg.norm(row) < .5 for row in e['thumb']):
        raise ValueError('GRASP439_THUMB')
    if type(e['adduction']) not in (int, float) or not math.isfinite(e['adduction']) or not 0 <= e['adduction'] <= 1:
        raise ValueError('GRASP439_ADDUCTION')
    return e


def unit(v):
    v = np.asarray(v, dtype=float)
    length = np.linalg.norm(v)
    if v.shape != (3,) or not np.isfinite(v).all() or length < 1e-8:
        raise ValueError('GRASP439_VECTOR')
    return v / length


def cylinder_distances(points, center, axis, radius):
    points = np.asarray(points, dtype=float)
    center = np.asarray(center, dtype=float)
    axis = unit(axis)
    if points.ndim != 2 or points.shape[1] != 3 or not np.isfinite(points).all() or center.shape != (3,) or not np.isfinite(center).all() or not math.isfinite(radius) or radius <= 0:
        raise ValueError('GRASP439_SURFACE_INPUT')
    delta = points - center
    return np.linalg.norm(delta - (delta @ axis)[:, None] * axis, axis=1) - radius


def load(name):
    spec = importlib.util.spec_from_file_location('grasp439_' + name, Path(__file__).with_name(name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def pose(old, bones, e):
    from mathutils import Matrix, Quaternion, Vector
    across = (bones['finger2-1.L'].head_local - bones['finger5-1.L'].head_local).normalized()
    long = bones['finger3-1.L'].head_local - bones['wrist.L'].head_local
    long = (long - across * long.dot(across)).normalized()
    palm = -across.cross(long).normalized()
    hand = old['wrist.L'] @ bones['wrist.L'].matrix_local.inverted()
    rot = hand.to_3x3()
    ax, lo, pa = [(rot @ x).normalized() for x in (across, long, palm)]
    shift = lo * e['shift'][0] + pa * e['shift'][1]
    hand.translation += shift
    mats = {n: m.copy() for n, m in old.items()}
    changed = [n for n in bones.keys() if n.endswith('.L') and n.startswith(('wrist', 'finger', 'metacarpal'))]
    # Reset all digit/metacarpal pose assumptions to verified native rest, mapped
    # through the retained wrist, rather than preserving the failed thumb base.
    for n in changed:
        mats[n] = hand @ bones[n].matrix_local
    for digit, angles in zip(range(2, 6), e['angles']):
        previous = None
        total = 0.
        for j, angle in enumerate(angles, 1):
            n = f'finger{digit}-{j}.L'
            b = bones[n]
            total += angle
            rest = rot @ b.matrix_local.to_3x3()
            direction = rest.col[1].normalized()
            adducted = (direction - ax * direction.dot(ax) * e['adduction']).normalized()
            rotation = direction.rotation_difference(adducted).to_matrix() @ rest
            sign = 1 if ax.cross(adducted).dot(pa) > 0 else -1
            rotation = Quaternion(ax, sign * total).to_matrix() @ rotation
            m = rotation.to_4x4()
            m.translation = hand @ b.head_local if previous is None else previous
            mats[n] = m
            previous = m.translation + rotation.col[1].normalized() * b.length
    previous = None
    for j, v in enumerate(e['thumb'], 1):
        n = f'finger1-{j}.L'
        b = bones[n]
        direction = Vector(unit(v))
        desired = (ax * direction.x + lo * direction.y + pa * direction.z).normalized()
        rest = rot @ b.matrix_local.to_3x3()
        rotation = rest.col[1].normalized().rotation_difference(desired).to_matrix() @ rest
        m = rotation.to_4x4()
        m.translation = hand @ b.head_local if previous is None else previous
        mats[n] = m
        previous = m.translation + desired * b.length
    # Necessary support coupling: preserve limb lengths while supporting wrist.
    s, elbow, w = [old[n].translation for n in ('upperarm01.L', 'lowerarm01.L', 'wrist.L')]
    nw = mats['wrist.L'].translation
    support = load('nihang_support')
    align = load('nihang_spear434')
    seed = Vector(support.bend_joint(s, nw, (elbow - s).length, (w - elbow).length, elbow - s))
    ne = Vector(align.elbow_point(s, seed, nw, mats['finger3-1.L'].translation - nw))
    for stems, a, z, na, nz in [(('upperarm01', 'upperarm02'), s, elbow, s, ne),
                               (('lowerarm01', 'lowerarm02'), elbow, w, ne, nw)]:
        delta = Matrix.Translation(na) @ (z - a).normalized().rotation_difference((nz - na).normalized()).to_matrix().to_4x4() @ Matrix.Translation(-a)
        for stem in stems:
            mats[stem + '.L'] = delta @ old[stem + '.L']
            changed.append(stem + '.L')
    return mats, changed


def run(bpy, out, e):
    validate(e)
    from mathutils import Matrix
    scene = load('nihang_support').select_production_scene(bpy)
    rig = bpy.data.objects['MF coherent Nihang rig']
    horse = bpy.data.objects['horse.rig']
    pole = bpy.data.objects['LEADER spear world contact owner']
    bones = rig.data.bones
    names = list(bones.keys())
    if rig.get('grasp439_phase'):
        raise ValueError('GRASP439_REAPPLY_USE_ORIGINAL_SOURCE')
    failure = load('nihang_spear436').failure_tools()
    context = failure.native_context(out, __file__)
    def sig():
        return np.asarray([horse.matrix_world[:]] + [p.matrix[:] for p in horse.pose.bones], dtype='<f4').tobytes()
    frames = list(range(252, 392)) if e['phase'] == 'transfer' else [333]
    saved, desired = {}, {}
    for f in frames:
        scene.frame_set(f)
        bpy.context.view_layer.update()
        old = {n: rig.pose.bones[n].matrix.copy() for n in names}
        saved[f] = dict(bones=old, horse=sig(), pole=pole.matrix_world.copy())
        desired[f], changed = pose(old, bones, e)
    failure.atomic_json(out / 'grasp439-target.json', dict(schema=1, context=context, recipe=e,
        scope='Authored target only; actual skin/revealing images independently veto. Static phase not moving proof.',
        desired={str(f): {n: [list(r) for r in desired[f][n]] for n in changed} for f in frames}))
    rows, prediction = load('nihang_spear436').bake_channels(bones, desired, frames, changed, Matrix.LocRotScale)
    replace = load('nihang_plant431').replace_curves
    for n in changed:
        pb = rig.pose.bones[n]
        pb.rotation_mode = 'QUATERNION'
        for i, prop in enumerate(('location', 'rotation_quaternion', 'scale')):
            if e['phase'] == 'transfer':
                replace(rig, pb.path_from_id() + '.' + prop, [row[i] for row in rows[n]], frames, bpy)
            else:
                setattr(pb, prop, rows[n][0][i])
                pb.keyframe_insert(prop, frame=333)
    worst = {k: None for k in ('pose', 'frozen', 'pole')}
    for f in frames:
        scene.frame_set(f)
        bpy.context.view_layer.update()
        if sig() != saved[f]['horse']:
            import hashlib
            failure.write_guard(out, context, 'GRASP439_PRESERVATION', 'post_bake',
                dict(horse=dict(value=1, threshold=0, frame=f, entity='horse.rig',
                    expected=hashlib.sha256(saved[f]['horse']).hexdigest(), actual=hashlib.sha256(sig()).hexdigest(),
                    space='exact float32 matrix signatures')))
            raise ValueError('GRASP439_HORSE_CHANGED')
        for n in names:
            actual = rig.pose.bones[n].matrix
            worst['pose'] = failure.maximum(worst['pose'], failure.matrix_error(actual, desired[f][n], f, n))
            if n not in changed:
                worst['frozen'] = failure.maximum(worst['frozen'], failure.matrix_error(actual, saved[f]['bones'][n], f, n))
        worst['pole'] = failure.maximum(worst['pole'], failure.matrix_error(pole.matrix_world, saved[f]['pole'], f, pole.name))
    failure.write_guard(out, context, 'GRASP439_PRESERVATION', 'post_bake',
        {**{k: dict(v, threshold=1e-5, space='native matrix entries') for k, v in worst.items()},
         'horse': dict(value=0, threshold=0, frame=frames[-1], entity='horse.rig',
                       expected='exact original signatures', actual='exact original signatures',
                       space='exact float32 matrices in every tested frame')})
    if any(v['value'] > 1e-5 for v in worst.values()):
        raise ValueError('GRASP439_PRESERVATION')
    rig['grasp439_phase'] = e['phase']
    scene.frame_set(333)
    bpy.context.view_layer.update()
    load('nihang_hand433').run(bpy, out, dict(kind='mounted_hand433_control', target='mounted leader', state='inspect', side='BOTH'))
    # The thenar/web/palm cannot be inferred from digit-only clearance.
    surface = json.loads((out / 'hand433.json').read_text())
    shaft = next(x for x in surface['spear_surface_controls'] if x['frame'] == 333)
    body = bpy.data.objects['MF coherent Nihang body']
    groups = {g.index for g in body.vertex_groups if g.name.endswith('.L') and g.name.startswith(('wrist', 'metacarpal'))}
    dg = bpy.context.evaluated_depsgraph_get()
    ev = body.evaluated_get(dg)
    mesh = ev.to_mesh(preserve_all_data_layers=True, depsgraph=dg)
    try:
        points = np.asarray([tuple(ev.matrix_world @ v.co) for v in mesh.vertices
                             if sum(g.weight for g in v.groups if g.group in groups) > .2])
        if len(points) < 30:
            raise ValueError('GRASP439_PALM_REGION')
        distances = cylinder_distances(points, shaft['center'], shaft['axis'], shaft['shaft_radius'])
        palm_surface = dict(frame=333, vertices=len(points), minimum=float(distances.min()),
                            inside_3mm=int((distances < -.003).sum()),
                            scope='Actual evaluated wrist/metacarpal-weighted skin, PCA cylinder radial test; not exact closed-volume/self-contact qualification.')
    finally:
        ev.to_mesh_clear()
    failure.atomic_json(out / 'grasp439.json', dict(schema=1, context=context, recipe=e,
        rig_world=[list(r) for r in rig.matrix_world], changed=changed, prediction=prediction,
        guard=worst, horse_exact=True, frames=frames, palm_surface=palm_surface,
        scope='Static or transferred native candidate, not anatomical or motion acceptance.'))
    return dict(report='grasp439.json', surface_report='hand433.json', phase=e['phase'])
