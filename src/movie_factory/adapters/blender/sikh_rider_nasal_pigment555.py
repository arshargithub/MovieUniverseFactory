"""Remove doubled photographic shadow from the actor's nasal sill on the native skin."""
import json
import numpy as np


def correct(bpy,head,root,h):
    camera=root/'.runtime/factory-native/sikh552-rider-face-turban-c102-shoulderfall-low-frontal-worn/frames.json'
    h.checked(camera,'2a32c909fce1e626e187f06405e4e831d8cfe7a936991e411738d3015da4c0e8')
    m=np.array(json.loads(camera.read_text())['frames'][0]['camera_matrix'])
    mesh=head.data
    pts=np.array([v.co[:] for v in mesh.vertices])
    world=np.array(head.matrix_world)
    xyz=pts@world[:3,:3].T+world[:3,3]
    screen=(xyz-m[:3,3])@m[:3,:3]
    u=384+screen[:,0]*768/(3.82*1.15)
    v=384-screen[:,1]*768/(3.82*1.15)
    coords=np.stack(((u-302)/96,1-(v-348)/55),axis=1)
    coords[pts[:,1]>-.84]=(-2,-2)
    original=mesh.uv_layers.active.name
    uv=mesh.uv_layers.new(name='Nasal sill | original fitting camera')
    indices=np.array([l.vertex_index for l in mesh.loops])
    uv.data.foreach_set('uv',coords[indices].astype('f').ravel())
    mesh.uv_layers.active=mesh.uv_layers[original]
    n=320
    x,y=np.meshgrid(302+96*(np.arange(n)+.5)/n,403-55*(np.arange(n)+.5)/n)
    def ellipse(cx,cy,rx,ry):
        return np.exp(-1.6*(((x-cx)/rx)**2+((y-cy)/ry)**2))
    centre=.79*ellipse(348,376,7.3,11.5)
    rims=.56*ellipse(324,378,6.4,5.8)+.54*ellipse(378,376,5.8,7.4)
    sills=.50*ellipse(331,381.4,10,3.6)+.48*ellipse(366,379.6,11,3.8)
    mask=np.clip(centre+rims+sills,0,.87)
    image=bpy.data.images.new('Nasal sill | local pigment blend',n,n,alpha=True)
    image.colorspace_settings.name='Non-Color'
    pixels=np.ones((n,n,4),'f');pixels[:,:,:3]=mask[:,:,None];image.pixels.foreach_set(pixels.ravel());image.pack()
    tree=mesh.materials[0].node_tree;sh=tree.nodes['Principled BSDF']
    previous=sh.inputs['Base Color'].links[0].from_socket
    mapped=tree.nodes.new('ShaderNodeUVMap');mapped.uv_map=uv.name
    sample=tree.nodes.new('ShaderNodeTexImage');sample.image=image;sample.extension='CLIP'
    tree.links.new(mapped.outputs[0],sample.inputs[0])
    mix=tree.nodes.new('ShaderNodeMixRGB');mix.label='Restore alar rim and columella pigment'
    mix.inputs[2].default_value=(.45,.206,.114,1)
    tree.links.new(sample.outputs['Color'],mix.inputs[0]);tree.links.new(previous,mix.inputs[1]);tree.links.new(mix.outputs[0],sh.inputs['Base Color'])
    return dict(region='Nasal sill and columella pigmentation',camera=str(camera.relative_to(root)),rest_vertices_edited=0)

