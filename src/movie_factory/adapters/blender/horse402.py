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
ACTION_SOURCE = '.runtime/factory-native/sikh373-motion-c80-contact/scene.blend'
ACTION_SHA = '204eea24a877219a30c7405bba178ddcff9655c30036d0c5ab218b603fc0fb44'
VIEWS = {'abhay_front402', 'abhay_side402', 'abhay_oblique402'}


def validate(edit):
    if not isinstance(edit, dict) or set(edit) != {'kind', 'target'} or edit['kind'] not in {'abhay_import402', 'abhay_retarget402', 'abhay_retarget_aim404'} or edit['target'] != 'abhay402':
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


def capture_accepted_action(bpy, root):
    """Read accepted skeletal performance before isolating the new source.

    Inert sampled transforms are not a surface cache or a claim of healthy old
    drivers. The legacy rig/texts are removed from the disposable derivative.
    """
    path=Path(bpy.data.filepath).resolve(strict=True)
    if path != (root/ACTION_SOURCE).resolve() or hashlib.sha256(path.read_bytes()).hexdigest()!=ACTION_SHA:
        raise ValueError('HORSE403_ACTION_SOURCE')
    rig=bpy.data.objects.get('horse.rig')
    if rig is None:raise ValueError('HORSE403_ACTION_RIG')
    names=['DEF-spine.001','DEF-spine.002','DEF-spine.004','DEF-spine.006','DEF-neck.001','DEF-neck.002','DEF-neck.004','DEF-head']
    for side in ('L','R'):
        names.extend(n+'.'+side for n in ['DEF-shoulder','DEF-upper_arm','DEF-forearm','DEF-forefoot','DEF-f_toe','DEF-thigh','DEF-lower_leg','DEF-hind_foot','DEF-r_toe'])
    names.extend('DEF-tail.%03d'%i for i in range(1,5))
    if not set(names)<=set(rig.pose.bones.keys()):raise ValueError('HORSE403_SOURCE_BONES')
    result=dict(source=ACTION_SOURCE,sha256=ACTION_SHA,fps=24,frames={})
    for f in range(276,368):
        bpy.context.scene.frame_set(f);bpy.context.view_layer.update()
        result['frames'][str(f)]={n:[list(row) for row in (rig.matrix_world@rig.pose.bones[n].matrix)] for n in names}
    return result


def run(bpy, out, edit):
    validate(edit)
    if edit['kind'] in {'abhay_retarget402', 'abhay_retarget_aim404'}:
        return retarget(bpy, out, absolute_aim=edit['kind'] == 'abhay_retarget_aim404')
    from mathutils import Vector
    root = Path(__file__).resolve().parents[4]
    doc = validate_glb(root / SOURCE)
    if bpy.data.objects.get('MF402 abhay rig'):
        raise ValueError('HORSE402_ALREADY_IMPORTED')
    action_source=capture_accepted_action(bpy,root)
    # Isolate the new donor: no unused old rig, legacy drivers or asset scripts
    # can enter its saved derivative or visual qualification. Masters stay intact.
    bpy.ops.wm.read_factory_settings(use_empty=True)
    before = {x.as_pointer() for x in bpy.data.objects}
    scene = bpy.data.scenes.new('MF402 horse qualification studio')
    bpy.context.window.scene = scene
    encoded_action=json.dumps(action_source,separators=(',',':'))
    if len(encoded_action.encode())>4_000_000:raise ValueError('HORSE403_ACTION_DATA_BOUND')
    scene['mf403_source_motion_json']=encoded_action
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
                  action_source=dict(path=ACTION_SOURCE,sha256=ACTION_SHA,frames=len(action_source['frames']),scope='Read-only accepted skeletal transforms; legacy rig excluded, motion adaptation unqualified'),
                  source_to_meters_scale=scale, source_height=height, native=inventory(bpy),
                  note='Neutral source proof. Original mesh/weights retained. Clay material only; own demo action disabled. No rear qualified.')
    (out/'horse402.json').write_text(json.dumps(report,indent=2)+'\n')
    return report


