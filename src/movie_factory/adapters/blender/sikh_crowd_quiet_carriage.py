"""Quiet the photographed upper silhouette while the road-edge guard yields."""
import math

from .sikh_crowd_dressed_step import swing
from .sikh_crowd_quiet_edge import ease


def placement(side, frame):
    first, second = ((369, 376), (392, 404)) if side == 0 else ((358, 367), (380, 392))
    shift, lift = swing(frame, *first)
    later, rise = swing(frame, *second)
    return .11 * shift + .89 * later, .019 * lift + .044 * rise


def cloth_frame(row):
    from mathutils import Matrix, Vector
    left, right, belt = [Vector(row[k]) for k in ('left_shoulder', 'right_shoulder', 'waist')]
    lateral = (right - left).normalized()
    up = (left + right) / 2 - belt
    depth = up.cross(lateral).normalized()
    axes = Matrix((lateral, depth, lateral.cross(depth))).transposed()
    return belt, axes.to_quaternion()


def apply(bpy, scene, *, soften_local_performance=False):
    from mathutils import Matrix, Vector
    from .sikh_crowd_support_motion import actor_state
    from .sikh_crowd_diagonal import surface_traces
    from .sikh_crowd_nape import boot_clearance
    from .sikh_crowd_motion import (ground_surface, ground_z, limit_pelvis, knee_for,
                                    BEND_LENGTH, pant_template, replacement_points)
    frames = range(357, 406)
    cloth = surface_traces(bpy, scene, 0, frames)
    axes = {r['frame']: cloth_frame(r) for r in cloth['frames']}
    scene.frame_set(357)
    actor = actor_state(scene, 0)
    root, boots = actor['root'], actor['boots']
    hips = [Vector((x, 0, .84)) for x in (-.11, .11)]
    road = ground_surface(scene)
    legs = [o for o in root.children if o.name.startswith('Captured fitted trouser') and not o.hide_render
            and o.data.shape_keys and 'supported step 0357' in o.data.shape_keys.key_blocks]
    if len(legs) != 2:
        raise ValueError('QUIET_STEP_VISIBLE_TROUSERS')
    legs.sort(key=lambda o: sum(v.co.x for v in o.data.shape_keys.key_blocks['supported step 0357'].data[:24]))
    templates = [pant_template(o) for o in legs]
    original = {}
    for f in frames:
        scene.frame_set(f)
        bpy.context.view_layer.update()
        original[f] = root.matrix_world.copy(), [o.matrix_world.copy() for o in boots]
    first, last = original[357][1], original[405][1]
    if first[1].translation.x <= first[0].translation.x:
        raise ValueError('QUIET_STEP_BOOT_ORDER')
    changes = []
    if soften_local_performance:
        from .sikh_crowd_quiet_pose_channels import damp_channels
        changes = damp_channels(bpy, root, boots, legs)
    start, neutral = axes[357]
    history = []
    for f in range(358, 405):
        scene.frame_set(f)
        waist, oriented = axes[f]
        influence = 1 - ease((f - 376) / 18)
        held = oriented.slerp(neutral, .81 * influence)
        turn = held @ oriented.inverted()
        advance = ease((f - 358) / 16)
        destination = start + .33 * (waist - start)
        destination.x = start.x + .083 * advance - .0015 * math.sin(math.pi * min(1., (f - 357) / 5)) ** 2
        center = waist.lerp(destination, influence)
        mat = Matrix.Translation(center) @ turn.to_matrix().to_4x4() @ Matrix.Translation(-waist) @ original[f][0]
        if soften_local_performance:
            inherited = original[f][0]
            rest = original[357][0]
            settle = 1 - ease((f - 376) / 20)
            rot = inherited.to_quaternion().slerp(rest.to_quaternion(), .84 * settle)
            pos = rest.translation.lerp(inherited.translation, .16)
            pos.x = rest.translation.x + .071 * advance
            pos = inherited.translation.lerp(pos, settle)
            mat = Matrix.LocRotScale(pos, rot, inherited.to_scale())
        feet, rotations = [], []
        for i, boot in enumerate(boots):
            amount, lift = placement(i, f)
            pt = first[i].translation.lerp(last[i].translation, amount)
            rot = first[i].to_quaternion().slerp(last[i].to_quaternion(), amount).to_euler()
            rot.x -= .075 * lift / .044
            basis = rot.to_matrix() @ Matrix.Diagonal(first[i].to_scale())
            offsets = [basis @ v.co for v in boot.data.vertices]
            low = min(v.z for v in offsets)
            pt.z = max(ground_z(road, pt + v) - v.z for v in offsets if v.z < low + .045) + .0007 + lift
            feet.append(pt)
            rotations.append(rot.to_quaternion())
        loc = mat.translation.copy()
        loc.z -= limit_pelvis(mat, feet, hips)
        mat.translation = loc
        root.matrix_world = mat
        root.keyframe_insert('location', frame=f)
        root.keyframe_insert('rotation_euler', frame=f)
        bpy.context.view_layer.update()
        for i, (boot, leg) in enumerate(zip(boots, legs)):
            parent = boot.parent.matrix_world @ boot.matrix_parent_inverse
            boot.location = parent.inverted() @ feet[i]
            boot.rotation_euler = (parent.to_quaternion().inverted() @ rotations[i]).to_euler()
            boot.keyframe_insert('location', frame=f)
            boot.keyframe_insert('rotation_euler', frame=f)
            target = leg.matrix_world.inverted() @ feet[i]
            knee = knee_for(hips[i], target, BEND_LENGTH)
            shape = leg.data.shape_keys.key_blocks[f'supported step {f:04d}']
            shape.data.foreach_set('co', replacement_points(templates[i], hips[i], knee, target))
        history.append(dict(frame=f, strength=influence, feet=[list(v) for v in feet]))
    contacts = boot_clearance(bpy, scene, 0, frames=frames)
    dressed = surface_traces(bpy, scene, 0, frames)
    scene.frame_set(357)
    bpy.context.view_layer.update()
    return dict(performers={'0': history}, foot_clearance=contacts, traced_cloth=dressed, dressed_source=cloth, damped_channels=len(changes))
