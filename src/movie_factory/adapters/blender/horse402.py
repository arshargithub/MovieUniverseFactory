"""Reviewed fixed-source horse qualification. No caller paths/code/network.

Import preserves all source mesh/skin data; neutral studio is a derivative.
No topology repair, donor animation qualification, or artistic PASS is implied.
"""
import hashlib
import json
import struct
from pathlib import Path

SOURCE = '.runtime/assets/horse399-quarantine/abhay-source.glb'
SHA = 'f6ff999f847811fd40ebd5e26d40654a5897650f2bfba07b995b8aeec73acb02'
VIEWS = {'abhay_front402', 'abhay_side402', 'abhay_oblique402'}


def validate(edit):
    if not isinstance(edit, dict) or set(edit) != {'kind', 'target'} or edit['kind'] not in {'abhay_import402', 'abhay_retarget402'} or edit['target'] != 'abhay402':
        raise ValueError('HORSE402_FIELDS')


def validate_glb(path):
    path = Path(path)
    if path.is_symlink():
        raise ValueError('HORSE402_SYMLINK')
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError('HORSE402_HASH')
    if len(raw) < 20:
        raise ValueError('HORSE402_CONTAINER')
    magic, version, total, length, kind = struct.unpack_from('<4sIIII', raw)
    if magic != b'glTF' or version != 2 or total != len(raw) or kind != 0x4e4f534a:
        raise ValueError('HORSE402_CONTAINER')
    doc = json.loads(raw[20:20+length])
    if doc.get('extensionsRequired') or any('uri' in x for k in ('images', 'buffers') for x in doc.get(k, [])):
        raise ValueError('HORSE402_EXTERNAL_DEPENDENCY')
    if len(doc.get('skins', [])) != 1 or len(doc['skins'][0]['joints']) != 42 or len(doc.get('meshes', [])) != 1:
        raise ValueError('HORSE402_CONTENT')
    if doc['asset']['extras'].get('license', '').split(' ')[0] != 'CC-BY-4.0':
        raise ValueError('HORSE402_LICENSE')
    return doc


def inventory(bpy):
    rig = bpy.data.objects.get('MF402 abhay rig')
    mesh = bpy.data.objects.get('MF402 abhay surface')
    if not rig or not mesh:
        return None
    ev = mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = ev.to_mesh()
    try:
        points = [ev.matrix_world @ v.co for v in me.vertices]
        bounds = [[min(p[i] for p in points), max(p[i] for p in points)] for i in range(3)]
        digest = hashlib.sha256(json.dumps([[round(x, 6) for x in p] for p in points]).encode()).hexdigest()
    finally:
        ev.to_mesh_clear()
    return dict(vertices=len(mesh.data.vertices), polygons=len(mesh.data.polygons), bounds_world=bounds,
                posed_geometry_sha256=digest, source_sha256=SHA,
                bones={b.name:dict(parent=b.parent.name if b.parent else None,
                                  head_world=list(rig.matrix_world @ b.head),
                                  tail_world=list(rig.matrix_world @ b.tail)) for b in rig.pose.bones},
                modifiers=[dict(type=m.type, owner=m.object.name if m.type == 'ARMATURE' and m.object else None) for m in mesh.modifiers],
                action=rig.animation_data.action.name if rig.animation_data and rig.animation_data.action else None,
                qualification='Transport/pose evidence only; no artistic or AV approval')


def camera(bpy, view):
    from mathutils import Vector
    if view not in VIEWS:
        raise ValueError('HORSE402_VIEW')
    rig = bpy.data.objects['MF402 abhay rig']
    # Anchor the framing to neutral pose, so views stay comparable through rear.
    scene = bpy.context.scene
    frame = scene.frame_current
    scene.frame_set(283)
    bpy.context.view_layer.update()
    head = rig.matrix_world @ next(b for b in rig.pose.bones if ' Head_' in b.name).head
    pelvis = rig.matrix_world @ next(b for b in rig.pose.bones if ' Pelvis_' in b.name).head
    forward = head - pelvis
    forward.z = 0
    forward.normalize()
    side = Vector((-forward.y, forward.x, 0))
    data = bpy.data.cameras.new('MF402 evidence camera')
    data.type = 'ORTHO'
    data.ortho_scale = 4.5
    ob = bpy.data.objects.new(data.name, data)
    scene.collection.objects.link(ob)
    target = Vector((0, 0, 1.6))
    offset = forward*6 if view == 'abhay_front402' else side*6 if view == 'abhay_side402' else forward*5+side*5
    ob.location = target + offset + Vector((0, 0, .25))
    ob.rotation_euler = (target-ob.location).to_track_quat('-Z', 'Y').to_euler()
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    return ob


