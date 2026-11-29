"""Static wardrobe fitting on the separately cleared hero groom."""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

COUNT=56175
BEARD='5d858ab614491c18776eed7614d0afa0aec24f7aee3838a1ec6d5e087de98d4d'
PATTERN='6a2b07d4a9725fe18d0cab33235f1b28a7d2bd3603b3b528d7ae646014a6ae0b'

def coordinates(key):
    xyz=np.empty(3*len(key.data),'f');key.data.foreach_get('co',xyz)
    return xyz.reshape(-1,3)

def place(mesh,key,panel,rest,seam=82):
    if panel.shape!=(78,11,3) or not np.isfinite(panel).all() or np.abs(panel).max()>5.6:
        raise ValueError('RIDER_COTTON_PATTERN')
    v=coordinates(key)
    if not np.allclose(v[seam:seam+11],panel[0],atol=1e-6):raise ValueError('RIDER_COTTON_SEAM')
    v[COUNT:]=panel[1:].reshape(-1,3);key.data.foreach_set('co',v.ravel())
    if rest:mesh.vertices.foreach_set('co',v.ravel())
    mesh.update()
    if not np.array_equal(coordinates(key)[COUNT:],panel[1:].astype('f').reshape(-1,3)):raise ValueError('RIDER_COTTON_READBACK')

def weave(bpy,mesh,cotton,root,h):
    m=cotton.material(bpy,True);mesh.materials.append(m)
    atlas=root/'results/sikh555-rider/indigo-weft.png';h.checked(atlas,'ede6df09c1390f0ccc27bec926d6fcc9d42fcc95819b334f80a39e8272ac4360')
    tree=m.node_tree;shader=tree.nodes['Principled BSDF']
    shader.inputs['Sheen Weight'].default_value=.029
    shader.inputs['Specular IOR Level'].default_value=.065
    dye=tree.nodes.new('ShaderNodeTexImage');dye.image=bpy.data.images.load(str(atlas));dye.image.pack()
    tree.links.new(dye.outputs['Color'],shader.inputs['Base Color'])
    yarn=tree.nodes.new('ShaderNodeBump');yarn.inputs['Distance'].default_value=.014;yarn.inputs['Strength'].default_value=.24
    tree.links.new(dye.outputs['Color'],yarn.inputs['Height']);tree.links.new(yarn.outputs[0],shader.inputs['Normal'])
    interlace=root/'results/sikh555-rider/fine-cotton-yarn.png'
    h.checked(interlace,'96f61682ef563db258cf564e8590e259c5ab166b271968b77ea832e19fcf7f9a')
    uv=tree.nodes.new('ShaderNodeTexCoord')
    repeat=tree.nodes.new('ShaderNodeVectorMath');repeat.operation='MULTIPLY'
    repeat.inputs[1].default_value=(22,56,1);tree.links.new(uv.outputs['UV'],repeat.inputs[0])
    thread=tree.nodes.new('ShaderNodeTexImage');thread.image=bpy.data.images.load(str(interlace))
    thread.image.colorspace_settings.name='Non-Color';thread.image.pack()
    tree.links.new(repeat.outputs[0],thread.inputs['Vector'])
    variation=tree.nodes.new('ShaderNodeMath');variation.operation='MULTIPLY_ADD'
    variation.inputs[1].default_value=.47;variation.inputs[2].default_value=.70
    tree.links.new(thread.outputs['Color'],variation.inputs[0])
    tint=tree.nodes.new('ShaderNodeMixRGB');tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1.
    tree.links.new(dye.outputs['Color'],tint.inputs[1]);tree.links.new(variation.outputs[0],tint.inputs[2])
    tree.links.new(tint.outputs[0],shader.inputs['Base Color'])
    # Thin dyed cotton scatters some of the illumination incident on its far
    # face. The shaded reverse still needs to carry the indigo dye and grain.
    transmit=tree.nodes.new('ShaderNodeBsdfTranslucent')
    tint_light=tree.nodes.new('ShaderNodeMixRGB');tint_light.blend_type='ADD'
    tint_light.inputs[0].default_value=.55;tint_light.inputs[2].default_value=(.025,.042,.088,1)
    tree.links.new(tint.outputs[0],tint_light.inputs[1]);tree.links.new(tint_light.outputs[0],transmit.inputs['Color'])
    fabric=tree.nodes.new('ShaderNodeMixShader');fabric.inputs[0].default_value=.26
    tree.links.new(shader.outputs[0],fabric.inputs[1]);tree.links.new(transmit.outputs[0],fabric.inputs[2])
    output=next(node for node in tree.nodes if node.type=='OUTPUT_MATERIAL')
    tree.links.new(fabric.outputs[0],output.inputs['Surface'])
    yarn.inputs['Distance'].default_value=.0010;yarn.inputs['Strength'].default_value=.44
    tree.links.new(thread.outputs['Color'],yarn.inputs['Height'])
    for i,poly in enumerate(list(mesh.polygons)[174*320:]):
        j,k=divmod(i,10);poly.material_index=len(mesh.materials)-1;poly.use_smooth=True
        uv=mesh.uv_layers.active.data
        for loop,coord in zip(poly.loop_indices,((k/10,j/77),(k/10,(j+1)/77),((k+1)/10,(j+1)/77),((k+1)/10,j/77))):uv[loop].uv=coord

