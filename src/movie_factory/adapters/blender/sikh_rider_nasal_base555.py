"""Paired anatomical landmarks on the original solved front and oblique cameras."""
import json
import numpy as np

ORIGINAL_FACE = '.runtime/factory-native/sikh552-rider-face-turban-c21-cheek-dress/scene.blend'
ORIGINAL_FACE_HASH = '447a5175f08148379295378e8f2d23dfca4cd41746884a123954493aaa1c15eb'


def original_fit(bpy, head, root, handler):
    """Restore the source actor within a feathered nasal region for a matched control."""
    source_path = root / ORIGINAL_FACE
    handler.checked(source_path, ORIGINAL_FACE_HASH)
    with bpy.data.libraries.load(str(source_path), link=False) as (available, selected):
        if head.name not in available.objects:
            raise ValueError('Original fitted actor missing')
        selected.objects = [head.name]
    original = selected.objects[0]
    bpy.context.scene.collection.objects.link(original)
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    coords = lambda obj: np.array([v.co[:] for v in obj.evaluated_get(graph).data.vertices])
    points, target = coords(head), coords(original)
    mesh = head.data
    if points.shape != target.shape or not np.array_equal(
        [e.vertices[:] for e in mesh.edges], [e.vertices[:] for e in original.data.edges]
    ):
        raise ValueError('C21 and current FaceBuilder topology differ')
    if not np.allclose(np.array(head.matrix_world), np.array(original.matrix_world)):
        raise ValueError('Different head coordinate frames')
    def fade(t):
        t = np.clip(t, 0, 1)
        return t * t * (3 - 2*t)
    _, _, views, project = setup(bpy, head)
    u, v = project(views[0], target).T
    radius = np.hypot((u - 390)/55, (v - 361)/32)
    blend = fade((1.45-radius)/.45) * fade((-.73-target[:,1])/.20)
    if np.count_nonzero(blend == 1) < 30:
        raise ValueError('Insufficient sampled original tissue')
    basis = np.asarray([p.co[:] for p in mesh.shape_keys.key_blocks[0].data])
    k = head.shape_key_add(name='Actor | original fitted nasal tissue', from_mix=False)
    k.data.foreach_set('co', (basis + (target-points)*blend[:,None]).astype('f').ravel())
    k.value = 1

    donor = original.data.materials[0].node_tree
    tree = mesh.materials[0].node_tree
    def surface(tree):
        return next(n for n in tree.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output).inputs['Surface']
    copied = {}
    def clone(node):
        if node.name in copied:
            return copied[node.name]
        other = tree.nodes.new(node.bl_idname)
        copied[node.name] = other
        for name in ('distribution','subsurface_method','image','interpolation','extension','projection','uv_map',
                     'operation','blend_type','clamp_type','use_clamp','attribute_name','node_tree'):
            if hasattr(node,name):
                setattr(other,name,getattr(node,name))
        if node.type == 'VALTORGB':
            a,b = node.color_ramp,other.color_ramp
            b.interpolation = a.interpolation
            for i,stop in enumerate(a.elements):
                dest = b.elements[i] if i<2 else b.elements.new(stop.position)
                dest.position,dest.color = stop.position,stop.color
        for src, dst in zip(node.inputs, other.inputs):
            if src.is_linked:
                link = src.links[0]
                outputs = list(link.from_node.outputs)
                tree.links.new(clone(link.from_node).outputs[outputs.index(link.from_socket)],dst)
            elif hasattr(src,'default_value'):
                dst.default_value = src.default_value
        return other
    old_link = surface(donor).links[0]
    restored = clone(old_link.from_node).outputs[list(old_link.from_node.outputs).index(old_link.from_socket)]
    output = surface(tree)
    previous = output.links[0].from_socket
    attr = mesh.attributes.new('Original fit | nose restoration', 'FLOAT','POINT')
    attr.data.foreach_set('value',blend.astype('f').ravel())
    factor = tree.nodes.new('ShaderNodeAttribute')
    factor.attribute_name = attr.name
    mix = tree.nodes.new('ShaderNodeMixShader')
    mix.label = 'Original FaceBuilder surface in nasal region'
    tree.links.new(factor.outputs['Fac'],mix.inputs[0])
    tree.links.new(previous,mix.inputs[1])
    tree.links.new(restored,mix.inputs[2])
    tree.links.new(mix.outputs[0],output)
    bpy.data.objects.remove(original,do_unlink=True)
    bpy.context.view_layer.update()
    actual = coords(head)
    core = np.max(np.linalg.norm((actual-target)[blend==1],axis=1))
    outside = np.max(np.linalg.norm((actual-points)[blend==0],axis=1))
    if max(core,outside) > 1e-5:
        raise ValueError(f'Original restoration residual {core}, outside {outside}')
    return dict(native=ORIGINAL_FACE,sha256=ORIGINAL_FACE_HASH,source_nodes=list(copied),
                core_vertices=int(np.count_nonzero(blend==1)),core_error=float(core),outside_error=float(outside))

def setup(bpy,head):
    mesh=head.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    p=np.asarray([v.co[:] for v in mesh.vertices])
    world=np.asarray(head.matrix_world)
    views=json.loads(head['mf_fit_views'])
    def project(view,points):
        m=np.asarray(view['camera_world'])
        c=(points@world[:3,:3].T+world[:3,3]-m[:3,3])@m[:3,:3]
        f=-768*view['focal_mm']/(36*c[:,2])
        return np.stack((384+f*c[:,0],384-f*c[:,1]),axis=1)
    return p,world,views,project

def diagnose(bpy,head):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    p,world,views,project=setup(bpy,head)
    tree=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    inv=np.linalg.inv(world)
    out={}
    for view in views:
        name=view['source']
        m=np.asarray(view['camera_world'])
        origin=(inv@np.r_[m[:3,3],1.])[:3]
        f=768*view['focal_mm']/36.
        x0,y0,x1,y1=(330,338,447,402) if name=='fit-front.png' else (183,338,303,402)
        xyz=[];normals=[]
        for y in range(y0,y1,2):
            points=[];directions=[]
            for x in range(x0,x1,2):
                ray=inv[:3,:3]@m[:3,:3]@np.array([(x+.5-384)/f,(384-y-.5)/f,-1])
                pt,n,_,_=tree.ray_cast(Vector(origin),Vector(ray).normalized(),75)
                points.append(np.round(pt,6).tolist() if pt is not None else None)
                directions.append(np.round(n,4).tolist() if n is not None else None)
            xyz.append(points);normals.append(directions)
        out[name]=dict(bounds=[x0,y0,x1,y1],step=2,xyz=xyz,normals=normals)
    return out