def semantic_aim_pairs():
    """Anatomical joint segments, not the importer's arbitrary bone-tail axis.

    End hoof orientations retain the calibrated source rotation. The donor's
    terminal/nub nodes are not trustworthy anatomical segment endpoints.
    """
    return [(side, a, b) for side in ('L', 'R') for a, b in
            [('Clavicle', 'UpperArm'), ('UpperArm', 'Forearm'),
             ('Forearm', 'Hand'), ('Hand', 'Finger0'),
             ('Thigh', 'Calf'), ('Calf', 'HorseLink'), ('HorseLink', 'Foot')]]


def retarget(bpy, out, *, absolute_aim=False):
    """Baseline-calibrated global rotation transfer into the donor's own skin.

    No mesh/weight edits. The misleadingly named Neck bone owns the shoulder
    chains and follows the withers; only Neck1 follows cervical motion.
    """
    import math
    from mathutils import Matrix,Vector,Quaternion
    scene=bpy.context.scene;rig=bpy.data.objects['MF402 abhay rig'];mesh=bpy.data.objects['MF402 abhay surface']
    signature=lambda: hashlib.sha256(json.dumps(dict(vertices=[list(v.co) for v in mesh.data.vertices],faces=[list(p.vertices) for p in mesh.data.polygons],weights=[[(g.group,g.weight) for g in v.groups] for v in mesh.data.vertices],rest_bones={p.name:[list(row) for row in p.matrix_local] for p in rig.data.bones}),sort_keys=True).encode()).hexdigest()
    before_signature=signature()
    source=json.loads(scene['mf403_source_motion_json'])
    if source.get('sha256')!=ACTION_SHA or set(source['frames'])!={str(f) for f in range(276,368)}:
        raise ValueError('HORSE404_ACTION_PROVENANCE')
    def find(prefix):
        rows=[b.name for b in rig.pose.bones if b.name.startswith(prefix)]
        if len(rows)!=1:raise ValueError('HORSE404_SEMANTIC_JOINT:'+prefix)
        return rows[0]
    mapping={find('Bip01_00_'):'DEF-spine.001',find('Bip01 Pelvis_'):'DEF-spine.001',
             find('Bip01 Spine_'):'DEF-spine.002',find('Bip01 Spine1_'):'DEF-spine.004',
             find('Bip01 Neck_'):'DEF-spine.006',find('Bip01 Neck1_'):'DEF-neck.004',find('Bip01 Head_'):'DEF-head'}
    for side in ('L','R'):
        for target,src in [('Clavicle','shoulder'),('UpperArm','upper_arm'),('Forearm','forearm'),('Hand','forefoot'),('Finger0','f_toe'),('Thigh','thigh'),('Calf','lower_leg'),('HorseLink','hind_foot'),('Foot','r_toe')]:
            mapping[find('Bip01 '+side+' '+target+'_')]='DEF-'+src+'.'+side
    for i,target in enumerate(['Tail','Tail1','Tail2','Tail3'],1):mapping[find('Bip01 '+target+'_')]='DEF-tail.%03d'%i
    scene.frame_set(283);bpy.context.view_layer.update();base={p.name:p.matrix.copy() for p in rig.pose.bones};tw=rig.matrix_world.copy();tq=tw.to_quaternion();ti=tw.inverted();source_base={n:Matrix(rows) for n,rows in source['frames']['283'].items()}
    root_name=find('Bip01_00_');hip=find('Bip01 Pelvis_');withers=find('Bip01 Neck_');head=find('Bip01 Head_')
    tf=tw@base[head].translation-tw@base[hip].translation;sf=source_base['DEF-head'].translation-source_base['DEF-spine.001'].translation
    align=Quaternion((0,0,1),math.atan2(tf.y,tf.x)-math.atan2(sf.y,sf.x))
    aim_pairs={find('Bip01 '+side+' '+a+'_'):find('Bip01 '+side+' '+b+'_')
               for side,a,b in semantic_aim_pairs()} if absolute_aim else {}
    scale=((tw@base[withers].translation)-(tw@base[hip].translation)).length/(source_base['DEF-spine.006'].translation-source_base['DEF-spine.001'].translation).length
    if not .2<scale<4:raise ValueError('HORSE404_RETARGET_SCALE')
    pads={}
    for side in ('L','R'):
        name=find('Bip01 '+side+' Foot_');group=mesh.vertex_groups.get(name)
        points=[mesh.matrix_world@v.co for v in mesh.data.vertices if group and any(g.group==group.index and g.weight>.2 for g in v.groups)]
        if not points:raise ValueError('HORSE404_HOOF_OWNERSHIP')
        z=min(v.z for v in points);low=[v for v in points if v.z<z+.035];point=sum(low,Vector())/len(low)
        pads[name]=(tw@base[name]).inverted()@point
    rig.animation_data_create();rig.animation_data.action=bpy.data.actions.new('MF404 accepted rear on donor')
    ordered=sorted(rig.pose.bones,key=lambda p:len(p.parent_recursive));previous={};audit={}
    for frame in range(276,368):
        scene.frame_set(frame);desired={};values={n:Matrix(v) for n,v in source['frames'][str(frame)].items()}
        for pb in ordered:
            parent=pb.parent;carry=desired[parent.name]@base[parent.name].inverted()@base[pb.name] if parent else base[pb.name].copy()
            if pb.name in mapping:
                name=mapping[pb.name];delta=values[name].to_quaternion()@source_base[name].to_quaternion().inverted();delta=align@delta@align.inverted();q=tq.inverted()@delta@tq@base[pb.name].to_quaternion();q.normalize()
                if pb.name in aim_pairs:
                    endpoint=aim_pairs[pb.name]
                    rest_direction=(tw@base[endpoint]).translation-(tw@base[pb.name]).translation
                    source_direction=align@(values[mapping[endpoint]].translation-values[name].translation)
                    if min(rest_direction.length,source_direction.length)<1e-5:
                        raise ValueError('HORSE404_DEGENERATE_AIM')
                    # Minimal swing preserves the donor's rest roll while aiming
                    # the actual anatomical segment at the source's current one.
                    swing=rest_direction.rotation_difference(source_direction)
                    q=tq.inverted()@swing@tq@base[pb.name].to_quaternion();q.normalize()
                matrix=q.to_matrix().to_4x4();matrix.translation=carry.translation
                if pb.name==root_name:matrix.translation=base[pb.name].translation+ti.to_3x3()@(align@(values[name].translation-source_base[name].translation))*scale
            else:matrix=carry
            desired[pb.name]=matrix;pb.rotation_mode='QUATERNION'
            kwargs=dict(parent_matrix=desired[parent.name],parent_matrix_local=parent.bone.matrix_local) if parent else {}
            pb.matrix_basis=pb.bone.convert_local_to_pose(matrix,pb.bone.matrix_local,invert=True,**kwargs)
        bpy.context.view_layer.update()
        current=[(tw@rig.pose.bones[name].matrix@pad).z for name,pad in pads.items()]
        wanted=sum(values['DEF-r_toe.'+side].translation.z-source_base['DEF-r_toe.'+side].translation.z for side in ('L','R'))*.5*scale
        dz=wanted-sum(current)/2
        root=rig.pose.bones[root_name];m=root.matrix.copy();m.translation+=ti.to_3x3()@Vector((0,0,dz));root.matrix=m;bpy.context.view_layer.update()
        for pb in ordered:
            if pb.name in previous:pb.rotation_quaternion.make_compatible(previous[pb.name])
            previous[pb.name]=pb.rotation_quaternion.copy();pb.keyframe_insert('rotation_quaternion',frame=frame);pb.keyframe_insert('location',frame=frame)
        audit[str(frame)]=dict(ground_correction_m=dz,hind_pad_heights=[float((tw@rig.pose.bones[name].matrix@pad).z) for name,pad in pads.items()],source_mean_hind_height_delta_m=wanted)
    for layer in rig.animation_data.action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    for k in fc.keyframe_points:k.interpolation='LINEAR'
    scene.frame_start=276;scene.frame_end=367;scene.frame_set(283);bpy.context.view_layer.update()
    after_signature=signature()
    if before_signature!=after_signature:raise ValueError('HORSE404_FROZEN_SOURCE_CHANGED')
    report=dict(source_sha256=SHA,action_source_sha256=ACTION_SHA,mapping=mapping,aim_pairs=aim_pairs,method='absolute_semantic_segment_aim' if absolute_aim else 'rest_relative_rotation_delta',body_scale=scale,frames=92,grounding=audit,geometry_weights_unchanged=before_signature==after_signature,rest_before_sha256=before_signature,rest_after_sha256=after_signature,qualification='Retarget hypothesis; actual raised anatomy, contacts and fullspeed unqualified until review.')
    (out/'retarget404.json').write_text(json.dumps(report,indent=2)+'\n');return report
