"""Fit a single inextensible rulable strip and expose its two wearable configurations."""
from math import cos, sin, pi
import numpy as np
from mathutils.bvhtree import BVHTree

CROWN_COUNT=56175
PARENT_HASH='10a03b1f209feb59d493e5e956fbb916bf0ce21e9c0429d8b18d18c463830d50'
POSE_HASH='b87357a3151125a89138765030bf379999f52d13404a170e36bd25f3dd695d2c'
FORM='Fitting only | shoulder stand'

def material(bpy,smooth=False):
    mat=bpy.data.materials.new('Indigo cotton | folded grain and selvages')
    mat.use_nodes=True
    tree=mat.node_tree
    sh=tree.nodes['Principled BSDF']
    sh.inputs['Roughness'].default_value=.84
    sh.inputs['Specular IOR Level'].default_value=.13
    sh.inputs['Sheen Weight'].default_value=.16
    coords=tree.nodes.new('ShaderNodeTexCoord')
    sep=tree.nodes.new('ShaderNodeSeparateXYZ');tree.links.new(coords.outputs['UV'],sep.inputs[0])
    def maths(operation,left,right=None):
        node=tree.nodes.new('ShaderNodeMath');node.operation=operation
        for i,value in enumerate((left,right)):
            if value is None:continue
            if isinstance(value,(float,int)):node.inputs[i].default_value=value
            else:tree.links.new(value,node.inputs[i])
        return node.outputs[0]
    u,v=sep.outputs['X'],sep.outputs['Y']
    # The coordinates follow actual warp and weft through every fitting pose.
    fold=maths('SINE',maths('ADD',maths('MULTIPLY',u,23.5),maths('ADD',maths('MULTIPLY',v,3.6),maths('SINE',maths('MULTIPLY',v,13.2)))))
    weave=maths('MULTIPLY',maths('SINE',maths('MULTIPLY',u,510)),maths('SINE',maths('MULTIPLY',v,1640)))
    broad=maths('ADD',maths('MULTIPLY',fold,.37),.50)
    ramp=tree.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color=(.017,.021,.048,1) if smooth else (.013,.017,.033,1)
    ramp.color_ramp.elements[1].color=(.022,.028,.061,1) if smooth else (.043,.054,.104,1)
    tree.links.new(broad,ramp.inputs['Fac']);tree.links.new(ramp.outputs['Color'],sh.inputs['Base Color'])
    rough=tree.nodes.new('ShaderNodeBump');rough.inputs['Strength'].default_value=.045 if smooth else .19;rough.inputs['Distance'].default_value=.023
    tree.links.new(maths('ADD',maths('MULTIPLY',weave,.028),fold),rough.inputs['Height'])
    tree.links.new(rough.outputs['Normal'],sh.inputs['Normal'])
    return mat

def stand(bpy,head):
    rings=[(.50,.49,-1.08),(.63,.57,-1.36),(.74,.60,-1.48),(1.00,.65,-1.53),(1.27,.68,-1.61),(1.56,.66,-1.73),(1.76,.58,-1.86),(1.89,.55,-2.04),(1.94,.59,-2.32),(1.91,.65,-2.82),(1.83,.63,-3.10)]
    n=80
    # Trace the open neck perimeter of the actual FaceBuilder skin and dress
    # across that contour. A generic ellipsoid leaves a floating collar at the nape.
    mesh=head.data;uses=np.bincount([loop.edge_index for loop in mesh.loops],minlength=len(mesh.edges))
    seam=np.array([mesh.vertices[k].co[:] for e,ct in zip(mesh.edges,uses) if ct==1 for k in e.vertices if mesh.vertices[k].co.z<-.65])
    if len(seam)<15:raise ValueError('NECK_PERIMETER_REQUIRED')
    arr=[]
    for j in range(n):
        t=2*pi*j/n;a=np.arctan2(seam[:,1],seam[:,0])
        w=np.exp(-((np.arctan2(np.sin(a-t),np.cos(a-t)))/.14)**2)
        zz=np.average(seam[:,2],weights=w);rr=np.average(np.hypot(seam[:,0],seam[:,1]),weights=w)
        arr.append((rr,zz))
    vs=[];fs=[]
    for i,(rx,ry,z) in enumerate(rings):
        for j in range(n):
            angle=2*pi*j/n;rs,zs=arr[j]
            x,y,zz=rx*cos(angle),.08+ry*sin(angle),z+.08*sin(angle)
            if i<3:
                r=rs+(.008,.028,.060)[i]
                x,y=r*cos(angle),r*sin(angle)
                zz=zs+(.14,.03,-.05)[i]
            elif i in (3,4,5):
                u=(i-2)/4
                x=(1-u)*(rs+.070)*cos(angle)+u*x
                y=(1-u)*(rs+.070)*sin(angle)+u*y
                zz=(1-u)*(zs-.07)+u*zz
            vs.append((x,y,zz))
            if i:
                a=(i-1)*n+j;b=(i-1)*n+(j+1)%n;fs.append((a,b,b+n,a+n))
    fs.append(tuple(reversed(range(n))));fs.append(tuple(range(len(vs)-n,len(vs))))
    m=bpy.data.meshes.new('Neutral tailor shoulder form');m.from_pydata(vs,[],fs);m.update()
    obj=bpy.data.objects.new(FORM,m);bpy.context.scene.collection.objects.link(obj);obj.parent=head
    for poly in m.polygons:poly.use_smooth=True
    mat=bpy.data.materials.new('Neutral fitting canvas');mat.use_nodes=True
    sh=mat.node_tree.nodes['Principled BSDF'];sh.inputs['Base Color'].default_value=(.063,.054,.043,1);sh.inputs['Roughness'].default_value=.93
    m.materials.append(mat);obj['purpose']='Removable shoulder fitting form. Replace with the final costumed body.'
    return obj