def registered_form(bpy,head,root,h):
    """Seat the tip and return the alar contour in the solved actor camera."""
    source=root/'results/sikh555-rider/registered-alar-diffuse.npz'
    h.checked(source,'45238f4fb355a9e545250f18767af2d0df238f73b31666a8d170a9c333dc18ec')
    mesh=head.data
    camera=next(v for v in json.loads(head['mf_fit_views']) if v['source']=='fit-oblique.png')
    m=np.array(camera['camera_world']);world=np.array(head.matrix_world)
    evaluated=head.evaluated_get(bpy.context.evaluated_depsgraph_get())
    p=np.array([v.co[:] for v in evaluated.data.vertices])
    def project(points):
        xyz=points@world[:3,:3].T+world[:3,3]
        cam=(xyz-m[:3,3])@m[:3,:3]
        f=768*camera['focal_mm']/(-36*cam[:,2])
        return 384+f*cam[:,0],384-f*cam[:,1]
    near=p.copy();near[:,0]=np.abs(near[:,0])
    u,v=project(near)
    def fade(x):
        t=np.clip(x,0,1);return t*t*(3-2*t)
    limit=fade((-.82-p[:,1])/.16)
    tip=np.exp(-1.6*(((u-216)/32)**2+((v-358)/23)**2))*limit
    ala=np.exp(-1.6*(((u-272)/25)**2+((v-371)/17)**2))*limit
    delta=np.zeros_like(p)
    delta[:,1]=-.014*tip
    delta[:,2]=-.006*tip-.003*ala
    delta[:,0]=.009*np.sign(p[:,0])*ala
    delta[np.linalg.norm(delta,axis=1)<.00010]=0.
    if np.count_nonzero(delta[:,1])<8 or np.abs(delta).max()>.02:
        raise ValueError('Unusable local nasal registration')
    basis=np.array([v.co[:] for v in mesh.shape_keys.key_blocks[0].data])
    relief=head.shape_key_add(name='Actor | registered tip and alar margins',from_mix=False)
    relief.data.foreach_set('co',(basis+delta).astype('f').ravel());relief.value=1.
    near=p+delta;near[:,0]=np.abs(near[:,0])
    u,v=project(near)
    r=np.hypot((u-231)/68,(v-354)/54)
    weight=fade((1.16-r)/.31)*limit*fade((v-292)/19)
    # Attenuate in the actual nostril lumen; reflected skin detail belongs
    # on tissue surfaces. The cavity keeps its depth and response to lighting.
    with np.load(source,allow_pickle=False) as data:
        gain=data['gain'].astype(float)*6/65535
        x0,y0,x1,y1=data['region']
    weight*=((u>=x0)&(u<=x1-1)&(v>=y0)&(v<=y1-1))
    coords=np.stack(((u-x0)/(x1-x0),1-(v-y0)/(y1-y0),0*u),axis=1)
    uv=mesh.attributes.new('Registered nose pigment coordinates','FLOAT_VECTOR','POINT')
    uv.data.foreach_set('vector',coords.astype('f').ravel())
    mask=mesh.attributes.new('Registered nose pigment weight','FLOAT','POINT')
    mask.data.foreach_set('value',weight.astype('f'))
    ny,nx,_=gain.shape
    img=bpy.data.images.new('Nasal skin | registered diffuse compensation',nx,ny,alpha=True,float_buffer=True)
    img.colorspace_settings.name='Non-Color'
    pixels=np.ones((ny,nx,4),'f');pixels[:,:,:3]=gain[::-1]
    img.pixels.foreach_set(pixels.ravel());img.pack()
    nt=mesh.materials[0].node_tree;bs=nt.nodes['Principled BSDF'];base=bs.inputs['Base Color'].links[0].from_socket
    uvn=nt.nodes.new('ShaderNodeAttribute');uvn.attribute_name=uv.name
    field=nt.nodes.new('ShaderNodeAttribute');field.attribute_name=mask.name
    tex=nt.nodes.new('ShaderNodeTexImage');tex.image=img;tex.extension='EXTEND';nt.links.new(uvn.outputs['Vector'],tex.inputs[0])
    mix=nt.nodes.new('ShaderNodeMixRGB');mix.label='Registered nose tip and nostril tissue';mix.blend_type='MULTIPLY'
    nt.links.new(field.outputs['Fac'],mix.inputs[0]);nt.links.new(base,mix.inputs[1]);nt.links.new(tex.outputs['Color'],mix.inputs[2]);nt.links.new(mix.outputs[0],bs.inputs['Base Color'])
    bpy.context.view_layer.update()
    return dict(reference=camera['source'],max_surface_offset=float(np.linalg.norm(delta,axis=1).max()),registered_tissue_vertices=int(np.count_nonzero(weight>.1)))

