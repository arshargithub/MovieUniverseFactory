"""Settle the released cotton on the actual posed garment; freeze its two wearing states."""
import math
import numpy as np


def subdivide(panel, count):
    u=np.arange(count)[None,None,:,None]/count
    middle=(panel[:,:-1,None]*(1-u)+panel[:,1:,None]*u).reshape(len(panel),-1,3)
    return np.concatenate([middle,panel[:,-1:]],axis=1)


def grid(rows,cols):
    return [(j*cols+i,(j+1)*cols+i,(j+1)*cols+i+1,j*cols+i+1)
            for j in range(rows-1) for i in range(cols-1)]


def mesh_object(bpy,scene,name,points,faces):
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(points,[],faces);mesh.update()
    obj=bpy.data.objects.new(name,mesh);scene.collection.objects.link(obj)
    return obj


def drape(bpy,source,crown,garments,seed,covered,chart):
    """Simulate in world metres, with the source rider and bike held stationary."""
    from mathutils import Vector
    mul=3;neutral=subdivide(seed,mul);wrapped=subdivide(covered,mul)
    rows,cols,_=neutral.shape
    matrix=np.array(crown.matrix_world);linear=matrix[:3,:3];origin=matrix[:3,3]
    world=lambda a:a@linear.T+origin
    inv=np.linalg.inv(linear)
    sim=bpy.data.scenes.new('Cotton fitting on the seated shoulder')
    sim.render.fps=30;sim.frame_start=1;sim.frame_end=70
    window=bpy.context.window
    deps=bpy.context.evaluated_depsgraph_get()
    vertices=[];faces=[]
    # A separate, static collision surface captures the exact posed coat,
    # its hardware, and shoulder. Keep the actual fitted object untouched.
    # Use a single collision skin over the frozen costume. Stacked
    # tunic, trim and metal triangles can otherwise give contradictory
    # impulses to the same sheet at a few millimeters' separation.
    x,z,depth=chart
    depth=np.array(depth,dtype=float)
    y=np.where(np.isfinite(depth),depth,20.)
    f=np.pad(y,1,mode='edge')
    y=np.minimum.reduce([f[j:j+len(z),i:i+len(x)] for j,i in ((0,1),(1,0),(1,1),(1,2),(2,1))])
    xx,zz=np.meshgrid(x,z)
    valid=y<10.
    wall=np.stack([xx,np.where(valid,y-.016,0.),zz],axis=-1)
    vertices=world(wall.reshape(-1,3)).tolist()
    N=len(x)
    for j in range(len(z)-1):
        for i in range(N-1):
            if valid[j:j+2,i:i+2].all() and np.ptp(y[j:j+2,i:i+2])<.55:
                q=j*N+i;faces.append((q,q+1,q+1+N,q+N))
    # Move the fine starting mesh fully outside the collision skin.
    for row in neutral[16:]:
        for v in row:
            i=int(np.abs(x-v[0]).argmin());j=int(np.abs(z-v[2]).argmin())
            if valid[j,i]:v[1]=min(v[1],y[j,i]-.051)
    obstacle=mesh_object(bpy,sim,'Static posed jacket and trim',vertices,faces)
    obstacle.modifiers.new('Cotton contact','COLLISION')
    obstacle.collision.thickness_outer=.0015;obstacle.collision.thickness_inner=.001
    obstacle.collision.cloth_friction=12;obstacle.collision.use_culling=False
    cloth=mesh_object(bpy,sim,'Shoulder cotton solve',world(neutral.reshape(-1,3)).tolist(),grid(rows,cols))
    pins=cloth.vertex_groups.new(name='Sewn gathering')
    # Wardrobe placement guides hold the fall and the short returned
    # selvage. Plies between guides are free to settle onto the jacket.
    for j in range(12,rows):
        for i in range(cols):
            u=i/(cols-1);t=j/(rows-1)
            lanes=max(np.exp(-((u-a)/b)**2) for a,b in ((.03,.085),(.52,.08),(.95,.08)))
            lift=.40+.45*lanes
            if t>.83:lift=max(lift,.80*lanes)
            pins.add([j*cols+i],lift,'REPLACE')
    for j in range(12):
        weight=1 if j<=6 else (12-j)/6
        pins.add(list(range(j*cols,(j+1)*cols)),weight,'REPLACE')
    cloth.shape_key_add(name='Gathered start')
    flat=cloth.shape_key_add(name='Flat cut of cotton')
    yy,xx=np.meshgrid(np.linspace(0,4.17,rows),np.linspace(0,2.05,cols),indexing='ij')
    plane=world(np.stack([xx,np.zeros_like(xx),-yy],axis=2).reshape(-1,3))
    flat.data.foreach_set('co',np.asarray(plane,'f').ravel());flat.value=0
    mod=cloth.modifiers.new('Gravity and friction on the seated garment','CLOTH')
    settings=mod.settings;settings.quality=8;settings.mass=.001;settings.air_damping=5.
    settings.tension_stiffness=45;settings.compression_stiffness=45;settings.shear_stiffness=18
    settings.bending_stiffness=.025;settings.vertex_group_mass=pins.name
    settings.pin_stiffness=1.;settings.rest_shape_key=flat
    col=mod.collision_settings;col.use_collision=True;col.distance_min=.0017
    col.use_self_collision=True;col.self_distance_min=.0014;col.self_friction=6;col.collision_quality=5
    mod.point_cache.frame_start=1;mod.point_cache.frame_end=70;mod.point_cache.use_disk_cache=False
    window.scene=sim
    try:
        probes=[];last=None
        for frame in range(1,71):
            sim.frame_set(frame)
            ob=cloth.evaluated_get(bpy.context.evaluated_depsgraph_get())
            xyz=np.empty(len(ob.data.vertices)*3,'f');ob.data.vertices.foreach_get('co',xyz)
            pose=((xyz.reshape(rows,cols,3)-origin)@inv.T)
            if not np.isfinite(pose).all() or np.max(np.abs(pose))>9:
                raise ValueError('MOUNTED_COTTON_SIM_OUT_OF_BOUNDS')
            if frame in (1,8,17,25,34,50,60,70):
                probes.append(dict(frame=frame,hem=pose[-1].mean(0).tolist(),
                    max_change_m=0 if last is None else float(np.linalg.norm(world(pose)-world(last),axis=2).max())))
            last=pose.copy()
    finally:
        window.scene=source
        bpy.data.objects.remove(cloth,do_unlink=True)
        bpy.data.objects.remove(obstacle,do_unlink=True)
        bpy.data.scenes.remove(sim)
    last[0]=wrapped[0]
    return last,wrapped,probes


