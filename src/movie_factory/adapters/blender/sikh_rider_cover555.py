"""Fit the free end of the reviewed turban over the existing facial groom."""
import hashlib
import json

import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

PARENT = 'f9f3bd5ded22c1db946a8b11a56a32447222610ee78cf511e98ccbfc22b81a97'
PATTERN_FILE = 'superior-tuck.npz'
PATTERN_HASH = '98c653a606bb99142825ab2193fb4f80fb8f6ceb72cb4baa6d82a18175c971d4'
COVERED_KEY = 'Cover tucked above left ear'


def groom_geometry(bpy):
    digest = hashlib.sha256()
    count = 0
    for obj in sorted(bpy.context.scene.objects, key=lambda o: o.name):
        if not obj.name.startswith(('Beard |', 'Moustache |')) or obj.hide_render:
            continue
        count += 1
        digest.update(obj.name.encode())
        digest.update(np.asarray(obj.matrix_world, dtype='<f4').tobytes())
        if obj.type == 'MESH':
            points = np.empty(len(obj.data.vertices) * 3, dtype='<f4')
            obj.data.vertices.foreach_get('co', points)
            digest.update(points.tobytes())
        elif obj.type == 'CURVE':
            for spline in obj.data.splines:
                points = spline.bezier_points if spline.type == 'BEZIER' else spline.points
                for point in points:
                    digest.update(np.asarray((*point.co, point.radius), dtype='<f4').tobytes())
        else:
            raise ValueError('UNMEASURED_GROOM_OBJECT: ' + obj.name)
    if not count:
        raise ValueError('MISSING_REVIEWED_GROOM')
    return dict(visible_objects=count, sha256=digest.hexdigest())


def seated_corner(panel, skin, outer):
    seats = []
    direction = Vector((-1, 0, 0))
    for row in range(73, 78):
        for col in (9, 10):
            point = panel[row, col]
            origin = Vector((3, float(point[1]), float(point[2])))
            face = skin.ray_cast(origin, direction, 5)[0]
            wrap = outer.ray_cast(origin, direction, 5)[0]
            if face is None or wrap is None:
                continue
            if face.x + .012 < point[0] < wrap.x - .009:
                seats.append(dict(row=row, col=col, cloth=point.tolist(),
                                  head=list(face), crown=list(wrap)))
    if len(seats) < 4 or not any(s['row'] == 77 and s['col'] == 10 for s in seats):
        raise ValueError('OPPOSITE_TUCK_NOT_SEATED: ' + str(seats))
    return seats


