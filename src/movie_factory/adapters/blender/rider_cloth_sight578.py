"""Check whether the true terminal edge is occluded from the actual ear camera."""
import numpy as np

def check(bpy,crown,key,covered,material):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    old=key.value
    try:
        key.value=1.;bpy.context.view_layer.update()
        camera=crown.matrix_world@Vector((.88,-.025,.13))+Vector((1.,-.21,.04)).normalized()*.52
        local=crown.matrix_world.inverted()@camera
        obj=crown.evaluated_get(bpy.context.evaluated_depsgraph_get());mesh=obj.to_mesh()
        try:
            verts=[v.co.copy() for v in mesh.vertices]
            faces=[tuple(f.vertices) for f in mesh.polygons if mesh.materials[f.material_index]!=material]
            shell=BVHTree.FromPolygons(verts,faces)
            result=[]
            for j in [72,75,76,77]:
                deltas=[]
                for point in covered[j]:
                    direction=Vector(point)-local;distance=direction.length
                    hit=shell.ray_cast(local,direction.normalized(),distance)
                    separation=(distance-hit[3])*crown.matrix_world.to_scale()[0]*1000 if hit[0] is not None else None
                    deltas.append(separation)
                result.append(dict(course=j,total=len(deltas),behind_original_or_receiving_turn=sum(e is not None for e in deltas),
                    depth_mm=[round(d,3) if d is not None else None for d in deltas]))
            return result
        finally:obj.to_mesh_clear()
    finally:
        key.value=old;bpy.context.view_layer.update()