REFLECTANCE_HASH='db8b35ac6628f8d4519983758ba1f69fd6a067b6519768cc07cb0b83b915b38f'

def fit_skin(bpy,head,root,h,continuous=False):
    """Bind the recovered reflectance to visible nasal tissue in the two fitted views."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    path=root/'results/sikh555-rider/paired-skin-reflectance.npz'
    digest=REFLECTANCE_HASH
    if continuous:
        path=root/'results/sikh555-rider/paired-skin-curve.npz'
        digest='72b4e0e6150ebe0f743c28cac4ce7bda54208733c2cb7ceca854fa34b1277edc'
    h.checked(path,digest)
    p,world,views,project=setup(bpy,head)
    inv=np.linalg.inv(world);mesh=head.data
    deps=bpy.context.evaluated_depsgraph_get()
    normals=np.asarray([v.normal[:] for v in head.evaluated_get(deps).data.vertices])
    surface=BVHTree.FromObject(head,deps)
    front,oblique=views
    if (front['source'],oblique['source'])!=('fit-front.png','fit-oblique.png'):raise ValueError('Changed camera order')
    u,v=project(front,p).T
    def ease(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    radius=np.hypot((u-392)/63.,(v-365)/46.)
    support=ease((1.25-radius)/.35)*ease((-.75-p[:,1])/.15)
    def confidence(view):
        cam=np.asarray(view['camera_world'])
        origin=(inv@np.r_[cam[:3,3],1])[:3]
        d=origin-p;length=np.linalg.norm(d,axis=1);d/=length[:,None]
        confidence=ease((np.sum(normals*d,axis=1)+.12)/.85)
        for idx in np.flatnonzero((support>.0001)&(confidence>0)):
            hit=surface.ray_cast(Vector(origin),Vector(-d[idx]),float(length[idx]+.02))[0]
            if hit is None:confidence[idx]=0.
            else:confidence[idx]*=ease((.075-np.linalg.norm(np.array(hit)-p[idx]))/.055)
        return confidence
    cf,co=confidence(front),confidence(oblique)
    overlap=co/(cf+co+1e-6)
    coverage=support*ease(np.maximum(cf,co)/.34)
    # In the front of the nasal base both nostrils are directly observable.
    # Away from the midline the oblique image supplies the lateral alar roll.
    mix_weight=np.where(cf>.15,overlap*(.45+.55*ease((p[:,0]+.04)/.18)),overlap)
    nt=mesh.materials[0].node_tree;bs=nt.nodes['Principled BSDF']
    previous=bs.inputs['Base Color'].links[0].from_socket
    def attribute(name,data,vector=False):
        attr=mesh.attributes.new(name,'FLOAT_VECTOR' if vector else 'FLOAT','POINT')
        attr.data.foreach_set('vector' if vector else 'value',data.astype('f').ravel())
        node=nt.nodes.new('ShaderNodeAttribute');node.attribute_name=attr.name
        return node.outputs['Vector' if vector else 'Fac']
    textures=[]
    with np.load(path,allow_pickle=False) as data:
        for ident,view in (('front',front),('oblique',oblique)):
            u,v=project(view,p).T;x0,y0,x1,y1=data[ident+'_region']
            coords=np.stack(((u-x0)/(x1-x0),1-(v-y0)/(y1-y0),0*u),axis=1)
            uv=attribute('Skin fit | '+ident+' coordinates',coords,True)
            values=data[ident].astype('f')/65535.;height,width,_=values.shape
            img=bpy.data.images.new('Rider | '+ident+' diffuse response',width,height,alpha=True,float_buffer=True)
            img.colorspace_settings.name='Non-Color'
            pix=np.ones((height,width,4),'f');pix[:,:,:3]=values[::-1]
            img.pixels.foreach_set(pix.ravel());img.pack()
            tex=nt.nodes.new('ShaderNodeTexImage');tex.image=img;tex.extension='EXTEND'
            nt.links.new(uv,tex.inputs[0]);textures.append(tex.outputs['Color'])
    blend=nt.nodes.new('ShaderNodeMixRGB');blend.label='Two camera tissue reconstruction'
    nt.links.new(attribute('Skin fit | oblique view support',mix_weight),blend.inputs[0])
    for i,texture in enumerate(textures,1):nt.links.new(texture,blend.inputs[i])
    final=nt.nodes.new('ShaderNodeMixRGB');final.label='Fitted nasal material'
    nt.links.new(attribute('Skin fit | nasal tissue',coverage),final.inputs[0])
    nt.links.new(previous,final.inputs[1]);nt.links.new(blend.outputs[0],final.inputs[2]);nt.links.new(final.outputs[0],bs.inputs['Base Color'])
    bpy.context.view_layer.update()
    return dict(photos=[v['source'] for v in views],visible_nasal_vertices=int(np.count_nonzero(coverage>.1)),geometry_changed=False)

def sculpt_base(bpy,head):
    """Round the underside of the central tip and lift the inferior alar roll."""
    p,_,_,_=setup(bpy,head)
    x,y,z=p.T
    # These centres are native tissue locations from both solved-camera ray
    # sections. Keep the nasal lumen, bridge, lateral cheeks and philtrum free.
    wing=np.exp(-1.35*(((abs(x)-.132)/.060)**2+((y+1.130)/.073)**2+((z+.078)/.050)**2))
    central=np.exp(-1.20*((x/.094)**2+((y+1.232)/.125)**2+((z+.078)/.052)**2))
    delta=np.zeros_like(p)
    delta[:,0]=np.tanh(x/.023)*(.015*central-.004*wing)
    delta[:,1]=-.022*central+.012*wing
    delta[:,2]=.030*wing+.006*central
    delta[np.linalg.norm(delta,axis=1)<.00008]=0.
    basis=np.array([q.co[:] for q in head.data.shape_keys.key_blocks[0].data])
    key=head.shape_key_add(name='Actor | rounded nasal base and alar return',from_mix=False)
    key.data.foreach_set('co',(basis+delta).astype('f').ravel());key.value=1.
    bpy.context.view_layer.update()
    return dict(max_form_offset=float(np.linalg.norm(delta,axis=1).max()),moved_vertices=int(np.count_nonzero(delta[:,2])),source='Both solved portrait sections')

def surface_gain(bpy,head,root,h,filename,digest):
    """Sample a continuous three-dimensional field fixed to rest tissue under face deformation."""
    path=root/'results/sikh555-rider'/filename;h.checked(path,digest)
    with np.load(path,allow_pickle=False) as data:
        lower=data['lower'];step=float(data['step']);gain=np.exp(data['log_gain'].astype('f')/13000)
    p,_,_,_=setup(bpy,head)
    nx,ny,nz=gain.shape
    field=np.clip((p-lower)/step,0,np.array(gain.shape)-1)
    attribute=head.data.attributes.new('Nasal tissue | registered residual','FLOAT_VECTOR','POINT')
    attribute.data.foreach_set('vector',field.astype('f').ravel())
    img=bpy.data.images.new('Rider | native nasal tissue field',nx,ny*nz,alpha=True,float_buffer=True)
    img.colorspace_settings.name='Non-Color'
    packed=np.ones((nz,ny,nx,4),'f');packed[:,:,:,:3]=gain.transpose(2,1,0)[:,:,:,None]
    img.pixels.foreach_set(packed.ravel());img.pack()
    nt=head.data.materials[0].node_tree;bs=nt.nodes['Principled BSDF']
    existing=bs.inputs['Base Color'].links[0].from_socket
    attr=nt.nodes.new('ShaderNodeAttribute');attr.attribute_name=attribute.name
    sep=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(attr.outputs['Vector'],sep.inputs[0])
    def math(op,v,w=None):
        node=nt.nodes.new('ShaderNodeMath');node.operation=op
        for i,item in enumerate((v,w)):
            if item is None:continue
            if isinstance(item,(int,float)):node.inputs[i].default_value=item
            else:nt.links.new(item,node.inputs[i])
        return node.outputs[0]
    x,y,z=sep.outputs
    sl=math('FLOOR',z);frac=math('FRACT',z)
    u=math('MULTIPLY',math('ADD',x,.5),1/nx)
    def layer(index):
        row=math('ADD',math('MULTIPLY',index,ny),math('ADD',y,.5))
        tex_v=math('MULTIPLY',row,1/(ny*nz))
        uv=nt.nodes.new('ShaderNodeCombineXYZ');nt.links.new(u,uv.inputs[0]);nt.links.new(tex_v,uv.inputs[1])
        tex=nt.nodes.new('ShaderNodeTexImage');tex.image=img;tex.extension='EXTEND'
        nt.links.new(uv.outputs[0],tex.inputs[0]);return tex.outputs['Color']
    blend=nt.nodes.new('ShaderNodeMixRGB')
    nt.links.new(frac,blend.inputs[0]);nt.links.new(layer(sl),blend.inputs[1]);nt.links.new(layer(math('MINIMUM',math('ADD',sl,1),nz-1)),blend.inputs[2])
    mix=nt.nodes.new('ShaderNodeMixRGB');mix.label='Two fitted cameras | one rest-space reflectance field'
    mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1.
    nt.links.new(existing,mix.inputs[1]);nt.links.new(blend.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],bs.inputs['Base Color'])
    bpy.context.view_layer.update()
    return dict(intrinsic_field=list(gain.shape),min_gain=float(gain.min()),max_gain=float(gain.max()),geometry_changed=False)

def native_tissue(bpy,head):
    """Restore a continuous, light-responsive alar surface and real recessed vestibules."""
    p,_,views,project=setup(bpy,head)
    x,y,z=p.T
    def smooth(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    # The medial walls project in both camera-section records. The interior
    # lies posterior to the lip of the ala; pulling that tissue in leaves
    # the mobile outer wing and the central columella continuous.
    lumen=np.exp(-1.45*(((abs(x)-.104)/.049)**2+((y+1.126)/.043)**2+((z+.048)/.029)**2))
    delta=np.column_stack((np.sign(x)*.002*lumen,.017*lumen,.012*lumen))
    delta[np.linalg.norm(delta,axis=1)<.00006]=0
    mesh=head.data;basis=np.array([q.co[:] for q in mesh.shape_keys.key_blocks[0].data])
    key=head.shape_key_add(name='Actor | nasal vestibules',from_mix=False)
    key.data.foreach_set('co',(basis+delta).astype('f').ravel());key.value=1.
    u,v=project(views[0],p).T
    band=np.hypot((u-391)/62,(v-369)/41)
    mask=smooth((1.40-band)/.43)*smooth((-.76-y)/.12)
    # Match the actual photo's surrounding complexion at the blend ring.
    # Pigmentation in the medial wall is warm and dark, with no rim line
    # or painted shadow across either the intervening sill or the tip.
    base=np.array([.475,.248,.152]);inner=np.array([.095,.041,.022])
    central=np.exp(-1.3*((x/.064)**2+((y+1.204)/.10)**2+((z+.081)/.039)**2))
    skin=base*(1+.14*central[:,None])
    depth=smooth(lumen/.82)
    colours=skin*(1-depth[:,None])+inner*depth[:,None]
    nt=mesh.materials[0].node_tree;bs=nt.nodes['Principled BSDF']
    def attr(name,kind,member,data,output):
        a=mesh.attributes.new(name,kind,'POINT')
        a.data.foreach_set(member,data.astype('f').ravel())
        node=nt.nodes.new('ShaderNodeAttribute');node.attribute_name=a.name;return node.outputs[output]
    coords=attr('Skin tissue | rest position','FLOAT_VECTOR','vector',p,'Vector')
    region=attr('Skin tissue | nasal envelope','FLOAT','value',mask,'Fac')
    albedo=attr('Skin tissue | melanin','FLOAT_COLOR','color',np.column_stack((colours,np.ones(len(p)))),'Color')
    grain=nt.nodes.new('ShaderNodeTexNoise');grain.inputs['Scale'].default_value=126.;grain.inputs['Detail'].default_value=2.
    nt.links.new(coords,grain.inputs['Vector'])
    scale=nt.nodes.new('ShaderNodeMath');scale.operation='MULTIPLY_ADD'
    nt.links.new(grain.outputs['Fac'],scale.inputs[0]);scale.inputs[1].default_value=.16;scale.inputs[2].default_value=.92
    weave=nt.nodes.new('ShaderNodeMixRGB');weave.blend_type='MULTIPLY';weave.inputs[0].default_value=1
    nt.links.new(albedo,weave.inputs[1]);nt.links.new(scale.outputs[0],weave.inputs[2])
    def merge(input_name,value):
        sock=bs.inputs[input_name];old=sock.links[0].from_socket if sock.links else None
        mix=nt.nodes.new('ShaderNodeMixRGB');mix.label='Native nasal tissue | '+input_name
        if old:nt.links.new(old,mix.inputs[1])
        else:
            v=sock.default_value
            mix.inputs[1].default_value=tuple(v) if hasattr(v,'__len__') and len(v)==4 else (v,v,v,1)
        if isinstance(value,(float,int)):mix.inputs[2].default_value=(value,value,value,1)
        else:nt.links.new(value,mix.inputs[2])
        nt.links.new(region,mix.inputs[0]);nt.links.new(mix.outputs[0],sock)
    merge('Base Color',weave.outputs[0]);merge('Subsurface Weight',.19);merge('Subsurface Scale',.046)
    merge('Roughness',.55)
    bpy.context.view_layer.update()
    return dict(maximum_form_change=float(np.max(np.linalg.norm(delta,axis=1))),recessed_tissue_vertices=int((lumen>.1).sum()),
                local_skin_vertices=int((mask>.3).sum()),skin_model='Light-responsive physical tissue and anatomically localized vestibules')

def restore_photographic_skin(bpy,head):
    """Put the original baked actor skin back on the corrected form."""
    mesh=head.data
    tree=mesh.materials[0].node_tree
    shader=tree.nodes['Principled BSDF']
    original=next(node for node in tree.nodes if node.type=='TEX_IMAGE' and node.image)
    if not original.image.packed_file:
        raise ValueError('Expected the embedded FaceBuilder skin bake')
    points,_,views,project=setup(bpy,head)
    u,v=project(views[0],points).T
    radius=np.hypot((u-391)/70,(v-365)/52)
    blend=np.clip((1.65-radius)/.44,0,1)*np.clip((-.68-points[:,1])/.18,0,1)
    mask=mesh.attributes.new('Original portrait | nasal skin','FLOAT','POINT')
    mask.data.foreach_set('value',(blend*blend*(3-2*blend)).astype('f'))
    attr=tree.nodes.new('ShaderNodeAttribute');attr.attribute_name=mask.name
    mix=tree.nodes.new('ShaderNodeMixRGB');mix.label='Original photographic complexion'
    tree.links.new(shader.inputs['Base Color'].links[0].from_socket,mix.inputs[1])
    tree.links.new(original.outputs['Color'],mix.inputs[2])
    tree.links.new(attr.outputs['Fac'],mix.inputs[0])
    tree.links.new(mix.outputs[0],shader.inputs['Base Color'])
    bpy.context.view_layer.update()
    return dict(photographic_skin=original.image.name,affected_vertices=int((blend>.01).sum()),geometry_changed=False)

def thin_skin_lighting(bpy,head):
    """Allow light to wrap through the projecting tip and lower alar walls."""
    p,_,_,_=setup(bpy,head)
    x,y,z=p.T
    # The captured skin already contains its own shadow. On the thin projecting
    # tissue, average its incident light over a wider angular range. The
    # vestibules remain occluded and all light still comes from the scene.
    def smooth(t):
        t=np.clip(t,0,1)
        return t*t*(3-2*t)
    width=smooth((.216-abs(x))/.080)
    depth=smooth((-1.034-y)/.121)
    height=smooth((.026-z)/.066)*smooth((z+.161)/.060)
    wall=width*depth*height
    tree=head.data.materials[0].node_tree
    bs=tree.nodes['Principled BSDF']
    mask=head.data.attributes.new('Nasal sill | thin cartilage','FLOAT','POINT')
    mask.data.foreach_set('value',wall.astype('f'))
    weight=tree.nodes.new('ShaderNodeAttribute');weight.attribute_name=mask.name
    geometry=tree.nodes.new('ShaderNodeNewGeometry')
    # Head-local frontal direction, transported with the character.
    direct=tree.nodes.new('ShaderNodeVectorTransform')
    direct.vector_type='NORMAL';direct.convert_from='OBJECT';direct.convert_to='WORLD'
    direct.inputs[0].default_value=(0.,-.99,-.10)
    mix=tree.nodes.new('ShaderNodeMixRGB');mix.inputs[0].default_value=.78
    tree.links.new(geometry.outputs['Normal'],mix.inputs[1]);tree.links.new(direct.outputs[0],mix.inputs[2])
    broad=tree.nodes.new('ShaderNodeBsdfDiffuse')
    tree.links.new(mix.outputs[0],broad.inputs['Normal']);broad.inputs['Roughness'].default_value=.36
    # Keep the photographed skin visible. Lift only the baked-in shadow on
    # the thin skin using the same pigment and live light, never an emission.
    pigment=bs.inputs['Base Color'].links[0].from_socket
    lifted=tree.nodes.new('ShaderNodeGamma');lifted.inputs['Gamma'].default_value=.68
    tree.links.new(pigment,lifted.inputs['Color']);tree.links.new(lifted.outputs[0],broad.inputs['Color'])
    skin=tree.nodes.new('ShaderNodeMixShader');skin.label='Thin cartilage | broad incident light'
    output=next(n for n in tree.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output)
    tree.links.new(output.inputs['Surface'].links[0].from_socket,skin.inputs[1])
    tree.links.new(broad.outputs[0],skin.inputs[2]);tree.links.new(weight.outputs['Fac'],skin.inputs[0])
    tree.links.new(skin.outputs[0],output.inputs['Surface'])
    return dict(shading_vertices=int((wall>.05).sum()),geometry_changed=False,emission=False)

def columellar_roll(bpy,head):
    """Reshape the physical roll between tip and philtrum from a native sagittal section."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    p,_,_,_=setup(bpy,head)
    surface=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    levels=np.array([-.160,-.140,-.120,-.104,-.091,-.079,-.066,-.050,-.034,-.017,0.,.025,.05])
    depths=[]
    for level in levels:
        point=surface.ray_cast(Vector((0.,-2.,level)),Vector((0.,1.,0.)),1.2)[0]
        if point is None:raise ValueError('Nasal midline section has no surface')
        depths.append(point.y)
    # Keep the upper tip and entrance to the philtrum. Rotate a short length
    # of the bulb from a horizontal shelf into a rounded, forward-facing sill.
    target=np.array([depths[0],depths[1],-1.173,-1.211,-1.259,-1.285,
                     -1.291,-1.299,-1.305,-1.323,depths[-3],depths[-2],depths[-1]])
    x,y,z=p.T
    t=np.clip((.082-np.abs(x))/.054,0,1)
    facing=np.clip((-1.070-y)/.090,0,1)
    off=np.interp(z,levels,target-np.asarray(depths),left=0.,right=0.)
    dy=off*t*t*(3-2*t)*facing*facing*(3-2*facing)
    if np.max(abs(dy))>.090:raise ValueError('Sagittal repair exceeds its local envelope')
    basis=np.array([v.co[:] for v in head.data.shape_keys.key_blocks[0].data])
    basis[:,1]+=dy
    key=head.shape_key_add(name='Actor | columella and tip roll',from_mix=False)
    key.data.foreach_set('co',basis.astype('f').ravel());key.value=1
    bpy.context.view_layer.update()
    return dict(section_z=levels.tolist(),before_depth=depths,target_depth=target.tolist(),
                max_form_change=float(np.max(abs(dy))),affected_vertices=int((abs(dy)>.001).sum()))

