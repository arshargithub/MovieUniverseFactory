"""Shape the depth of the free beard under the chin in the two registered cameras."""
import json

import numpy as np


def camera(root, checks, view, digest):
    path = root / f'.runtime/factory-native/sikh552-rider-face-turban-c174-outline558-{view}/frames.json'
    checks.checked(path, digest)
    return np.asarray(json.loads(path.read_text())['frames'][0]['camera_matrix'])


def ease(value):
    t = np.clip(value, 0., 1.)
    return t * t * (3. - 2. * t)


def depth_offset(front_x, side_x, side_y):
    # Positive distance is towards the viewer of the frontal portrait.
    # The small recess ends where the underside of the chin changes direction.
    height = [455, 469, 482, 492, 507, 523, 548, 574, 613, 647, 674, 693]
    advance = np.interp(side_y, height, [0, 0, -5, -8, 1, 11, 14, 19, 12, 9, 3, 0])
    center = front_x - 380
    surface_weight = ease((324 - side_x) / 95) * ease((129 - np.abs(center)) / 45)
    # Flowing valleys between the chin locks. Their direction and spacing
    # vary as the lengths leave the jaw; they die away at the skin and hem.
    valleys = np.zeros_like(side_y)
    for x, spread, amplitude, phase in [(-61,7,10,.9),(-31,5,12,2.2),(-5,6,14,.3),
                                        (20,5,11,3.8),(52,7,10,1.6),(79,6,8,4.1)]:
        drift = 7 * np.sin((side_y - 490) / 25 + phase) + .065 * (side_y - 545)
        valleys += amplitude * np.exp(-.5 * ((center - x - drift) / spread) ** 2)
    lock_weight = ease((side_y-487)/33) * ease((662-side_y)/42)
    return surface_weight * np.minimum(advance - lock_weight * valleys, np.maximum(0., side_x - 184.))


def shape(bpy, root, checks, geometry, preserve_roots=False):
    front = camera(root, checks, 'front', '3a6e90a93ec80dfdc775c305b0eb28d6211c5ccc1d7c42d8bd0ddda832bed88e')
    side = camera(root, checks, 'profile', '9a91333d6af8f6d48cc1da97aa8627df427caf0336c0ce9bd4414ae6a8b3b2e9')
    scale = 768 / (3.82 * 1.15)
    towards_face_camera = front[:3, 2]
    moved = {}
    for obj in bpy.context.scene.objects:
        if obj.hide_render or obj.type not in ('CURVE','MESH') or not obj.name.startswith('Beard |'):
            continue
        points, counts = geometry.surface(obj)
        transform = np.asarray(obj.matrix_world)
        world = points[:, :3] @ transform[:3, :3].T + transform[:3, 3]
        side_view = (world - side[:3, 3]) @ side[:3, :3]
        front_x = 384 + scale * ((world - front[:3, 3]) @ front[:3, 0])
        advance = depth_offset(front_x, 384 + scale * side_view[:, 0], 384 - scale * side_view[:, 1])
        if preserve_roots:
            # Keep every existing root at the lower lip. Build the change of
            # direction by moving the hanging lengths forward at different rates.
            height = 384 - scale * side_view[:, 1]
            fade = ease((height - 498) / 28)
            advance = fade * np.maximum(advance, 0)
            # A smooth limit leaves the separate locks rounded where they turn
            # towards the camera; a hard screen-space stop makes a flat wall.
            advance = 18 * np.tanh(advance / 18)
        affected = np.abs(advance) > .002
        if affected.any():
            axis = np.linalg.solve(transform[:3, :3], towards_face_camera) / scale
            points[affected, :3] += advance[affected, None] * axis
            geometry.assign(obj, points, counts)
            moved[obj.name] = int(affected.sum())
    return dict(reference_volume=True, chin_depth559=True, layers=moved)