def fit(bpy, head, crown, root, parent, h, sibling):
    h.checked(parent, PARENT)
    old = json.loads((parent.parent / 'patch-evidence.json').read_text())
    cloth = sibling('sikh_rider_tail555')
    cotton = sibling('sikh_rider_cotton554')
    source = root / 'results/sikh555-rider' / PATTERN_FILE
    h.checked(source, PATTERN_HASH)
    with np.load(source, allow_pickle=False) as values:
        rest, panel = values['rest'], values['q']
    released = np.array(old['cloth_controls']['Uncovered'], dtype='f').reshape(78, 11, 3)
    if not np.array_equal(released, rest):
        raise ValueError('RELEASED_COTTON_CHANGED')

    mesh = crown.data
    keys = mesh.shape_keys.key_blocks
    groom_before = groom_geometry(bpy)
    cloth.place(mesh, keys[COVERED_KEY], panel, False, int(crown['seam_start555']))
    # Warp and weft are the first two edge sets. Bias diagonals can change
    # as woven fabric folds or shears. The review records them separately.
    ratio = cotton.edge_lengths(panel)[:1627] / cotton.edge_lengths(rest)[:1627]
    if np.max(abs(ratio - 1)) > .005:
        raise ValueError('COVER_WARP_WEFT_STRAIN')

    guide = root / '.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy'
    original = cloth.coordinates(keys['Uncovered'])[:cloth.COUNT]
    if not np.allclose(original, np.load(guide, allow_pickle=False).reshape(-1, 3),
                       rtol=0, atol=.00001):
        raise ValueError('CROWN_FITTING_GUIDE_CHANGED')
    faces = [tuple(f.vertices) for f in mesh.polygons[:174 * 320]]
    outer = BVHTree.FromPolygons(original.tolist(), faces)
    index = np.arange(panel.shape[0] * panel.shape[1]).reshape(panel.shape[:2])
    quads = np.stack((index[:-1, :-1], index[1:, :-1],
                      index[1:, 1:], index[:-1, 1:]), axis=-1).reshape(-1, 4)
    fabric = BVHTree.FromPolygons(panel.reshape(-1, 3).tolist(), quads.tolist())
    # The first row is sewn into the crown and shares actual boundary edges.
    crossings = sorted({face // 10 for face, _ in fabric.overlap(outer) if face // 10 > 1})
    if crossings:
        raise ValueError('PANEL_PUNCTURES_OUTER_WRAP: ' + str(crossings))

    graph = bpy.context.evaluated_depsgraph_get()
    skin = BVHTree.FromObject(head, graph)
    shoulders = BVHTree.FromObject(bpy.data.objects[cotton.FORM], graph)
    seats = seated_corner(panel, skin, outer)
    collisions = cotton.collisions(panel, skin, shoulders)
    if any(collisions.values()):
        raise ValueError('COVER_INTERSECTS_FIT: ' + str(collisions))
    crown['fit_face555'] = True
    crown['wearing_states'] = 'Uncovered (0), tucked above left ear (1). Intermediate movement is unqualified.'
    groom_after = groom_geometry(bpy)
    if groom_after != groom_before:
        raise ValueError('CLEARED_GROOM_GEOMETRY_CHANGED')
    section = []
    for z in np.linspace(-.64, .78, 151):
        origin = Vector((3, float(panel[-1,-1,1]), float(z)))
        row = {'z': float(z)}
        for name, surface in (('head', skin), ('crown', outer), ('panel', fabric)):
            hit = surface.ray_cast(origin, Vector((-1, 0, 0)), 2.65)[0]
            row[name] = float(hit.x) if hit is not None else None
        section.append(row)
    keep = ('facial_surface', 'central_length', 'mid_breadth', 'cleared_beard',
            'released_collisions', 'shared_attachment_edges', 'root_positions', 'root_port')
    return dict(**{key: old[key] for key in keep}, covered_collisions=collisions,
                groom_readback=dict(parent=groom_before, covered=groom_after),
                material_edge_ratio=[float(ratio.min()), float(ratio.max())],
                outer_wrap_crossing_rows=crossings, terminal=seats,
                tuck_depth_min=min(s['crown'][0] - s['cloth'][0] for s in seats),
                probe=panel[-1, -1].tolist(), plane_y=float(panel[-1, -1, 1]), section=section)


def inspection(bpy,crown,frame):
    """Inspection material touches only the reopened camera scene."""
    mesh=crown.data;start=174*320
    def material(name,rgb):
        m=bpy.data.materials.new(name);m.use_nodes=True
        s=m.node_tree.nodes['Principled BSDF'];s.inputs['Base Color'].default_value=(*rgb,1)
        s.inputs['Roughness'].default_value=.87
        return m
    if frame in (334,335):
        for row,rgb in ((21,(.72,.35,.08)),(40,(.13,.57,.39)),(57,(.72,.38,.35)),(72,(.64,.50,.15))):
            mesh.materials.append(material('Inspection | crosswise thread',rgb))
            for poly in mesh.polygons[start+row*10:start+(row+1)*10]:poly.material_index=len(mesh.materials)-1
        return
    ghost=bpy.data.materials.new('Inspection | left-ear window');ghost.use_nodes=True
    nt=ghost.node_tree;nt.nodes.clear();a=nt.nodes.new('ShaderNodeBsdfTransparent');b=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(a.outputs[0],b.inputs[0])
    lining=bpy.data.objects['Crown lining | fitted lower selvage']
    if frame == 364:
        # Only the end of the cotton is visible at its actual position. The
        # surface below can be matched directly to the bare left-ear camera.
        for ob in bpy.context.scene.objects:
            if ob.name.startswith(('Crown lining','Forehead undercloth','Beard |','Moustache |')):
                ob.hide_render = True
        mesh.materials.append(ghost)
        mesh.polygons.foreach_set('material_index', np.full(len(mesh.polygons), len(mesh.materials)-1, 'i'))
        mesh.materials.append(material('Inspection | terminal selvage', (.77,.42,.07)))
        for row in range(74,77):
            for col in (8,9):
                mesh.polygons[start+row*10+col].material_index=len(mesh.materials)-1
        crown.visible_shadow=False
        mesh.update()
        return
    for ob,count in ((crown,start),(lining,len(lining.data.polygons))):
        m=ob.data;m.materials.append(ghost);idx=len(m.materials)-1
        pos=np.array([f.center[:] for f in m.polygons]);x,y,z=pos.T
        area=(x>.54)&(((y-.05)/.44)**2+((z-.30)/.47)**2<1)&(np.arange(len(x))<count)
        vals=np.empty(len(x),'i');m.polygons.foreach_get('material_index',vals);vals[area]=idx;m.polygons.foreach_set('material_index',vals)
        ob.visible_shadow=False
    mesh.materials.append(material('Inspection | folded cotton corner',(.70,.40,.07)))
    for row in range(72,77):
        for k in (8,9):mesh.polygons[start+row*10+k].material_index=len(mesh.materials)-1
    mesh.update()
