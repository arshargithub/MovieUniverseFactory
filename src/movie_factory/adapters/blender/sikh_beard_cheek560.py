"""One skin-rooted cheek patch in coordinates registered to the profile study."""
import json

import numpy as np


def grow_patch(bpy, head, root, checks, *, match_density=False):
    from mathutils import Matrix, Vector
    from mathutils.bvhtree import BVHTree

    pose = root / '.runtime/factory-native/sikh552-rider-face-turban-c176-chinroots559-profile/frames.json'
    checks.checked(pose, '819d19ab6e432e9d7a09b071f89c879aaf0435f9314f2b33a78fe73635b85446')
    camera = Matrix(json.loads(pose.read_text())['frames'][0]['camera_matrix'])
    local = head.matrix_world.inverted_safe() @ camera
    direction = (local.to_3x3() @ Vector((0, 0, -1))).normalized()
    skin = BVHTree.FromObject(head, bpy.context.evaluated_depsgraph_get())
    scale = 768 / (3.82 * 1.15)

    def skin_point(x, y):
        # Nose-registered study crop starts at native pixel (145,59).
        origin = local @ Vector(((x + 145 - 384) / scale, (384 - y - 59) / scale, 0))
        hit, normal, _, _ = skin.ray_cast(origin, direction, 25)
        if hit is None:
            return None
        return np.array(hit), np.array(normal)

    weights = None
    if match_density:
        mask = root / 'results/sikh560-beard-audit/density.npy'
        checks.checked(mask, '754aa2bc7ec1831fd37f9f4575d93dbaffc7580c189a32dd20e7333ab80041d6')
        weights = np.load(mask, allow_pickle=False)
        old = bpy.data.objects['Beard | near cheek traced density transition']
        old_curves = old.data
        bpy.data.objects.remove(old, do_unlink=True)
        bpy.data.curves.remove(old_curves)
    curves = bpy.data.curves.new('Right cheek | graded terminal and vellus growth', 'CURVE')
    curves.dimensions = '3D'
    curves.bevel_depth = .00235
    curves.bevel_resolution = 0
    hair = bpy.data.objects.new('Beard | near cheek traced density transition', curves)
    bpy.context.scene.collection.objects.link(hair)
    hair.parent = head
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:
        curves.materials.append(mat)

    # Upper sparse roots and main coverage were traced separately on the study.
    x_anchors = [110, 121, 139, 159, 178, 193, 208, 220, 229]
    sparse_top = [401, 381, 352, 343, 324, 299, 286, 301, 339]
    dense_top = [410, 402, 375, 359, 347, 326, 309, 322, 354]
    rng = np.random.default_rng(560)
    t = np.linspace(0, 1, 9)
    for _ in range(6700):
        x = rng.uniform(111, 229)
        y = rng.uniform(290, 408)
        top = np.interp(x, x_anchors, sparse_top)
        dense = np.interp(x, x_anchors, dense_top)
        if match_density:
            top -= 10
        root_band = np.clip((y - top) / (dense - top), 0., 1.)
        end_fade = np.clip(min((x-111)/15, (229-x)/17), 0., 1.)
        coverage = root_band**1.6 * end_fade
        if weights is not None:
            coverage *= weights[int(y)-275,int(x)-105]
        if rng.random() > coverage:
            continue
        # Fine roots around the upper fringe feather into groups that turn
        # down the cheek. End several hairs together, never on one trim plane.
        length = rng.uniform(3, 8) + root_band * rng.uniform(3, 15)
        lean = rng.uniform(-.68, .06) + .20 * np.sin((x+y*.18)/13.)
        curl = rng.normal(0., .10) * length
        phase = rng.uniform(-1, 1)
        material = int(rng.choice(4, p=[.14,.44,.37,.05]))
        for _ in range(1 + int(rng.random() < .62*root_band)):
            xx = x+rng.normal(0.,.8) + length*lean*t + curl*np.sin(3.8*t+phase)*t
            yy = y+rng.normal(0.,.8) + length*rng.uniform(.8,1.15)*t
            strand = []
            lift = rng.uniform(.003,.012) + .018 * root_band
            for i,(u,v) in enumerate(zip(xx,yy)):
                point = skin_point(u,v)
                if point is None:
                    break
                p,n = point
                strand.append(p+n*(.0015+lift*np.sin(t[i]*2.5)))
            if len(strand) != len(t):
                continue
            sp = curves.splines.new('POLY')
            sp.points.add(len(t)-1)
            sp.material_index = material
            sp.points.foreach_set('co',np.column_stack((strand,np.ones(len(t)))).astype('f').ravel())
            radius = (.37 + .66*root_band)*rng.uniform(.7,1.15)*np.minimum(.3+6*t,1)*(1-t**1.9)
            sp.points.foreach_set('radius',radius.astype('f'))
    return dict(reference_volume=True, near_cheek560=True, rooted_fibres=len(curves.splines))