def scatter_at_sill(bpy,head):
    """Use true subsurface transport on the tip without illuminating the nostril interiors."""
    p,_,_,_=setup(bpy,head);x,y,z=p.T
    def smooth(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    outer=smooth((.238-abs(x))/.060)*smooth((-.985-y)/.09)*smooth((.12-z)/.08)*smooth((z+.21)/.085)
    vestibule=np.exp(-2*(((abs(x)-.102)/.050)**2+((y+1.125)/.051)**2+((z+.057)/.045)**2))
    weight=outer*(1.-.93*vestibule)
    tree=head.data.materials[0].node_tree;bs=tree.nodes['Principled BSDF']
    attr=head.data.attributes.new('Epidermis | projecting nasal tissue','FLOAT','POINT')
    attr.data.foreach_set('value',weight.astype('f'))
    factor=tree.nodes.new('ShaderNodeAttribute');factor.attribute_name=attr.name
    layer=tree.nodes.new('ShaderNodeBsdfPrincipled')
    layer.label='Thin skin | measured head-scale diffusion';layer.subsurface_method='RANDOM_WALK'
    layer.inputs['Subsurface Weight'].default_value=1.
    layer.inputs['Subsurface Radius'].default_value=(1.,.76,.58)
    layer.inputs['Subsurface Scale'].default_value=.145
    layer.inputs['Roughness'].default_value=.58
    layer.inputs['Specular IOR Level'].default_value=.24
    pigment=tree.nodes.new('ShaderNodeGamma');pigment.inputs['Gamma'].default_value=.71
    tree.links.new(bs.inputs['Base Color'].links[0].from_socket,pigment.inputs[0])
    tree.links.new(pigment.outputs[0],layer.inputs['Base Color'])
    output=next(n for n in tree.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output)
    mix=tree.nodes.new('ShaderNodeMixShader')
    tree.links.new(output.inputs['Surface'].links[0].from_socket,mix.inputs[1])
    tree.links.new(factor.outputs['Fac'],mix.inputs[0]);tree.links.new(layer.outputs[0],mix.inputs[2])
    tree.links.new(mix.outputs[0],output.inputs['Surface'])
    return dict(physical_scale=.145,maximum_weight=float(weight.max()),affected_vertices=int((weight>.05).sum()),emission=False)

def locate_vestibules(bpy,head):
    """Set the scattering fraction on exterior tissue between the real nasal openings."""
    p,_,views,project=setup(bpy,head)
    u,v=project(views[0],p).T
    def ease(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    # The two aperture outlines were located independently in the original
    # front fit. Transfer their registration to the native skin, so the
    # material remains independent of the camera once fitted.
    lumen=np.zeros(len(p))
    for cx,cy,slope in ((359.4,376.,.040),(421.,376.,-.073)):
        r=np.hypot((u-cx)/18.,(v-cy-slope*(u-cx))/5.9)
        lumen=np.maximum(lumen,ease((1.35-r)/.55))
    # The lower sill needs both diffuse surface return and subsurface light.
    # The upper bulb has thicker skin and retains the photographic finish.
    sill=ease((v-357.)/19.)*ease((415.-v)/14.)
    fraction=(.065+.48*sill)*(1.-.985*lumen)
    data=head.data.attributes['Epidermis | projecting nasal tissue'].data
    high=np.empty(len(data),'f');data.foreach_get('value',high)
    data.foreach_set('value',(high*fraction).astype('f'))
    bpy.context.view_layer.update()
    return dict(maximum_fraction=float(fraction.max()),aperture_vertices=int((lumen>.5).sum()),
                central_sill_fraction=.545,original_diffuse_preserved=True)

def turn_alar_sill(bpy,head,root,h):
    """Round the upper alar rim into its corners and bring the lower sill forward."""
    p,_,views,project=setup(bpy,head);x,y,z=p.T
    u,v=project(views[0],p).T
    def ease(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    ax=np.abs(x)
    span=ease((ax-.037)/.032)*ease((.207-ax)/.036)
    front=ease((-1.023-y)/.1)
    upper=np.exp(-((z+.035)/.026)**2)*span*front
    corner=np.clip((ax-.105)/.058,-1.,1.)**2
    lower=np.exp(-((z+.081)/.026)**2-((ax-.105)/.070)**2)*front
    delta=np.zeros_like(p)
    delta[:,0]=-np.sign(x)*upper*np.clip((ax-.116)/.056,0,1)*.013
    delta[:,1]=-.012*upper-.032*lower
    delta[:,2]=-(.004+.024*corner)*upper+.014*lower
    basis=np.array([v.co[:] for v in head.data.shape_keys.key_blocks[0].data])
    key=head.shape_key_add(name='Actor | alar corner turn and lower sill',from_mix=False)
    key.data.foreach_set('co',(basis+delta).astype('f').ravel());key.value=1.
    # Borrow texture from directly above the same anatomical patch. Only the
    # exterior alar roll is retextured; keep the lumen itself and the skin
    # leading out to the cheek. The material follows the corrected surface.
    skin=root/'.runtime/art-direction/sikh552-head/guides/fit-front.png'
    h.checked(skin,'6ba8178b2cf91566158ad7d9290ecec00be44f1c9fa7e214f1fe158d66b68416')
    aperture=np.zeros(len(p))
    for cx,sl in ((359.4,.040),(421.,-.073)):
        radius=np.hypot((u-cx)/15.8,(v-375.8-sl*(u-cx))/4.9)
        aperture=np.maximum(aperture,ease((1.16-radius)/.44))
    center=np.exp(-1.4*((x/.048)**2+((z+.083)/.043)**2))*ease((-1.13-y)/.05)
    mask=np.clip(.71*upper+.50*lower+.40*center,0,.74)*(1-aperture)
    mesh=head.data
    tree=mesh.materials[0].node_tree
    def attr(name,kind,member,data,output):
        a=mesh.attributes.new(name,kind,'POINT');a.data.foreach_set(member,data.astype('f').ravel())
        n=tree.nodes.new('ShaderNodeAttribute');n.attribute_name=a.name
        return n.outputs[output]
    coords=np.stack((u/768.,1-(v-17.)/768.,0*u),axis=1)
    uv=attr('Alar roll | adjacent actor skin','FLOAT_VECTOR','vector',coords,'Vector')
    w=attr('Alar roll | photographic rim replacement','FLOAT','value',mask,'Fac')
    sample=tree.nodes.new('ShaderNodeTexImage');sample.image=bpy.data.images.load(str(skin),check_existing=True)
    sample.image.pack();tree.links.new(uv,sample.inputs[0])
    bs=tree.nodes['Principled BSDF'];prior=bs.inputs['Base Color'].links[0].from_socket
    mix=tree.nodes.new('ShaderNodeMixRGB');mix.label='Alar roll and columella | adjacent complexion'
    tree.links.new(w,mix.inputs[0]);tree.links.new(prior,mix.inputs[1]);tree.links.new(sample.outputs[0],mix.inputs[2])
    # Both the studio skin and the subsurface layer must see the same new pigment.
    for link in list(prior.links):
        if link.to_node!=mix and (link.to_node==bs or link.to_node.type=='GAMMA'):
            tree.links.new(mix.outputs[0],link.to_socket)
    bpy.context.view_layer.update()
    return dict(maximum_native_offset=float(np.linalg.norm(delta,axis=1).max()),
                corrected_rim_vertices=int((mask>.1).sum()),protected_lumen_vertices=int((aperture>.8).sum()))

def seat_alar_roll(bpy,head):
    """Keep the measured arc and leave a recessed lining in both fitted views."""
    mesh=head.data;key=mesh.shape_keys.key_blocks['Actor | alar corner turn and lower sill']
    key.value=0.;bpy.context.view_layer.update()
    p,_,_,_=setup(bpy,head);x,y,z=p.T;ax=np.abs(x)
    def ease(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    lower=np.exp(-((z+.081)/.026)**2-((ax-.105)/.070)**2)*ease((-1.023-y)/.1)
    basis=np.array([v.co[:] for v in mesh.shape_keys.key_blocks[0].data])
    delta=np.array([v.co[:] for v in key.data])-basis
    delta[:,1]+=.020*lower
    delta[:,2]-=.008*lower
    key.data.foreach_set('co',(basis+delta).astype('f').ravel());key.value=.60
    bpy.context.view_layer.update()
    points,_,views,project=setup(bpy,head)
    u,v=project(views[0],points).T
    opening=np.zeros(len(p))
    for cx,sl in ((359.4,.04),(421.,-.073)):
        r=np.hypot((u-cx)/16.8,(v-375.5-sl*(u-cx))/5.5)
        opening=np.maximum(opening,ease((1.34-r)/.50))
    ou,ov=project(views[1],points).T
    offset=ou-251.8
    line=373.7+.0095*offset*offset-.071*offset
    r=np.hypot(offset/23.2,(ov-line)/5.3)
    opening=np.maximum(opening,ease((1.40-r)/.52))
    # A second camera reveals the lining behind the near alar roll that
    # the frontal reference cannot see. Limit the transfer to recessed
    # physical tissue so a projected opening cannot darken the outer tip.
    inner=ease((points[:,1]+1.212)/.068)*ease((ax-.033)/.032)*ease((.200-ax)/.040)
    lumen=opening*inner
    for name,scale in (('Alar roll | photographic rim replacement',.989),
                       ('Epidermis | projecting nasal tissue',.97)):
        data=mesh.attributes[name].data;old=np.empty(len(p),'f');data.foreach_get('value',old)
        data.foreach_set('value',(old*(1-scale*lumen)).astype('f'))
    tree=mesh.materials[0].node_tree;bs=tree.nodes['Principled BSDF']
    base=bs.inputs['Base Color'].links[0].from_socket
    attr=mesh.attributes.new('Alar lumen | two view interior','FLOAT','POINT')
    attr.data.foreach_set('value',(.64*lumen).astype('f'))
    marker=tree.nodes.new('ShaderNodeAttribute');marker.attribute_name=attr.name
    tint=tree.nodes.new('ShaderNodeMixRGB');tint.blend_type='MULTIPLY'
    tint.inputs[2].default_value=(.36,.31,.30,1)
    tree.links.new(marker.outputs['Fac'],tint.inputs[0]);tree.links.new(base,tint.inputs[1])
    for link in list(base.links):
        if link.to_node!=tint and (link.to_node==bs or link.to_node.type=='GAMMA'):
            tree.links.new(tint.outputs[0],link.to_socket)
    bpy.context.view_layer.update()
    return dict(upper_roll_fraction=key.value,protected_lumen_vertices=int((lumen>.45).sum()),
                deepest_form_change=float(.60*np.max(np.linalg.norm(delta,axis=1))))

def register_medial_lining(bpy,head,root,h):
    """Use the camera that actually sees the inner edge of the near nostril."""
    p,_,views,project=setup(bpy,head)
    mirrored=p.copy();mirrored[:,0]=abs(mirrored[:,0])
    u,v=project(views[1],mirrored).T
    def ease(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    # In the solved frontal camera the central divider occludes this part
    # of the vestibule. The oblique section exposes the turn all the way
    # from the medial lining to the side of the ala.
    footprint=np.hypot((u-249.)/36.,(v-376.)/15.)
    w=ease((1.55-footprint)/.50)*ease((abs(p[:,0])-.022)/.027)*ease((-.965-p[:,1])/.12)
    mesh=head.data;tree=mesh.materials[0].node_tree
    def marker(name,kind,member,data,output):
        a=mesh.attributes.new(name,kind,'POINT');a.data.foreach_set(member,data.astype('f').ravel())
        n=tree.nodes.new('ShaderNodeAttribute');n.attribute_name=a.name;return n.outputs[output]
    uv=marker('Vestibular lining | solved camera','FLOAT_VECTOR','vector',np.column_stack((u/768.,1-v/768.,0*u)),'Vector')
    support=marker('Vestibular lining | exposed tissue','FLOAT','value',w,'Fac')
    path=root/'.runtime/art-direction/sikh552-head/guides/fit-oblique.png'
    h.checked(path,'54e188798ea6434664a5aedd2a743cce6bd647381821d829e44f8a647ac57e40')
    tex=tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(path),check_existing=True)
    tex.image.pack();tree.links.new(uv,tex.inputs['Vector'])
    pigment=tree.nodes.new('ShaderNodeGamma');pigment.inputs['Gamma'].default_value=.78
    tree.links.new(tex.outputs['Color'],pigment.inputs['Color'])
    bs=tree.nodes['Principled BSDF']
    old=bs.inputs['Base Color'].links[0].from_socket
    mix=tree.nodes.new('ShaderNodeMixRGB');mix.label='Photographic medial lining'
    tree.links.new(support,mix.inputs[0]);tree.links.new(old,mix.inputs[1]);tree.links.new(pigment.outputs[0],mix.inputs[2])
    for link in list(old.links):
        if link.to_node!=mix and (link.to_node==bs or link.to_node.type=='GAMMA'):
            tree.links.new(mix.outputs[0],link.to_socket)
    # Dense external skin scatters light, an open vestibule does not.
    # Use the photographic border at texture resolution instead of
    # interpolating the opening across a handful of mesh vertices.
    red=tree.nodes.new('ShaderNodeSeparateColor');tree.links.new(tex.outputs['Color'],red.inputs[0])
    aperture=tree.nodes.new('ShaderNodeMapRange');aperture.interpolation_type='SMOOTHERSTEP'
    aperture.inputs['From Min'].default_value=.009;aperture.inputs['From Max'].default_value=.115
    aperture.inputs['To Min'].default_value=.01;aperture.inputs['To Max'].default_value=1.
    tree.links.new(red.outputs[0],aperture.inputs[0])
    control=tree.nodes.new('ShaderNodeMixRGB');control.blend_type='MULTIPLY'
    output=next(n for n in tree.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output)
    transport=output.inputs['Surface'].links[0].from_node
    if transport.type!='MIX_SHADER':raise ValueError('Missing calibrated nasal transport')
    existing=transport.inputs[0].links[0].from_socket
    tree.links.new(support,control.inputs[0]);tree.links.new(existing,control.inputs[1])
    tree.links.new(aperture.outputs[0],control.inputs[2]);tree.links.new(control.outputs[0],transport.inputs[0])
    return dict(source=path.name,registered_vertices=int((w>.1).sum()),geometry_changed=False)

def fair_fitted_base(bpy,head,root,h):
    """Fair the accumulated deformation on the actor topology, then re-register the skin."""
    mesh=head.data
    p,_,_,_=setup(bpy,head)
    keys=mesh.shape_keys.key_blocks
    basis=np.array([v.co[:] for v in keys[0].data])
    names=('registered tip and alar margins','soft far alar wall','far alar contour return',
           'rounded nasal base and alar return','nasal vestibules','columella and tip roll',
           'alar corner turn and lower sill')
    offsets=np.zeros_like(basis)
    included=[]
    for name in names:
        key=keys.get('Actor | '+name)
        if key and key.value:
            offsets+=key.value*(np.array([v.co[:] for v in key.data])-basis)
            included.append(name)
    if len(included)<5:raise ValueError('Incomplete local sculpt history')
    edges=np.array([e.vertices[:] for e in mesh.edges])
    a,b=np.concatenate((edges,edges[:,::-1])).T
    original=p-offsets
    weights=1./np.maximum(.005,np.linalg.norm(original[a]-original[b],axis=1))
    den=np.maximum(1.,np.bincount(a,weights=weights,minlength=len(p)))[:,None]
    def laplace(points):
        return np.stack([np.bincount(a,weights=weights*col[b],minlength=len(p)) for col in points.T],axis=1)/den-points
    smooth=offsets.copy()
    for _ in range(25):smooth+=.54*laplace(smooth)
    surface=original+.16*offsets+.84*smooth
    # Remove isolated changes of slope while retaining the closed mesh and
    # the original alar volume at the boundary of the fairing region.
    for _ in range(4):
        surface+=.45*laplace(surface)
        surface-=.30*laplace(surface)
    def ease(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    x,y,z=p.T
    area=ease((.235-abs(x))/.072)*ease((-.975-y)/.109)*ease((.07-z)/.045)*ease((z+.173)/.046)
    delta=(surface-p)*area[:,None]
    limit=np.linalg.norm(delta,axis=1)
    delta*=np.minimum(1.,.044/np.maximum(limit,1e-12))[:,None]
    key=head.shape_key_add(name='Actor | continuous nasal base',from_mix=False)
    key.data.foreach_set('co',(basis+delta).astype('f').ravel());key.value=1.
    bpy.context.view_layer.update()
    p,_,views,project=setup(bpy,head)
    mirror=p.copy();mirror[:,0]=abs(mirror[:,0])
    uo,vo=project(views[1],mirror).T
    mesh.attributes['Vestibular lining | solved camera'].data.foreach_set(
        'vector',np.column_stack((uo/768.,1-vo/768.,0*uo)).astype('f').ravel())
    u,v=project(views[0],p).T
    face_uv=mesh.attributes.new('Nasal base | original front','FLOAT_VECTOR','POINT')
    face_uv.data.foreach_set('vector',np.column_stack((u/768.,1-v/768.,0*u)).astype('f').ravel())
    front=mesh.attributes.new('Nasal base | frontal tissue','FLOAT','POINT')
    front.data.foreach_set('value',(.95-.83*ease((abs(p[:,0])-.064)/.067)).astype('f'))
    tree=mesh.materials[0].node_tree;mix=next(n for n in tree.nodes if n.label=='Photographic medial lining')
    grade=mix.inputs[2].links[0].from_node
    oblique=grade.inputs['Color'].links[0].from_socket
    path=root/'.runtime/art-direction/sikh552-head/guides/fit-front.png'
    h.checked(path,'6ba8178b2cf91566158ad7d9290ecec00be44f1c9fa7e214f1fe158d66b68416')
    tex=tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(path),check_existing=True)
    tex.image.pack()
    def attr(name):
        n=tree.nodes.new('ShaderNodeAttribute');n.attribute_name=name;return n
    tree.links.new(attr('Nasal base | original front').outputs['Vector'],tex.inputs[0])
    pigment=tree.nodes.new('ShaderNodeMixRGB')
    tree.links.new(attr(front.name).outputs['Fac'],pigment.inputs[0])
    tree.links.new(oblique,pigment.inputs[1]);tree.links.new(tex.outputs[0],pigment.inputs[2])
    tree.links.new(pigment.outputs[0],grade.inputs['Color']);grade.inputs['Gamma'].default_value=.70
    soft=tree.nodes.new('ShaderNodeMixRGB');soft.inputs[0].default_value=.054
    soft.inputs[2].default_value=(.32,.145,.079,1)
    tree.links.new(grade.outputs[0],soft.inputs[1]);tree.links.new(soft.outputs[0],mix.inputs[2])
    bpy.context.view_layer.update()
    return dict(faired_keys=included,maximum_offset=float(np.max(np.linalg.norm(delta,axis=1))),
                native_topology_preserved=True,affected_vertices=int((limit*area>.001).sum()))

def resolve_camera_occlusion(bpy,head):
    """Assign the observed medial lining to the oblique camera at texture resolution."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    p,world,views,project=setup(bpy,head)
    mesh=head.data;tree=mesh.materials[0].node_tree
    surface=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    uvfront=mesh.attributes['Nasal base | frontal tissue'].data
    weights=np.empty(len(p),'f');uvfront.foreach_get('value',weights)
    mir=p.copy();mir[:,0]=abs(mir[:,0])
    inv=np.linalg.inv(world)
    origins=[(inv@np.r_[np.asarray(v['camera_world'])[:3,3],1])[:3] for v in views]
    active=(abs(p[:,0])<.25)&(p[:,1]<-.98)&(p[:,2]>-.17)&(p[:,2]<.07)
    def visible(origin,point):
        direction=point-origin;dist=np.linalg.norm(direction)
        hit=surface.ray_cast(Vector(origin),Vector(direction/dist),dist+.025)[0]
        return hit is not None and np.linalg.norm(np.asarray(hit)-point)<.019
    excluded_front=excluded_oblique=0
    for i in np.flatnonzero(active):
        front=visible(origins[0],p[i]);side=visible(origins[1],mir[i])
        if side and not front:weights[i]=0.;excluded_front+=1
        elif front and not side:weights[i]=1.;excluded_oblique+=1
    uvfront.foreach_set('value',weights)
    # Colour ownership can change within a single polygon at the lip of a
    # cavity. Use the registered oblique UV per pixel through that opening.
    y,x=np.mgrid[:256,:256]
    u=x*3.+1.5;v=768.-(y*3.+1.5)
    r=np.hypot((u-239.)/18.,(v-375.)/10.)
    band=np.clip((1.95-r)/.71,0,1);band=band*band*(3-2*band)
    alpha=np.ones((256,256,4),'f');alpha[:,:,:3]=band[:,:,None]
    image=bpy.data.images.new('Medial lining | observed camera footprint',256,256,alpha=True,float_buffer=True)
    image.colorspace_settings.name='Non-Color';image.pixels.foreach_set(alpha.ravel());image.pack()
    tex=tree.nodes.new('ShaderNodeTexImage');tex.image=image;tex.extension='CLIP'
    coord=next(n for n in tree.nodes if n.type=='ATTRIBUTE' and n.attribute_name=='Vestibular lining | solved camera')
    tree.links.new(coord.outputs['Vector'],tex.inputs['Vector'])
    # Keep the frontal source on the central columella and philtrum.
    tissue=np.clip((abs(p[:,0])-.025)/.020,0,1)*np.clip((p[:,1]+1.32)/.060,0,1)
    row=mesh.attributes.new('Medial lining | cavity side','FLOAT','POINT');row.data.foreach_set('value',tissue.astype('f'))
    marker=tree.nodes.new('ShaderNodeAttribute');marker.attribute_name=row.name
    amount=tree.nodes.new('ShaderNodeMath');amount.operation='MULTIPLY'
    tree.links.new(tex.outputs['Color'],amount.inputs[0]);tree.links.new(marker.outputs['Fac'],amount.inputs[1])
    keep=tree.nodes.new('ShaderNodeMath');keep.operation='SUBTRACT';keep.inputs[0].default_value=1.
    tree.links.new(amount.outputs[0],keep.inputs[1])
    front_node=next(n for n in tree.nodes if n.type=='ATTRIBUTE' and n.attribute_name=='Nasal base | frontal tissue')
    donor=front_node.outputs['Fac'].links[0].to_socket
    use=tree.nodes.new('ShaderNodeMath');use.operation='MULTIPLY'
    tree.links.new(front_node.outputs['Fac'],use.inputs[0]);tree.links.new(keep.outputs[0],use.inputs[1]);tree.links.new(use.outputs[0],donor)
    # The oblique camera supplies the actual colour of the medial lining.
    # Avoid filling the newly exposed aperture with the outer skin tint.
    final=next(n for n in tree.nodes if n.label=='Photographic medial lining')
    soften=final.inputs[2].links[0].from_node
    strength=tree.nodes.new('ShaderNodeMath');strength.operation='MULTIPLY_ADD'
    tree.links.new(keep.outputs[0],strength.inputs[0]);strength.inputs[1].default_value=.045;strength.inputs[2].default_value=.009
    tree.links.new(strength.outputs[0],soften.inputs[0])
    bpy.context.view_layer.update()
    return dict(occluded_frontal_vertices=excluded_front,occluded_oblique_vertices=excluded_oblique,
                per_fragment_camera_selection=True,geometry_changed=False)
