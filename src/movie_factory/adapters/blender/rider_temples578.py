"""Open a receiving turn in the covered pose while retaining the released crown."""
import numpy as np


def weight(y,z):
    def smooth(v):
        t=np.clip(v,0.,1.)
        return t*t*(3.-2.*t)
    mid=np.interp(y,[-.38,-.10,.12,.25],[.18,.44,.55,.56])
    return smooth((y+.39)/.17)*smooth((.27-y)/.12)*smooth((.33-abs(z-mid))/.15)


def inner_turn(crown,count,skin,wrapped):
    from mathutils import Vector
    key=crown.data.shape_keys.key_blocks['Cover tucked above left ear']
    pts=np.array([v.co[:] for v in key.data[:count]],dtype='f')
    rest=pts.copy()
    samples=wrapped[66:].reshape(-1,3)
    for i in np.flatnonzero((pts[:,0]>.48)&(weight(pts[:,1],pts[:,2])>0)):
        x,y,z=pts[i]
        h=skin.ray_cast(Vector((2,y,z)),Vector((-1.,0,0)),2.)[0]
        if h is None:continue
        distance=np.linalg.norm(samples[:,1:]-[y,z],axis=1)
        recession=max(0.,np.max(x-samples[:,0]+.028-.68*distance))
        pts[i,0]-=min(recession,max(0.,x-(h.x+.004)))*weight(y,z)
        key.data[int(i)].co=pts[i]
    return rest,pts


def outer_lap(bpy,crown,count,rest,backing):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    original=crown.data
    faces=[];materials=[];positions=[];texcoords=[];indices={};uvs=[]
    uv_layer=original.uv_layers.active
    for source in original.polygons:
        if max(source.vertices)>=count:continue
        x,y,z=source.center
        if x<=.48 or not -.27<y<.32 or abs(z-np.interp(y,[-.25,0,.22],[.29,.51,.57]))>=.37:continue
        polygon=[]
        for i,loop in zip(source.vertices,source.loop_indices):
            point=rest[i]
            uv=np.array(uv_layer.data[loop].uv[:]) if uv_layer else np.zeros(2)
            polygon.append((point,uv))
        # Clip the lip's free edge through the source quads. Selecting whole
        # polygons at this boundary produces a conspicuous staircase.
        def side(pt):
            return pt[1]+.102+1.55*(pt[2]-.49)
        clipped=[]
        for k,(A,u) in enumerate(polygon):
            B,v=polygon[(k+1)%len(polygon)]
            a,b=side(A),side(B)
            if a>=0:clipped.append((A,u))
            if (a>=0)!=(b>=0):
                t=a/(a-b);clipped.append((A+t*(B-A),u+t*(v-u)))
        if len(clipped)<3:continue
        face=[];layer=[]
        for point,uv in clipped:
            key=tuple(np.round(point,6))
            if key not in indices:
                indices[key]=len(positions);positions.append(point)
            face.append(indices[key]);layer.append(uv)
        if len(set(face))<3:continue
        faces.append(face);uvs.append(layer);materials.append(source.material_index)
    if not faces:raise ValueError('EMPTY_TEMPLE_TURN')
    covered=np.array(positions,dtype='f')
    released=covered.copy();released[:,0]-=.025
    life=weight(covered[:,1],covered[:,2])
    covered[:,0]+=.017*life-.015*(1-life)
    mesh=bpy.data.meshes.new('Receiving turn over the left ear')
    mesh.from_pydata(released.tolist(),[],faces);mesh.update()
    obj=bpy.data.objects.new('Shamla | outer turn above left ear',mesh)
    bpy.context.scene.collection.objects.link(obj);obj.hide_render=True;obj.hide_set(True)
    for mat in original.materials:mesh.materials.append(mat)
    layer=mesh.uv_layers.new(name=uv_layer.name) if uv_layer else None
    for mat,uv,f in zip(materials,uvs,mesh.polygons):
        f.material_index=mat;f.use_smooth=True
        if layer:
            for i,v in zip(f.loop_indices,uv):layer.data[i].uv=v
    attr=mesh.attributes.new('wearing_offset','FLOAT_VECTOR','POINT')
    attr.data.foreach_set('vector',(covered-released).astype('f').ravel())
    tree=crown.modifiers['Joined cotton at render resolution'].node_group
    nodes=tree.nodes;link=tree.links.new
    factor=next(n for n in nodes if n.bl_idname=='ShaderNodeVectorMath' and n.operation=='DOT_PRODUCT')
    mesh_in=nodes.new('GeometryNodeObjectInfo');mesh_in.inputs['Object'].default_value=obj
    offset=nodes.new('GeometryNodeInputNamedAttribute');offset.data_type='FLOAT_VECTOR';offset.inputs['Name'].default_value='wearing_offset'
    scale=nodes.new('ShaderNodeVectorMath');scale.operation='SCALE'
    link(offset.outputs['Attribute'],scale.inputs[0]);link(factor.outputs['Value'],scale.inputs['Scale'])
    shift=nodes.new('GeometryNodeSetPosition');link(mesh_in.outputs['Geometry'],shift.inputs['Geometry']);link(scale.outputs[0],shift.inputs['Offset'])
    dst=next(n for n in nodes if n.bl_idname=='NodeGroupOutput')
    old=dst.inputs['Geometry'].links[0].from_socket
    both=nodes.new('GeometryNodeJoinGeometry')
    link(old,both.inputs[0]);link(shift.outputs[0],both.inputs[0]);link(both.outputs[0],dst.inputs['Geometry'])
    body_faces=[tuple(f.vertices) for f in original.polygons if max(f.vertices)<count]
    shell=BVHTree.FromPolygons([Vector(v) for v in backing],body_faces)
    flap=BVHTree.FromPolygons([Vector(v) for v in covered],faces)
    return shell,flap,dict(covered_lip_faces=len(faces),backing_travel_mm=float((rest[:,0]-backing[:,0]).max()*87.72),released_original_displacement_mm=0.)