def attach(bpy,scene,crown,first,seam,released,covered,fabric,anchor=None):
    """Replace the coarse tail at evaluation and weld the new sheet to the original crown."""
    rows,cols,_=released.shape;stride=(cols-1)//10
    basis,faces=layout(released)
    other,_=layout(covered)
    weld_ids=list(range(11))
    if anchor is not None:
        # Turnback of the outer wrap. The gathered textile retains its full
        # width under the turn and meets the original, undistorted rim.
        extra=len(basis);weld_ids=list(range(extra,extra+11))
        basis=np.vstack([basis,anchor]);other=np.vstack([other,anchor])
        faces+= [(i,i+1,extra+i+1,extra+i) for i in range(10)]
    donor=mesh_object(bpy,scene,'Shamla | evaluated textile pattern',basis.tolist(),faces)
    donor.hide_render=True;donor.hide_set(True)
    donor.data.materials.append(fabric)
    for f in donor.data.polygons:f.use_smooth=True
    delta=donor.data.attributes.new('tuck_offset','FLOAT_VECTOR','POINT')
    delta.data.foreach_set('vector',np.asarray(other-basis,'f').ravel())
    for mesh,ids in [(crown.data,seam),(donor.data,weld_ids)]:
        mark=mesh.attributes.new('joined_sewn_edge','BOOLEAN','POINT')
        for i in ids:mark.data[i].value=True
    tree=bpy.data.node_groups.new('Single joined shamla on its fixed crown','GeometryNodeTree')
    for way in ('INPUT','OUTPUT'):tree.interface.new_socket(name='Geometry',in_out=way,socket_type='NodeSocketGeometry')
    nodes=tree.nodes;link=tree.links.new
    src=nodes.new('NodeGroupInput');dst=nodes.new('NodeGroupOutput')
    sel=nodes.new('GeometryNodeMaterialSelection');sel.inputs['Material'].default_value=fabric
    cut=nodes.new('GeometryNodeDeleteGeometry');cut.domain='FACE';cut.mode='ALL'
    link(src.outputs['Geometry'],cut.inputs['Geometry']);link(sel.outputs[0],cut.inputs['Selection'])
    info=nodes.new('GeometryNodeObjectInfo');info.transform_space='ORIGINAL';info.inputs['Object'].default_value=donor
    # Read the pose of the original keyed seam control. Both wearing
    # states and intermediate slider values therefore use one animator control.
    pos=nodes.new('GeometryNodeInputPosition')
    sample=nodes.new('GeometryNodeSampleIndex');sample.data_type='FLOAT_VECTOR';sample.domain='POINT'
    link(src.outputs['Geometry'],sample.inputs['Geometry']);link(pos.outputs[0],sample.inputs['Value'])
    sample.inputs['Index'].default_value=first+77*11-1
    base=np.array(crown.data.shape_keys.key_blocks[0].data[-1].co)
    end=np.array(crown.data.shape_keys.key_blocks['Cover tucked above left ear'].data[-1].co)-base
    sub=nodes.new('ShaderNodeVectorMath');sub.operation='SUBTRACT'
    link(sample.outputs['Value'],sub.inputs[0]);sub.inputs[1].default_value=base
    dot=nodes.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT'
    link(sub.outputs[0],dot.inputs[0]);dot.inputs[1].default_value=end/np.dot(end,end)
    attr=nodes.new('GeometryNodeInputNamedAttribute');attr.data_type='FLOAT_VECTOR';attr.inputs['Name'].default_value='tuck_offset'
    shift=nodes.new('ShaderNodeVectorMath');shift.operation='SCALE'
    link(attr.outputs['Attribute'],shift.inputs[0]);link(dot.outputs['Value'],shift.inputs['Scale'])
    deform=nodes.new('GeometryNodeSetPosition');link(info.outputs['Geometry'],deform.inputs['Geometry']);link(shift.outputs[0],deform.inputs['Offset'])
    both=nodes.new('GeometryNodeJoinGeometry');link(cut.outputs['Geometry'],both.inputs[0]);link(deform.outputs[0],both.inputs[0])
    seam_attr=nodes.new('GeometryNodeInputNamedAttribute');seam_attr.data_type='BOOLEAN';seam_attr.inputs['Name'].default_value='joined_sewn_edge'
    sew=nodes.new('GeometryNodeMergeByDistance');link(both.outputs[0],sew.inputs['Geometry']);link(seam_attr.outputs['Attribute'],sew.inputs['Selection'])
    sew.inputs['Distance'].default_value=.00005;link(sew.outputs[0],dst.inputs[0])
    modifier=crown.modifiers.new('Joined cotton at render resolution','NODES');modifier.node_group=tree
    crown.modifiers.move(len(crown.modifiers)-1,0)
    # Check the evaluated, seam-welded mesh in both wearing states before
    # solidification. A hidden supplier, transform error or double panel fails here.
    active=[(m,m.show_viewport) for m in crown.modifiers if m!=modifier]
    for m,_ in active:m.show_viewport=False
    key=crown.data.shape_keys.key_blocks['Cover tucked above left ear']
    value=key.value
    bounds=[]
    from mathutils.kdtree import KDTree
    try:
        for alpha,expected in [(0,basis),(1,other)]:
            key.value=alpha;bpy.context.view_layer.update()
            obj=crown.evaluated_get(bpy.context.evaluated_depsgraph_get())
            if len(obj.data.vertices)!=first+len(basis)-11:raise ValueError('COTTON_JOIN_VERTEX_COUNT '+str(len(obj.data.vertices)))
            tree=KDTree(len(obj.data.vertices))
            for vertex in obj.data.vertices:tree.insert(vertex.co,vertex.index)
            tree.balance()
            err=max(tree.find(point)[2] for point in expected)
            if err>1.e-4:raise ValueError('COTTON_POSE_TRANSFER '+str(err))
            bounds.append(dict(value=alpha,vertices=len(obj.data.vertices),max_local_error=err))
    finally:
        key.value=value
        for m,visible in active:m.show_viewport=visible
        bpy.context.view_layer.update()
    return bounds