def far_alar_wall(bpy,head,root,h):
    """Resolve the tissue on the far side independently of the exposed nostril."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    file=root/'results/sikh555-rider/far-alar-pigment.npz'
    h.checked(file,'ed85ec3f37dfa89328e7a6c85ffb9fd4fd9645e5ba59bd30215f788d84793e95')
    mesh=head.data;deps=bpy.context.evaluated_depsgraph_get()
    ev=head.evaluated_get(deps)
    p=np.array([v.co[:] for v in ev.data.vertices]);normals=np.array([v.normal[:] for v in ev.data.vertices])
    camera=next(v for v in json.loads(head['mf_fit_views']) if v['source']=='fit-oblique.png')
    m=np.array(camera['camera_world']);world=np.array(head.matrix_world);inv=np.linalg.inv(world)
    origin=(inv@np.r_[m[:3,3],1])[:3]
    def project(pos):
        xyz=pos@world[:3,:3].T+world[:3,3]
        cam=(xyz-m[:3,3])@m[:3,:3]
        f=768*camera['focal_mm']/(-36*cam[:,2])
        return 384+f*cam[:,0],384-f*cam[:,1]
    def fade(x):
        x=np.clip(x,0,1);return x*x*(3-2*x)
    u,v=project(p);front=fade((-.80-p[:,1])/.14)
    rx=(u-207+.56*(372-v))/27;ry=(v-365)/26
    oval=np.hypot(rx,ry)
    side=fade((1.22-oval)/.40)*front
    # Avoid mapping visible skin detail onto the hidden interior of the far
    # nostril. Sidewall tissue remains visible in other facial performances.
    surface=BVHTree.FromObject(head,deps);view=origin-p;view/=np.linalg.norm(view,axis=1)[:,None]
    for i in np.flatnonzero(side>.0001):
        dist=np.linalg.norm(origin-p[i])
        hit=surface.ray_cast(Vector(origin),Vector(-view[i]),float(dist+.025))[0]
        if hit is None:side[i]=0
        else:side[i]*=fade((.045-np.linalg.norm(p[i]-np.array(hit)))/.035)
    # Fair the isolated indentation across its neighbours, retaining the actual
    # aperture farther back. Limit the form change to the measured soft tissue.
    edges=np.array([e.vertices[:] for e in mesh.edges],int)
    i,j=np.concatenate((edges,edges[:,::-1])).T
    count=np.bincount(i,minlength=len(p));work=p.copy()
    for _ in range(4):
        mean=np.zeros_like(p);np.add.at(mean,i,work[j]);mean/=np.maximum(count,1)[:,None]
        offset=mean-work
        depth=np.clip((offset*normals).sum(axis=1),0,.009)
        work+=side[:,None]*depth[:,None]*normals*.65
    delta=work-p
    # Tiny rounding of the outer lip turns the abrupt triangular dark edge
    # into the sloping alar-to-tip transition visible in the matched study.
    rim=np.exp(-1.6*(((u-201)/14)**2+((v-370)/9)**2))*side
    delta+=.006*rim[:,None]*normals
    basis=np.array([v.co[:] for v in mesh.shape_keys.key_blocks[0].data])
    relief=head.shape_key_add(name='Actor | soft far alar wall',from_mix=False)
    relief.data.foreach_set('co',(basis+delta).astype('f').ravel());relief.value=1.
    u,v=project(p+delta)
    with np.load(file,allow_pickle=False) as data:
        gain=data['gain'].astype(float)*6/65535
        x0,y0,x1,y1=data['region']
    # Per-fragment falloff avoids triangular edges when the dark alar crease
    # occupies only a few vertices at the normal camera resolution.
    height,width,_=gain.shape
    y,x=np.mgrid[y0:y1,x0:x1]
    patch=np.hypot((x-207+.56*(372-y))/27,(y-365)/26)
    gain=1+fade((1.18-patch)/.50)[:,:,None]*(gain-1)
    uv_name='Far wall | actual camera';fac_name='Far wall | visible tissue'
    coords=np.stack(((u-x0)/(x1-x0),1-(v-y0)/(y1-y0),0*u),axis=1)
    uv=mesh.attributes.new(uv_name,'FLOAT_VECTOR','POINT')
    uv.data.foreach_set('vector',coords.astype('f').ravel())
    mask=mesh.attributes.new(fac_name,'FLOAT','POINT');mask.data.foreach_set('value',side.astype('f'))
    img=bpy.data.images.new('Alar sidewall | diffuse detail',width,height,alpha=True,float_buffer=True)
    img.colorspace_settings.name='Non-Color';pixels=np.ones((height,width,4),'f');pixels[:,:,:3]=gain[::-1]
    img.pixels.foreach_set(pixels.ravel());img.pack()
    nt=mesh.materials[0].node_tree;bs=nt.nodes['Principled BSDF'];base=bs.inputs['Base Color'].links[0].from_socket
    uvn=nt.nodes.new('ShaderNodeAttribute');uvn.attribute_name=uv_name
    field=nt.nodes.new('ShaderNodeAttribute');field.attribute_name=fac_name
    tex=nt.nodes.new('ShaderNodeTexImage');tex.image=img;tex.extension='EXTEND';nt.links.new(uvn.outputs['Vector'],tex.inputs[0])
    mix=nt.nodes.new('ShaderNodeMixRGB');mix.blend_type='MULTIPLY';mix.label='Photographed far alar tissue'
    nt.links.new(field.outputs['Fac'],mix.inputs[0]);nt.links.new(base,mix.inputs[1]);nt.links.new(tex.outputs['Color'],mix.inputs[2]);nt.links.new(mix.outputs[0],bs.inputs['Base Color'])
    bpy.context.view_layer.update()
    return dict(reference=camera['source'],maximum_form_offset=float(np.linalg.norm(delta,axis=1).max()),tissue_vertices=int(np.count_nonzero(side>.1)))

def sample_wall(bpy,head):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    camera=next(v for v in json.loads(head['mf_fit_views']) if v['source']=='fit-oblique.png')
    m=np.array(camera['camera_world']);world=np.array(head.matrix_world);inv=np.linalg.inv(world)
    origin=(inv@np.r_[m[:3,3],1])[:3]
    f=768*camera['focal_mm']/36
    verts=np.array([v.co[:] for v in head.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices])
    mesh=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    height=[];incidence=[];owners=[]
    for v in range(333,398):
        hr=[];nr=[];ids=[]
        for u in range(173,236):
            ray=inv[:3,:3]@m[:3,:3]@np.array([(u+.5-384)/f,(384-v-.5)/f,-1])
            ray/=np.linalg.norm(ray)
            p,n,idx,d=mesh.ray_cast(Vector(origin),Vector(ray),75)
            hr.append(round(d,5) if p is not None else None)
            nr.append(round(n.dot(Vector(-ray)),4) if p is not None else None);ids.append(idx)
        height.append(hr);incidence.append(nr);owners.append(ids)
    return dict(region=[173,333,236,398],depth=height,incidence=incidence,face_indices=owners)

def contour_wall(bpy,head,root,h):
    """Round the exposed far alar return, preserving the opening and the cheek silhouette."""
    path=root/'results/sikh555-rider/alar-contour-depth.npz'
    h.checked(path,'4ddd4739c0af45e1280b693f2cc1c5e09e3f4e853057cdca011494e228bbcfc1')
    with np.load(path,allow_pickle=False) as data:
        depth=data['depth']; fair=data['fair']; x0,y0,x1,y1=data['region']
    camera=next(v for v in json.loads(head['mf_fit_views']) if v['source']=='fit-oblique.png')
    m=np.asarray(camera['camera_world']); world=np.asarray(head.matrix_world)
    origin=(np.linalg.inv(world)@np.r_[m[:3,3],1])[:3]
    ev=head.evaluated_get(bpy.context.evaluated_depsgraph_get())
    p=np.array([v.co[:] for v in ev.data.vertices])
    cam=(p@world[:3,:3].T+world[:3,3]-m[:3,3])@m[:3,:3]
    f=768*camera['focal_mm']/(-36*cam[:,2]); u=384+f*cam[:,0]; v=384-f*cam[:,1]
    x=np.clip(u-x0-.5,0,x1-x0-1.001); y=np.clip(v-y0-.5,0,y1-y0-1.001)
    ix=x.astype(int);iy=y.astype(int); tx=x-ix;ty=y-iy
    def sample(grid):
        return (1-ty)*((1-tx)*grid[iy,ix]+tx*grid[iy,ix+1])+ty*((1-tx)*grid[iy+1,ix]+tx*grid[iy+1,ix+1])
    def fade(t):
        t=np.clip(t,0,1);return t*t*(3-2*t)
    rays=p-origin;distance=np.linalg.norm(rays,axis=1)
    band=np.hypot((u-198-.70*(v-369))/13,(v-369)/18)
    weight=fade((2.-band)/.95)*fade((u-180-.25*(v-366))/7)*fade((-.73-p[:,1])/.12)
    weight*=fade((.35-np.abs(distance-sample(depth)))/.16)
    offset=.83*weight*np.clip(sample(fair)-distance,-.10,.11)
    if not np.isfinite(offset).all() or np.max(np.abs(offset))<.001:
        raise ValueError('Missing projected nasal surface support')
    basis=np.array([v.co[:] for v in head.data.shape_keys.key_blocks[0].data])
    key=head.shape_key_add(name='Actor | far alar contour return',from_mix=False)
    delta=rays*(offset/distance)[:,None]
    key.data.foreach_set('co',(basis+delta).astype('f').ravel());key.value=1.
    bpy.context.view_layer.update()
    pigment=matte_wall(bpy,head,root,h,confined=True)
    return dict(peak_displacement=float(np.max(np.abs(offset))),affected_vertices=int(np.count_nonzero(np.abs(offset)>.001)),pigment=pigment)

def matte_wall(bpy,head,root,h,confined=False,tissue_mask=False):
    """Replace the baked alar-edge light while keeping the physical nose intact."""
    path=root/'results/sikh555-rider/alar-matte.npz'
    digest='30c6d7ae69261d45c618c11f6fa02b48d75fed93beb12ae6362d4aa41c439145'
    if confined:
        path=root/'results/sikh555-rider/alar-wall-tissue.npz'
        digest='1ddf36b3d9325f765ca7926a83d75e280b8dbdb35c06c137ed6ebebb98e6415e'
    if tissue_mask:
        path=root/'results/sikh555-rider/alar-tissue-mask.npz'
        digest='638081947954d9791e51cd5f1de725de7366f23bfc3959f818852c14aec77012'
    h.checked(path,digest)
    with np.load(path,allow_pickle=False) as data:
        rgba=data['rgba'].astype('f')/65535
        x0,y0,x1,y1=data['region']
    camera=next(v for v in json.loads(head['mf_fit_views']) if v['source']=='fit-oblique.png')
    m=np.array(camera['camera_world']);world=np.array(head.matrix_world)
    mesh=head.data
    ev=head.evaluated_get(bpy.context.evaluated_depsgraph_get())
    p=np.array([v.co[:] for v in ev.data.vertices])
    cam=(p@world[:3,:3].T+world[:3,3]-m[:3,3])@m[:3,:3]
    factor=768*camera['focal_mm']/(-36*cam[:,2])
    u=384+factor*cam[:,0];v=384-factor*cam[:,1]
    uv=mesh.attributes.new('Alar matte projection','FLOAT_VECTOR','POINT')
    uv.data.foreach_set('vector',np.stack(((u-x0)/(x1-x0),1-(v-y0)/(y1-y0),0*u),axis=1).astype('f').ravel())
    gate=mesh.attributes.new('Alar matte facial depth','FLOAT','POINT')
    t=np.clip((-.64-p[:,1])/.10,0,1);gate.data.foreach_set('value',(t*t*(3-2*t)).astype('f'))
    ny,nx,_=rgba.shape
    img=bpy.data.images.new('Alar tissue | matte reflectance',nx,ny,alpha=True,float_buffer=True)
    img.alpha_mode='CHANNEL_PACKED';img.colorspace_settings.name='Non-Color'
    img.pixels.foreach_set(rgba[::-1].copy().ravel());img.pack()
    nt=mesh.materials[0].node_tree;bs=nt.nodes['Principled BSDF'];original=bs.inputs['Base Color'].links[0].from_socket
    uvn=nt.nodes.new('ShaderNodeAttribute');uvn.attribute_name='Alar matte projection'
    field=nt.nodes.new('ShaderNodeAttribute');field.attribute_name='Alar matte facial depth'
    tex=nt.nodes.new('ShaderNodeTexImage');tex.image=img;tex.extension='CLIP';nt.links.new(uvn.outputs['Vector'],tex.inputs[0])
    inside=nt.nodes.new('ShaderNodeMath');inside.operation='MULTIPLY'
    nt.links.new(tex.outputs['Alpha'],inside.inputs[0]);nt.links.new(field.outputs['Fac'],inside.inputs[1])
    mix=nt.nodes.new('ShaderNodeMixRGB');mix.label='Natural alar wall tissue'
    nt.links.new(inside.outputs[0],mix.inputs[0]);nt.links.new(original,mix.inputs[1]);nt.links.new(tex.outputs['Color'],mix.inputs[2]);nt.links.new(mix.outputs[0],bs.inputs['Base Color'])
    bpy.context.view_layer.update()
    return dict(reference=camera['source'],actor_geometry_changed=False,native_diagnostic='Registered clay and diffuse-only camera')

def restore_cavity(bpy,head,root,h):
    """Return actual underside pigmentation to the already fitted far nostril."""
    camera=root/'.runtime/factory-native/sikh552-rider-face-turban-c102-shoulderfall-low-frontal-worn/frames.json'
    h.checked(camera,'2a32c909fce1e626e187f06405e4e831d8cfe7a936991e411738d3015da4c0e8')
    m=np.asarray(json.loads(camera.read_text())['frames'][0]['camera_matrix'])
    mesh=head.data;world=np.array(head.matrix_world)
    ev=head.evaluated_get(bpy.context.evaluated_depsgraph_get())
    p=np.array([v.co[:] for v in ev.data.vertices])
    screen=(p@world[:3,:3].T+world[:3,3]-m[:3,3])@m[:3,:3]
    u=384+screen[:,0]*768/(3.82*1.15);v=384-screen[:,1]*768/(3.82*1.15)
    coords=np.stack(((u-294)/110,1-(v-332)/78,0*u),axis=1)
    coords[p[:,1]>-.75]=(-2,-2,0)
    attr=mesh.attributes.new('Nasal base | tissue coordinates','FLOAT_VECTOR','POINT')
    attr.data.foreach_set('vector',coords.astype('f').ravel())
    n=384
    x,y=np.meshgrid(294+110*(np.arange(n)+.5)/n,410-78*(np.arange(n)+.5)/n)
    radius=np.hypot((x-329)/12.5,(y-373.-.08*(x-329))/7.1)
    a=np.clip((1.7-radius)/.72,0,1); a=a*a*(3-2*a)
    mask=bpy.data.images.new('Far nostril | tissue boundary',n,n,alpha=True,float_buffer=True)
    mask.colorspace_settings.name='Non-Color'
    pixels=np.ones((n,n,4),'f');pixels[:,:,:3]=a[:,:,None];mask.pixels.foreach_set(pixels.ravel());mask.pack()
    nt=mesh.materials[0].node_tree;bs=nt.nodes['Principled BSDF']
    pigment=next(node for node in nt.nodes if node.label=='Restore alar rim and columella pigment')
    sidewall=bs.inputs['Base Color'].links[0].from_socket
    uv=nt.nodes.new('ShaderNodeAttribute');uv.attribute_name=attr.name
    tex=nt.nodes.new('ShaderNodeTexImage');tex.image=mask;tex.extension='CLIP'
    nt.links.new(uv.outputs['Vector'],tex.inputs[0])
    mix=nt.nodes.new('ShaderNodeMixRGB');mix.label='Existing nasal cavity and sill'
    nt.links.new(tex.outputs['Color'],mix.inputs[0]);nt.links.new(sidewall,mix.inputs[1])
    nt.links.new(pigment.outputs[0],mix.inputs[2]);nt.links.new(mix.outputs[0],bs.inputs['Base Color'])
    bpy.context.view_layer.update()
    return dict(original_tissue=pigment.label,reference='Registered low frontal nasal base',actor_geometry_changed=False)