def settle_on_shoulder(p,normal,t,body,form,cotton):
    """Drape the freely formed folds over the actual shoulder and collar."""
    p=p.astype(float);normal=normal.astype(float);lift=np.zeros((78,11))
    upper=np.clip((t-.24)/.15,0,1);normal[:,2]*=upper*upper*(3-2*upper)
    normal/=np.linalg.norm(normal,axis=1)[:,None]
    for j in range(1,78):
        d=Vector(normal[j])
        for k,v in enumerate(p[j]):
            start=Vector(v)+d*2.
            for surface in (body,form):
                hit=surface.ray_cast(start,-d,3.8)[0]
                if hit is None:continue
                correction=float((hit-Vector(v)).dot(d))+.025
                lift[j,k]=max(lift[j,k],correction)
    # Carry an obstacle displacement across nearby yarns and down the warp
    # so a single collar polygon cannot create a needle-shaped crease.
    together=np.clip((.40-t)/.16,0,1)[:,None]
    lift=(1-together)*lift+together*lift.max(axis=1)[:,None]
    smooth=lift.copy()
    for a in range(-4,5):
        for b in range(-2,3):
            move=np.roll(lift,(a,b),axis=(0,1))-.030*abs(a)-.045*abs(b)
            if a>0:move[:a]=0
            if a<0:move[a:]=0
            if b>0:move[:,:b]=0
            if b<0:move[:,b:]=0
            smooth=np.maximum(smooth,move)
    smooth[0]=0
    p+=smooth[:,:,None]*normal[:,None]
    for _ in range(14):
        hits=cotton.collisions(p,body,form)
        rows=sorted(set(hits['head']+hits['form']))
        if not rows:break
        bump=np.zeros(78)
        for j in rows:
            bump=np.maximum(bump,.021*np.exp(-((np.arange(78)-j-.5)/3.2)**2))
        bump[0]=0
        p+=bump[:,None,None]*normal[:,None]
    return p.astype('f')

def rear_seam(bpy,crown,loose):
    """Move the end to a real rear boundary edge without moving a crown vertex."""
    old=crown.data;keys=old.shape_keys
    poses=[(key.name,coordinates(key).copy(),key.value) for key in keys.key_blocks]
    if len(poses)!=2 or not keys.use_relative:raise ValueError('RIGHT_EAR_SEAM_REQUIRES_TWO_ENDPOINTS')
    rest=poses[0][1];edge=rest[:321]
    candidates=np.arange(12,77)
    centers=np.array([edge[k:k+11].mean(0) for k in candidates])
    # On this fitted head the forward point of the earlobe is just behind
    # y=0. Pick a continuous lower selvage at the posterior margin of the ear.
    valid=(centers[:,0]<-.53)&(centers[:,1]>.25)
    if not valid.any():raise ValueError('RIGHT_REAR_SELVEGE_MISSING:'+str(centers[::6].round(2)))
    cost=(centers[:,0]+.84)**2+4*(centers[:,1]-.44)**2+.17*(centers[:,2]+.25)**2
    k=int(candidates[np.where(valid,cost,np.inf).argmin()]);port=np.arange(k,k+11)
    seam=edge[port];offset=seam-rest[82:93]
    behind=loose.copy().astype(float)
    t=np.clip(np.arange(78)/25,0,1);fall=1-t*t*(3-2*t)
    behind+=fall[:,None,None]*offset[None,:,:]
    behind[0]=seam
    faces=[tuple(p.vertices) for p in old.polygons];start=174*320
    for i in range(start,start+10):
        faces[i]=tuple(k+(v-82) if 82<=v<93 else v for v in faces[i])
    mesh=bpy.data.meshes.new('Continuous wrapped cloth | rear right selvage')
    mesh.from_pydata(rest.tolist(),[],faces);mesh.update()
    if len(mesh.loops)!=len(old.loops):raise ValueError('CROWN_LOOP_ORDER')
    for mat in old.materials:mesh.materials.append(mat)
    for prop,dt in [('material_index','i'),('use_smooth','?')]:
        value=np.empty(len(old.polygons),dtype=dt)
        old.polygons.foreach_get(prop,value);mesh.polygons.foreach_set(prop,value)
    for uv in old.uv_layers:
        layer=mesh.uv_layers.new(name=uv.name);value=np.empty(2*len(uv.data),'f')
        uv.data.foreach_get('uv',value);layer.data.foreach_set('uv',value)
    crown.data=mesh
    for name,values,val in poses:
        key=crown.shape_key_add(name=name,from_mix=False);key.data.foreach_set('co',values.ravel());key.value=val
    crown['seam_start555']=k
    mesh.update()
    return behind.astype('f'),port.tolist()

