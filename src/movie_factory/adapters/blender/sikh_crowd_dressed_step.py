"""Balance a short road-edge step against the actual dressed silhouette."""
import math
from .sikh_crowd_quiet_edge import ease


def swing(frame, start, end):
    t = max(0., min(1., (frame - start) / (end - start)))
    return ease(t), math.sin(math.pi * t) ** 2


def travel(foot, frame):
    first, second = ((369, 376), (392, 404)) if foot == 0 else ((358, 367), (380, 392))
    a, up = swing(frame, *first)
    b, up_again = swing(frame, *second)
    return .245 * a + .755 * b, .030 * up + .044 * up_again


def apply(bpy, scene):
    from mathutils import Matrix, Vector
    from .sikh_crowd_support_motion import actor_state
    from .sikh_crowd_diagonal import surface_traces
    from .sikh_crowd_nape import boot_clearance
    from .sikh_crowd_motion import (ground_surface, ground_z, limit_pelvis, knee_for,
                                    BEND_LENGTH, pant_template, replacement_points)
    frames = range(357, 406)
    cloth = surface_traces(bpy, scene, 0, frames)
    landmarks = {r['frame']: r for r in cloth['frames']}
    scene.frame_set(357)
    bpy.context.view_layer.update()
    actor = actor_state(scene, 0)
    root, boots = actor['root'], actor['boots']
    ground = ground_surface(scene)
    hips = [Vector((x, 0, .84)) for x in (-.11, .11)]
    trousers = [o for o in root.children if o.name.startswith('Captured fitted trouser')
                and not o.hide_render and o.data.shape_keys
                and 'supported step 0357' in o.data.shape_keys.key_blocks]
    if len(trousers) != 2:
        raise ValueError('EDGE_STEP_VISIBLE_TROUSERS')
    trousers.sort(key=lambda o: sum(v.co.x for v in o.data.shape_keys.key_blocks['supported step 0357'].data[:24]))
    templates = [pant_template(o) for o in trousers]
    original = {}
    for f in frames:
        scene.frame_set(f)
        bpy.context.view_layer.update()
        original[f] = root.matrix_world.copy(), [boot.matrix_world.copy() for boot in boots]
    first, last = original[357][1], original[405][1]
    if first[1].translation.x <= first[0].translation.x:
        raise ValueError('EDGE_STEP_BOOT_ORDER')
    def waist_and_spine(f):
        r = landmarks[f]
        waist = Vector(r['waist'])
        spine = (Vector(r['left_shoulder']) + Vector(r['right_shoulder'])) / 2 - waist
        return waist, math.atan2(spine.x, spine.z)
    base, rest_angle = waist_and_spine(357)
    poses = []
    for f in range(358, 405):
        scene.frame_set(f)
        bpy.context.view_layer.update()
        waist, angle = waist_and_spine(f)
        weight = 1 - ease((f - 376) / 12)
        unload = ease((f - 357) / 3) * (1 - ease((f - 360) / 6))
        advance = ease((f - 359) / 14)
        desired_angle = rest_angle - .032 * unload + .012 * advance
        correction = max(-.16, min(.16, desired_angle - angle)) * weight
        waist_x = base.x + .190 * advance - .010 * unload
        shift = Vector(((waist_x - waist.x) * weight, 0, 0))
        mat = (Matrix.Translation(waist + shift) @ Matrix.Rotation(correction, 4, 'Y')
               @ Matrix.Translation(-waist) @ original[f][0])
        feet, orientations = [], []
        for side, boot in enumerate(boots):
            step, height = travel(side, f)
            start, end = first[side], last[side]
            pt = start.translation.lerp(end.translation, step)
            rot = start.to_quaternion().slerp(end.to_quaternion(), step).to_euler()
            rot.x -= .075 * height / .044
            basis = rot.to_matrix() @ Matrix.Diagonal(start.to_scale())
            offsets = [basis @ v.co for v in boot.data.vertices]
            low = min(v.z for v in offsets)
            pt.z = max(ground_z(ground, pt + v) - v.z for v in offsets if v.z < low + .045) + .0007 + height
            feet.append(pt)
            orientations.append(rot.to_quaternion())
        loc = mat.translation.copy()
        loc.z -= limit_pelvis(mat, feet, hips)
        mat.translation = loc
        root.matrix_world = mat
        for prop in ('location', 'rotation_euler'):
            root.keyframe_insert(prop, frame=f)
        bpy.context.view_layer.update()
        for i, (boot, leg, pt, quat) in enumerate(zip(boots, trousers, feet, orientations)):
            parent = boot.parent.matrix_world @ boot.matrix_parent_inverse
            boot.location = parent.inverted() @ pt
            boot.rotation_euler = (parent.to_quaternion().inverted() @ quat).to_euler()
            boot.keyframe_insert('location', frame=f)
            boot.keyframe_insert('rotation_euler', frame=f)
            target = leg.matrix_world.inverted() @ pt
            knee = knee_for(hips[i], target, BEND_LENGTH)
            key = leg.data.shape_keys.key_blocks[f'supported step {f:04d}']
            key.data.foreach_set('co', replacement_points(templates[i], hips[i], knee, target))
        poses.append(dict(frame=f, roll_correction_degrees=math.degrees(correction), waist_dx=shift.x,
                          knees_solved=True, feet=[list(p) for p in feet]))
    contacts = boot_clearance(bpy, scene, 0, frames=frames)
    after = surface_traces(bpy, scene, 0, frames)
    scene.frame_set(357)
    bpy.context.view_layer.update()
    return dict(performers={'0': poses}, foot_clearance=contacts, traced_cloth=after,
                dressed_source=cloth)
