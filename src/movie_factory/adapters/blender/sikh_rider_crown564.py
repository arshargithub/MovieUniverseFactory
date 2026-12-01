"""Seat the original wrapped cotton against the fitted brow, preserving the ear and free end."""
from pathlib import Path
import numpy as np


def smooth(value):
    value = np.clip(value, 0, 1)
    return value * value * (3 - 2 * value)


def build(out, root, parent, control, h):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree

    h.checked(parent, "32ba0066c2e45080544b97d017f5a3736180d5a8d57647a0e2c0da022d45ff43")
    dye = root / "results/sikh564-crown/frontal-cotton.png"
    h.checked(dye, "a6965657e024b3b0b0a335872aa50721c46ee3ed609f1552fdd4130e66fef497")
    bpy.ops.wm.open_mainfile(filepath=str(parent), load_ui=False, use_scripts=False)
    diagnostics = control.script_diagnostics(bpy)
    if diagnostics["blocked_drivers"]:
        raise ValueError("Unexpected executable drivers in crown source")
    crown = bpy.data.objects["Pagg | continuous wrapped cloth and tucked end"]
    head = bpy.data.objects["Sikh rider head"]
    graph = bpy.context.evaluated_depsgraph_get()
    skin = BVHTree.FromObject(head,graph)
    if not np.allclose(crown.matrix_world,head.matrix_world,atol=1e-5):
        raise ValueError("Crown and skin do not share fitting coordinates")
    keys = crown.data.shape_keys.key_blocks
    n = len(crown.data.vertices)
    base = np.empty((n,3),np.float32)
    keys[0].data.foreach_get('co',base.ravel())
    grid = base[:175*321].reshape(175,321,3)
    delta = np.zeros_like(base)
    moves = delta[:175*321].reshape(grid.shape)
    central = []
    for col,(x,y,z) in enumerate(grid[0]):
        direction = np.array([x,y,0.])
        direction /= np.linalg.norm(direction)
        angle = abs(np.arctan2(direction[0],-direction[1]))
        influence = smooth((1.43-angle)/.48)
        if influence <= 0:
            continue
        radial = Vector(direction)
        for row,point in enumerate(grid[:,col]):
            height = point[2] - z
            weight = influence * smooth((.60-height)/.50)
            if weight <= 0:
                continue
            hit = skin.ray_cast(Vector((0,0,float(point[2])))+3*radial,-radial,4)[0]
            if hit is None:
                continue
            gap = point.dot(direction) - hit.dot(radial)
            distance = weight * min(.24,max(0.,gap-.018))
            moves[row,col] = -distance*direction
            if row == 0 and angle < .30:
                central.append([float(gap),float(gap-distance)])
    if not central:
        raise ValueError("No real forehead samples under cloth")
    for key in keys:
        pos=np.empty_like(base)
        key.data.foreach_get('co',pos.ravel())
        key.data.foreach_set('co',(pos+delta).ravel())
    crown.data.vertices.foreach_set('co',(base+delta).ravel())
    crown.data.update()
    atlas=next(node for node in crown.data.materials[0].node_tree.nodes if node.type=="TEX_IMAGE" and Path(node.image.filepath).name in ("cloth-final.png","indigo-crown-repaired.png"))
    previous=atlas.image.name
    atlas.image=bpy.data.images.load(str(dye))
    atlas.image.pack()
    bpy.context.view_layer.update()
    report = dict(previous_atlas=previous,median_center_gap=np.median(central,axis=0).tolist(),
                  max_radial_change=float(np.linalg.norm(delta,axis=1).max()),sources=len(central),
                  free_end_moved=bool(delta[175*321:].any()),outer_seam_moved=bool(moves[0,82:93].any()))
    h.report(out,"patch-evidence.json",report)
    h.report(out,"snapshot.json",h.snapshot(bpy))
    h.report(out,"dependencies.json",control.dependencies(bpy,root))
    h.report(out,"script-diagnostics.json",diagnostics)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"),compress=True,check_existing=False)
    return ["scene.blend","snapshot.json","dependencies.json","script-diagnostics.json","patch-evidence.json"]