def fit(bpy,head,crown,root,parent,h,phase,sibling):
    if phase=='garment_drape_finish':
        return sibling('sikh_rider_cover555').fit(bpy,head,crown,root,parent,h,sibling)
    cotton=sibling('sikh_rider_cotton554')
    if phase not in ('cotton_material_path','dressed_endpoint_review'):raise ValueError('RIDER_COTTON_PHASE')
    h.checked(parent,BEARD)
    source=root/'results/sikh554-rider/tailor-fit.npz';h.checked(source,PATTERN)
    with np.load(source,allow_pickle=False) as f:loose=f['loose']
    mesh=crown.data;key=mesh.shape_keys.key_blocks[0]
    base=coordinates(key);stand=cotton.stand(bpy,head)
    for v in list(stand.data.vertices)[-80:]:v.co.z-=2.30
    stand.data.update()
    if phase=='dressed_endpoint_review':
        source=root/'results/sikh555-rider/clavicle-hem.npz'
        h.checked(source,'10cdbccc12b53ed159c6f3e275c22d033471ee5fbfa293356fc069ccb0a1505d')
        with np.load(source,allow_pickle=False) as layout:loose=layout['p']
    # Size the cloth in its released state against the rider's nose-to-ear
    # route. Let the extra material fall down the front of the fitting form.
    t=np.linspace(0,1,len(loose));extra=np.clip((t-.51)/.49,0,1)
    extra=extra*extra*(3-2*extra)
    loose[:,:,2]-=1.25*extra[:,None]
    loose[:,:,1]-=.115*extra[:,None]
    loose,port=rear_seam(bpy,crown,loose)
    pattern=root/'results/sikh555-rider/supported-width.npz'
    h.checked(pattern,'b68ec0780a62b129d7eec16023fcca7cad9cbff3b9ac05dc29f2edc2e3d15c53')
    with np.load(pattern,allow_pickle=False) as data:measured=data['p'].copy()
    if not np.array_equal(measured[0],loose[0]):raise ValueError('FITTED_PATTERN_SELVAGE_CHANGED')
    # The same warp runs from the crown to the hem. Transverse pleats store
    # the breadth needed to bring the edge below the tip of the exposed beard.
    loose=measured
    mesh=crown.data;key=mesh.shape_keys.key_blocks[0]
    place(mesh,key,loose,True,port[0]);weave(bpy,mesh,cotton,root,h)
    crown['released_shoulder555']=True;crown['verified_groom']=BEARD
    bpy.context.view_layer.update()
    dg=bpy.context.evaluated_depsgraph_get();skin=BVHTree.FromObject(head,dg);form=BVHTree.FromObject(stand,dg)
    intersect=cotton.collisions(loose,skin,form)
    contact=sibling('sikh_rider_contact554')
    hair=contact.sections(bpy,[head]+[x for x in bpy.context.scene.objects if x.name.startswith(('Beard |','Moustache |')) and not x.hide_render])
    gaps=[float(form.find_nearest(Vector(p))[3]) for p in loose[25:68].reshape(-1,3)]
    fixed=sum((a<COUNT)!=(b<COUNT) for a,b in [tuple(e.vertices) for e in mesh.edges])
    if fixed!=11 or not np.array_equal(coordinates(key)[:COUNT],base[:COUNT]):raise ValueError('RIDER_COTTON_CROWN_CHANGED')
    hem=sibling('sikh_rider_rim555').turned_hem(bpy,crown,head)
    hem['left_temple_course']=sibling('sikh_rider_rim555').retaining_course(bpy,head,crown,root,h)
    bpy.context.view_layer.update()
    fit_surface=sibling('sikh_rider_cover555')
    with np.load(root/'results/sikh555-rider'/fit_surface.PATTERN_FILE,allow_pickle=False) as data:
        last_fit=data['q']
    outer=BVHTree.FromPolygons(base[:COUNT].tolist(),[tuple(p.vertices) for p in mesh.polygons[:174*320]])
    hem['guide_check']=fit_surface.measure_fold(bpy,last_fit,skin,outer)
    visibility=sibling('sikh_rider_seam555').visibility(bpy,head,crown)
    worst=max(visibility['worn_exposed'],key=lambda k:(visibility['worn_exposed'][k],visibility['crown_only'][k]))
    az,el=map(int,worst.split('/'));crown['pinna_worst_az']=az;crown['pinna_worst_el']=el
    return dict(temple_hem=hem,unchanged_actor_pinna=True,wear_visibility=visibility,root_port=port,root_positions=loose[0].tolist(),fitting_form=dict(vertices=[v.co[:] for v in stand.data.vertices],faces=[list(p.vertices) for p in stand.data.polygons]),facial_surface=hair.round(5).tolist(),released_tip=loose[-1].mean(0).tolist(),shared_attachment_edges=fixed,
        central_length=float(np.linalg.norm(np.diff(loose[:,5,:],axis=0),axis=1).sum()),
        mid_breadth=float(np.linalg.norm(np.diff(loose[39],axis=0),axis=1).sum()),released_collisions=intersect,shoulder_gap_min=float(min(gaps)),
        shoulder_gap_p10=float(np.quantile(gaps,.10)),cleared_beard=BEARD)
