"""Seat the underside of the indigo hem on the fitted cloth and head."""
import json
import numpy as np


def build(out, root, parent, control, h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    h.checked(parent, 'e99683b4de5fd2235a6f08e5e0565854a331894f9434cc421c467b3ee8285a6b')
    bpy.ops.wm.open_mainfile(filepath=str(parent), load_ui=False, use_scripts=False)
    if control.script_diagnostics(bpy)['blocked_drivers']:
        raise ValueError('UNTRUSTED_DRIVER')
    bpy.context.scene.frame_set(310)
    crown = bpy.data.objects['Pagg | continuous wrapped cloth and tucked end']
    lining = bpy.data.objects['Pagg | turned temple selvage']
    head = bpy.data.objects['Sikh rider head']
    fit = root/'results/sikh568-rider/skin-seat.npz'
    h.checked(fit,'175a0adf2917655d4eeac394dd63488b918ff8714e0848a4f987994fd77eaa65')
    offsets = np.load(fit,allow_pickle=False)['delta']
    assert offsets.shape==(175,320,3) and np.isfinite(offsets).all() and np.linalg.norm(offsets,axis=2).max()<.43
    topology=np.concatenate([offsets,offsets[:,:1]],axis=1).reshape(-1,3)
    keys=crown.data.shape_keys.key_blocks
    for key in keys:
        v=np.array([p.co[:] for p in key.data],'f')
        v[:len(topology)] += topology
        t=np.clip(np.arange(1,78)/24,0,1)
        v[len(topology):].reshape(77,11,3)[:]+=(1-t*t*(3-2*t))[:,None,None]*offsets[0,82:93]
        key.data.foreach_set('co',v.ravel())
    crown.data.vertices.foreach_set('co',np.array([v.co[:] for v in keys[0].data],'f').ravel())
    crown.data.update()
    bpy.context.view_layer.update()
    deps = bpy.context.evaluated_depsgraph_get()
    skin = BVHTree.FromObject(head, deps)
    evaluated = crown.evaluated_get(deps)
    ring = np.array([p.co[:] for p in evaluated.data.vertices[:320]])
    old = np.array([v.co[:] for v in lining.data.vertices[:320]])
    old_mesh = lining.data
    cloth_to_skin = head.matrix_world.inverted() @ crown.matrix_world
    skin_to_cloth = cloth_to_skin.inverted()
    inside = []
    hits = 0
    for pt in ring:
        p = cloth_to_skin @ Vector(pt)
        radial = Vector((p.x,p.y,0)).normalized()
        hit = skin.ray_cast(p + radial * .015, -radial, 1.2)[0]
        if hit is None:
            target = p - radial * .021
        else:
            hits += 1
            target = hit - radial * .005
        inside.append(np.array(skin_to_cloth @ target))
    inner = np.array(inside)
    strips = []
    for t in np.linspace(0,1,9):
        row = ring * (1-t) + inner * t
        breadth=np.linalg.norm(inner[:,:2]-ring[:,:2],axis=1)
        row[:,2] += (.012+.73*np.minimum(breadth,.55))*t-.004*np.sin(np.pi*t)
        strips.append(row)
    faces = []
    for j in range(8):
        for k in range(320):
            a = j*320+k
            b = j*320+(k+1)%320
            faces.append((a,b,b+320,a+320))
    mesh = bpy.data.meshes.new('Indigo underside fitted to the current hem')
    mesh.from_pydata(np.vstack(strips),[],faces)
    mesh.materials.append(old_mesh.materials[0])
    for face in mesh.polygons:
        face.use_smooth = True
    mesh.update()
    lining.data = mesh
    lining.matrix_world = crown.matrix_world.copy()
    diff = np.linalg.norm(old-ring,axis=1)
    attached = np.linalg.norm(np.array([v.co[:] for v in mesh.vertices[:320]])-ring,axis=1)
    if attached.max() > 1e-5:
        raise ValueError('Hem return lost its edge registration')
    evidence = json.loads((parent.parent/'patch-evidence.json').read_text())
    evidence['lining'] = dict(max_before=float(diff.max()),max_after=float( attached.max()),skin_contacts=hits,ray_count=len(ring))
    bpy.context.view_layer.update()
    h.report(out,'patch-evidence.json',evidence)
    h.report(out,'snapshot.json',h.snapshot(bpy))
    h.report(out,'dependencies.json',control.dependencies(bpy,root))
    h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