def inspect_attachment(bpy,crown,tuck):
    """Open the opaque outer wrap only in this diagnostic camera; mark actual material edges."""
    def dye(label,color):
        m=bpy.data.materials.new(label);m.use_nodes=True
        if color:
            m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*color,1.)
        else:
            m.node_tree.nodes.clear()
            tr=m.node_tree.nodes.new('ShaderNodeBsdfTransparent');out=m.node_tree.nodes.new('ShaderNodeOutputMaterial')
            m.node_tree.links.new(tr.outputs[0],out.inputs[0])
        return m
    ghost=dye('Inspection | outer courses opened',None)
    gold=dye('Inspection | sewn or tucked edge',(.76,.35,.044))
    crown.data.materials.append(ghost);h=len(crown.data.materials)-1
    crown.data.materials.append(gold);g=len(crown.data.materials)-1
    for poly in crown.data.polygons[:174*320]:
        x,y,z=poly.center
        if tuck and x>.26 or not tuck and x<-.37 and -.80<z<.60 and -.54<y<.58:
            poly.material_index=h
    lap=bpy.data.objects.get('Shamla | outer turn above left ear')
    if tuck and lap:
        lap.data.materials.append(ghost)
        for poly in lap.data.polygons:poly.material_index=len(lap.data.materials)-1
    sup=bpy.data.objects.get('Shamla | evaluated textile pattern')
    if sup:
        sup.data.materials.append(gold);label=len(sup.data.materials)-1
        for f in sup.data.polygons:
            ids=f.vertices
            if tuck and min(ids)>len(sup.data.vertices)-5*31 or not tuck and max(ids)<5*11:
                f.material_index=label
    crown.visible_shadow=False
    for ob in bpy.context.scene.objects:
        if ob.name.startswith(('Crown lining','Forehead undercloth')):ob.hide_render=True


def layout(points):
    import numpy as np
    rows,cols,_=points.shape
    stride=(cols-1)//10
    first_dense=17
    packed=np.concatenate((points[:first_dense,::stride].reshape(-1,3),points[first_dense:].reshape(-1,3)))
    faces=[]
    for j in range(first_dense-1):
        for i in range(10):
            a=j*11+i;b=a+11;faces.append((a,b,b+1,a+1))
    off=(first_dense-1)*11
    for k in range(10):
        bottom=first_dense*11+stride*k
        faces.append((off+k,bottom,bottom+1,off+k+1))
        for i in range(1,stride):faces.append((off+k+1,bottom+i,bottom+i+1))
    off=first_dense*11
    for j in range(rows-first_dense-1):
        for i in range(cols-1):
            a=off+j*cols+i;b=a+cols;faces.append((a,b,b+1,a+1))
    return packed,faces