def run(bpy, out, edit):
    validate(edit)
    if edit['kind'] == 'abhay_retarget402':
        return retarget(bpy, out)
    from mathutils import Vector
    root = Path(__file__).resolve().parents[4]
    doc = validate_glb(root / SOURCE)
    if bpy.data.objects.get('MF402 abhay rig'):
        raise ValueError('HORSE402_ALREADY_IMPORTED')
    before = {x.as_pointer() for x in bpy.data.objects}
    scene = bpy.data.scenes.new('MF402 horse qualification studio')
    bpy.context.window.scene = scene
    bpy.ops.import_scene.gltf(filepath=str(root/SOURCE), import_pack_images=True)
    imported = [x for x in bpy.data.objects if x.as_pointer() not in before]
    rigs = [x for x in imported if x.type == 'ARMATURE']
    meshes = [x for x in imported if x.type == 'MESH' and any(m.type == 'ARMATURE' and m.object in rigs for m in x.modifiers)]
    if len(rigs) != 1 or len(meshes) != 1:
        raise ValueError('HORSE402_IMPORT_OWNERS')
    rig, mesh = rigs[0], meshes[0]
    rig.name, mesh.name = 'MF402 abhay rig', 'MF402 abhay surface'
    mesh['mf_supporting_appearance'] = True
    rig.animation_data_clear()
    for b in rig.pose.bones:
        b.matrix_basis.identity()
    bpy.context.view_layer.update()
    points = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
    center = Vector(((min(p.x for p in points)+max(p.x for p in points))/2,
                     (min(p.y for p in points)+max(p.y for p in points))/2,
                     min(p.z for p in points)))
    height = max(p.z for p in points)-center.z
    if not .1 < height < 100:
        raise ValueError('HORSE402_UNITS')
    scale = 2.35 / height
    anchor = bpy.data.objects.new('MF402 normalized source', None)
    scene.collection.objects.link(anchor)
    for ob in imported:
        if ob.parent is None:
            ob.parent = anchor
    anchor.scale = (scale,)*3
    anchor.location = -center*scale
    # Deliberately use diffuse clay first. Baked unlit highlights must not hide form.
    mat = bpy.data.materials.new('MF402 neutral form control')
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get('Principled BSDF')
    bsdf.inputs['Base Color'].default_value = (.24, .18, .13, 1)
    bsdf.inputs['Roughness'].default_value = .67
    mesh.data.materials.clear()
    mesh.data.materials.append(mat)
    for p in mesh.data.polygons:
        p.use_smooth = True
    world = bpy.data.worlds.new('MF402 studio world')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs[0].default_value = (.17, .19, .23, 1)
    world.node_tree.nodes['Background'].inputs[1].default_value = .5
    scene.world = world
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -.015))
    floor = bpy.context.object
    ground = bpy.data.materials.new('MF402 studio floor')
    ground.diffuse_color = (.17, .18, .20, 1)
    floor.data.materials.append(ground)
    for label, loc, power, size in [('key',(4,-4,6),1000,5),('fill',(-4,0,3),650,4),('rim',(0,4,5),800,4)]:
        data = bpy.data.lights.new('MF402 '+label, 'AREA')
        data.energy, data.size = power, size
        ob = bpy.data.objects.new(data.name, data)
        scene.collection.objects.link(ob)
        ob.location = loc
        ob.rotation_euler = (Vector((0,0,1.5))-ob.location).to_track_quat('-Z','Y').to_euler()
    scene.frame_start, scene.frame_end, scene.render.fps = 276, 367, 24
    scene.frame_set(283)
    scene.camera = camera(bpy, 'abhay_oblique402')
    scene.view_settings.view_transform = 'AgX'
    report = dict(source=SOURCE, source_sha256=SHA, attribution=doc['asset']['extras'],
                  source_to_meters_scale=scale, source_height=height, native=inventory(bpy),
                  note='Neutral source proof. Original mesh/weights retained. Clay material only; own demo action disabled. No rear qualified.')
    (out/'horse402.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


def retarget(bpy, out):
    raise ValueError('HORSE402_RETARGET_NOT_YET_REVIEWED')