def follow_chin(bpy, head, root, checks, geometry, feather=False):
    """Fit the existing growing hair above the chin turn to measured skin depth."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree

    front = camera(root, checks, 'front', '3a6e90a93ec80dfdc775c305b0eb28d6211c5ccc1d7c42d8bd0ddda832bed88e')
    side = camera(root, checks, 'profile', '9a91333d6af8f6d48cc1da97aa8627df427caf0336c0ce9bd4414ae6a8b3b2e9')
    scale = 768 / (3.82 * 1.15)
    toward = front[:3, 2]
    inverse = head.matrix_world.inverted_safe()
    ray = (inverse.to_3x3() @ Vector(-toward)).normalized()
    skin = BVHTree.FromObject(head, bpy.context.evaluated_depsgraph_get())
    xs, ys = np.arange(267, 508, 2), np.arange(451, 590, 2)
    depth = np.zeros((len(ys), len(xs)))
    influence = np.zeros_like(depth)
    for row, y in enumerate(ys):
        for col, x in enumerate(xs):
            origin = front[:3, 3] + ((x-384)*front[:3, 0]+(384-y)*front[:3, 1])/scale
            hit, _, _, _ = skin.ray_cast(inverse @ Vector(origin), ray, 30)
            if hit is None:
                continue
            world = np.asarray(head.matrix_world @ hit)
            depth[row, col] = (world-front[:3, 3]) @ toward * scale
            profile_x = 384 + scale * ((world-side[:3, 3]) @ side[:3, 0])
            # A ray below the chin can hit the throat. End the fit on the jaw.
            influence[row, col] = ease((285-profile_x)/42)
    moved = {}
    for obj in bpy.context.scene.objects:
        if obj.hide_render or obj.type not in ('MESH','CURVE') or not obj.name.startswith('Beard |'):
            continue
        points, counts = geometry.surface(obj)
        transform = np.asarray(obj.matrix_world)
        world = points[:, :3] @ transform[:3, :3].T + transform[:3, 3]
        view = (world-front[:3, 3]) @ front[:3, :3]
        x, y = 384+scale*view[:, 0], 384-scale*view[:, 1]
        mask = (x>xs[0]) & (x<xs[-1]) & (y>ys[0]) & (y<ys[-1])
        if not mask.any():
            continue
        x, y = x[mask], y[mask]
        u, v = (x-xs[0])/2, (y-ys[0])/2
        i, j = u.astype(int), v.astype(int)
        du, dv = u-i, v-j
        def sample(grid):
            return ((1-dv)*((1-du)*grid[j,i]+du*grid[j,i+1])+
                    dv*((1-du)*grid[j+1,i]+du*grid[j+1,i+1]))
        distance = np.maximum(0., scale*view[mask, 2]-sample(depth))
        central = ease((105-np.abs(x-382))/55)
        on_chin = ease((y-466)/17) * ease((567-y)/30)
        # Always leave existing roots outside the actual fitted skin. Retain
        # variation in the surface heights even at the closest point of the fit.
        limit = 3.2 + 4.5*ease((y-501)/32)
        inset = (distance-distance/(1+distance/limit))*central*on_chin*sample(influence)
        if feather:
            # As the chin rolls underneath, the skin depth changes rapidly.
            # Sample a continuous tangent above that turn, then release each
            # lock along its own length, rather than at one horizontal line.
            held_y = np.minimum(y, 498.)
            hj = ((held_y-ys[0])/2).astype(int)
            hr = (held_y-ys[0])/2-hj
            skin_depth = ((1-hr)*((1-du)*depth[hj,i]+du*depth[hj,i+1])+
                          hr*((1-du)*depth[hj+1,i]+du*depth[hj+1,i+1]))
            gap = np.maximum(0.,scale*view[mask,2]-skin_depth)
            fall = 547.+9.*np.cos((x-378.)/18.)+4.*np.sin((x-372.)/9.)
            envelope = central*ease((y-465)/19)*ease((fall-y)/48)
            inset = 14.*np.tanh(np.maximum(0.,gap-2.)/18.)*envelope
            # Any hair already closer to the actual skin must stay on its side.
            inset = np.minimum(inset,np.maximum(0.,distance-1.5))
        axis = np.linalg.solve(transform[:3, :3], toward)/scale
        points[mask, :3] -= inset[:,None]*axis
        geometry.assign(obj,points,counts)
        moved[obj.name] = dict(points=int((inset>.05).sum()),maximum_inset_px=round(float(inset.max()),2))
    return dict(reference_volume=True,chin_depth559=True,skin_control559=True,layers=moved)