def edge_lengths(panel):
    differences=(np.diff(panel,axis=0),np.diff(panel,axis=1),panel[1:,1:]-panel[:-1,:-1],panel[1:,:-1]-panel[:-1,1:])
    return np.concatenate([np.linalg.norm(d,axis=-1).ravel() for d in differences])

def collisions(p,skin,form):
    faces=[(11*j+k,11*j+11+k,11*j+12+k,11*j+1+k) for j in range(77) for k in range(10)]
    cloth=BVHTree.FromPolygons(p.reshape(-1,3).tolist(),faces)
    return {name:sorted(set(a//10 for a,_ in cloth.overlap(other))) for name,other in [('head',skin),('form',form)]}

def apply(bpy,head,crown,root,parent,h,phase):
    if parent!=(root/'.runtime/factory-native/sikh552-rider-face-turban-c27-cascade-dress/scene.blend').resolve():raise ValueError('COTTON_GROOM_SOURCE')
    h.checked(parent,PARENT_HASH)
    corrected=phase!='cotton_material_path'
    filename={'garment_drape_finish':'cotton-bias-clear.npz','dressed_endpoint_review':'cotton-bias.npz'}.get(phase,'cotton-poses.npz')
    source=root/'results/sikh554-rider'/filename
    h.checked(source,"7448eff711235f2c98dbce4ecadb652d55bfbfd45ab2187f7d3b95455503f95c" if phase=="garment_drape_finish" else "381befd0b2d5e1cb9c3a88c24c24e64e79436dd9224e5bbbd174bd87d7baa9e8" if corrected else POSE_HASH)
    with np.load(source,allow_pickle=False) as data:poses=data['poses']
    if not 3<=len(poses)<=220 or poses.shape[1:]!=(78,11,3) or not np.isfinite(poses).all() or abs(poses).max()>4:raise ValueError('COTTON_POSE_DOMAIN')
    shoulder=stand(bpy,head)
    bpy.context.view_layer.update()
    sampled_field=None
    if corrected:
        import importlib.util
        from pathlib import Path
        spec=importlib.util.spec_from_file_location('cotton_contact',Path(__file__).with_name('sikh_rider_contact554.py'))
        contact=importlib.util.module_from_spec(spec);spec.loader.exec_module(contact)
        sampled_field=contact.sections(bpy,[head,shoulder])
        facial_bounds=contact.sections(bpy,[head]+[o for o in bpy.context.scene.objects if o.name.startswith(('Beard |','Moustache |')) and not o.hide_render])
        with np.load(source,allow_pickle=False) as dataset:original_angles=dataset['angles']
        original=poses[-1].copy()
        repaired,offset=contact.repair(poses,sampled_field)
        angles=original_angles+offset
        refined=[repaired[0]]
        metric=edge_lengths(original)
        def append_span(a,b,pa,pb):
            mid=(a+b)*.5
            if (edge_lengths((pa+pb)*.5)/metric).min()<.996:
                pm=contact.bend(original.astype(float),mid).astype('f')
                append_span(a,mid,pa,pm);append_span(mid,b,pm,pb)
            else:refined.append(pb)
        for i in range(len(angles)-1):append_span(angles[i],angles[i+1],repaired[i],repaired[i+1])
        poses=np.array(refined)
        if len(poses)>280:raise ValueError('COTTON_POSE_BUDGET')
    mesh=crown.data;keys=mesh.shape_keys
    raw=np.empty(len(mesh.vertices)*3,np.float32)
    keys.key_blocks[0].data.foreach_get('co',raw);raw=raw.reshape(-1,3)
    if not np.allclose(poses[:,0],raw[82:93],atol=.000001):raise ValueError('FIXED_SELVEGE')
    shared={tuple(e.vertices) for e in mesh.edges if (e.vertices[0]<CROWN_COUNT)!=(e.vertices[1]<CROWN_COUNT)}
    if len(shared)!=11:raise ValueError('DISCONNECTED_CROWN')
    cover=keys.key_blocks['Cover tucked above left ear']
    crown.shape_key_remove(cover);keys.use_relative=False
    frames=[]
    for i,p in enumerate(poses):
        name='Cover tucked above left ear' if i==len(poses)-1 else f'Cloth travel {i:03d}'
        key=keys.key_blocks[0] if i==0 else crown.shape_key_add(name=name,from_mix=False)
        raw[CROWN_COUNT:]=p[1:].reshape(-1,3)
        if i==0:mesh.vertices.foreach_set('co',raw.ravel())
        key.data.foreach_set('co',raw.ravel());key.interpolation='KEY_LINEAR'
        frames.append(key.frame)
    if min(np.diff(frames))<=0:raise ValueError('ABSOLUTE_POSE_ORDER')
    keys.eval_time=0.;mesh.update()
    crown['fixed_material554']=True;crown['construction']='One joined cotton strip. Use Shape Keys > Evaluation Time to move between the released shoulder drape and opposite-ear tuck.'
    crown['cover_time']=frames[-1]
    cloth_mat=material(bpy,corrected);mesh.materials.append(cloth_mat);mat_index=len(mesh.materials)-1
    panel_faces=list(mesh.polygons)[174*320:]
    uv=mesh.uv_layers.active
    for i,poly in enumerate(panel_faces):
        j,k=divmod(i,10);poly.material_index=mat_index;poly.use_smooth=True
        for l,(u,v) in zip(poly.loop_indices,((k/10,j/77),(k/10,(j+1)/77),((k+1)/10,(j+1)/77),((k+1)/10,j/77))):uv.data[l].uv=(u,v)
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get()
    body=BVHTree.FromObject(head,dg);bust=BVHTree.FromObject(shoulder,dg)
    intersections={str(i):collisions(p,body,bust) for i,p in enumerate(poses)}
    ref=edge_lengths(poses[-1])
    limits=[];center_lengths=[];breadths=[]
    for i,p in enumerate(poses):
        key=keys.key_blocks[i]
        actual=np.array([v.co[:] for v in list(key.data)[CROWN_COUNT:]],np.float32).reshape(77,11,3)
        if not np.array_equal(actual,p[1:]):raise ValueError('MISSING_NATIVE_POSE')
        for v in (p,(p+poses[min(i+1,len(poses)-1)])*.5):
            metrics=edge_lengths(v)/ref
            limits.append((metrics.min(),metrics.max()))
            center_lengths.append(float(np.linalg.norm(np.diff(v.mean(1),axis=0),axis=-1).sum()))
            breadths.append(float(np.linalg.norm(np.diff(v[39],axis=0),axis=1).sum()))
    low,high=float(np.min(limits)),float(np.max(limits))
    if low<.9958 or high>1.00015:raise ValueError('COTTON_MATERIAL_STRAIN')
    cam=bpy.context.scene.camera
    from mathutils import Vector
    target=Vector((-.09,0,-.53));cam.location=(-4.4,-9,.06);cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=5.85
    return dict(facial_surface=facial_bounds.round(4).tolist() if corrected else None,collider_surface=None if sampled_field is None else sampled_field.round(4).tolist(),absolute_pose_count=len(poses),native_shape_frames=frames,shared_attachment_edges=len(shared),material_edge_ratio=[low,high],
        material_centerline_range=[min(center_lengths),max(center_lengths)],breadth_range=[min(breadths),max(breadths)],shoulder_intersections=intersections,cloth_root=poses[0,0].mean(0).tolist(),released_tip=poses[0,-1].mean(0).tolist(),covered_tip=poses[-1,-1].mean(0).tolist())
