"""Keep the guard's articulated upper costume, equipment and head in one quiet pose."""
from .sikh_crowd_quiet_edge import ease


def damp_channels(bpy, root, boots, legs):
    excluded = set(boots + legs + [root])
    owners = set(root.children_recursive) - excluded
    blocks = set(owners)
    protected_data = {o.data for o in bpy.data.objects if o not in owners and o.data}
    for obj in owners:
        data = obj.data
        keys = getattr(data, 'shape_keys', None)
        if not keys or not keys.animation_data or not keys.animation_data.action:
            continue
        if data in protected_data:
            obj.data = data.copy()
            keys = obj.data.shape_keys
            if keys is data.shape_keys:
                raise ValueError('QUIET_UPPER_SHARED_SHAPES')
        blocks.add(keys)
    changed = []
    for block in sorted(blocks, key=lambda item:(item.bl_rna.identifier,item.name)):
        anim = block.animation_data
        if anim is None or anim.action is None:
            continue
        if anim.action.users > 1:
            slot = anim.action_slot.identifier if anim.action_slot else None
            anim.action = anim.action.copy()
            if slot:
                anim.action_slot = next(s for s in anim.action.slots if s.identifier == slot)
        for layer in anim.action.layers:
            for strip in layer.strips:
                bag = strip.channelbag(anim.action_slot)
                if bag is None:
                    continue
                for curve in bag.fcurves:
                    path = curve.data_path
                    is_shape = path.startswith('key_blocks[') and path.endswith('].value')
                    if not is_shape and path not in {'rotation_euler','location','rotation_quaternion','scale'}:
                        continue
                    if not curve.keyframe_points:
                        continue
                    rest = curve.evaluate(357)
                    values = {f:curve.evaluate(f) for f in range(357,398)}
                    if max(abs(v-rest) for v in values.values())<1e-7:
                        continue
                    # Retain the authored pose at both boundaries. Editing all
                    # coordinates of an existing target together keeps its fittings attached.
                    for f, value in values.items():
                        amount = .16 + .84 * ease((f - 376) / 20)
                        point = curve.keyframe_points.insert(f, rest + amount * (value-rest), options={'FAST'})
                        point.interpolation = 'LINEAR'
                    curve.update()
                    changed.append((block.name,path,curve.array_index))
    return changed
