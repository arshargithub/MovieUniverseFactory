"""Follow the hair direction traced in the actor's actual two-view study."""
import json
import numpy as np


def grow(bpy,head,root,h,geometry):
    from mathutils import Vector,Matrix
    from mathutils.bvhtree import BVHTree
    path=root/'results/sikh556-beard/traced-growth.npz'
    h.checked(path,'d4c7a96cb909cbf956dca0beb55edfa374eaf2b23d8e2149f56216bce2cd4576')
    with np.load(path,allow_pickle=False) as src: guides=src['paths']
    volume=bpy.data.objects['Beard | two-view reference volume']
    grid=np.array([v.co[:] for v in volume.data.vertices]).reshape(164,257,3)
    # The directly traced hair owns the surface; keep older free lengths sparse.
    bpy.data.objects['Beard | uneven free lock lengths'].data.bevel_depth*=.24
    hair=bpy.data.curves.new('Growth traced in frontal and lateral studies','CURVE');hair.dimensions='3D';hair.bevel_depth=.0027;hair.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | traced wavy growth',hair);bpy.context.scene.collection.objects.link(obj);obj.parent=volume
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    rng=np.random.default_rng(556165);t=np.linspace(0,1,32)
    for guide in guides:
        phase=rng.uniform(-np.pi,np.pi);s0,a0=guide.T
        for _ in range(9):
            s=np.clip(s0+rng.normal(0,.009),.01,.98);a=a0+rng.normal(0,.019)+.009*np.sin(7*t+phase)
            r=s*163;c=(a+np.pi)*256/(2*np.pi);j=r.astype(int);k=c.astype(int);u=(r-j)[:,None];v=(c-k)[:,None]
            p=(1-u)*((1-v)*grid[j,k]+v*grid[j,k+1])+u*((1-v)*grid[j+1,k]+v*grid[j+1,k+1])
            off=.005+rng.uniform(.009,.028)*np.sin(np.pi*t)+rng.uniform(.004,.016)*t
            p[:,0]+=off*np.sin(a);p[:,1]-=off*np.cos(a)
            # Release the ends along the photographed tangent before gravity
            # takes over. Vary the incoming slope and arclength within a lock.
            free=np.clip((t-.64)/.36,0,1)**1.5
            turn=.018*np.sin(5*t+phase)*free
            p[:,0]+=turn*np.cos(a)+free*rng.uniform(-.013,.013)
            p[:,1]+=turn*np.sin(a);p[:,2]-=free*rng.uniform(.026,.105)
            sp=hair.splines.new('POLY');sp.points.add(31);sp.material_index=int(rng.choice(4,p=[.23,.45,.28,.04]))
            sp.points.foreach_set('co',np.column_stack((p,np.ones(32))).astype('f').ravel());sp.points.foreach_set('radius',(.76*np.minimum(1,.22+7*t)*(1-t**1.8)).astype('f'))
    # Reunite dispersed hairs with the existing lower-lip growth on the skin.
    lip=bpy.data.objects['Beard | tapered sublabial growth'];pts,counts=geometry.surface(lip)
    pts[:,1]-=.078;geometry.assign(lip,pts,counts)
    # Object-specific rays identify whether the remaining dark patch is a groom
    # component, a shadow or painted skin. Do not infer this from a crop alone.
    f=root/'.runtime/factory-native/sikh552-rider-face-turban-c163-jawfall163-sideburn-under-wrap/frames.json'
    h.checked(f,'230eb9ce847139284d6bffd954b49f08419a5df2eb5e0a45b414c955add7cb54')
    camera=Matrix(json.loads(f.read_text())['frames'][0]['camera_matrix']);ppu=768/(2.15*1.15)
    samples=[(352,360),(360,380),(375,384),(370,401),(405,401),(449,351),(465,369)]
    hits={str(x):[] for x in samples};dg=bpy.context.evaluated_depsgraph_get()
    for ob in bpy.context.scene.objects:
        if ob.hide_render or ob.type not in ('MESH','CURVE') or ob.name.startswith(('Pagg |','Crown lining','Forehead undercloth')):continue
        bvh=BVHTree.FromObject(ob,dg);local=ob.matrix_world.inverted_safe()@camera
        d=(local.to_3x3()@Vector((0,0,-1))).normalized()
        for x,y in samples:
            origin=local@Vector(((x-384)/ppu,(384-y)/ppu,0))
            pt,n,idx,dist=bvh.ray_cast(origin,d,100)
            if pt is not None:
                wp=ob.matrix_world@pt;hits[str((x,y))].append([round((wp-camera.translation).length,5),ob.name,list(pt)])
    for v in hits.values():v.sort(key=lambda record:record[0])
    return dict(reference_volume=True,traced_groups=len(guides),fibres=len(hair.splines),under_ear_hits=hits)


def seat_growth(bpy,head,root,h,geometry):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get();skin=BVHTree.FromObject(head,dg)
    # In C165's isolated rays the old end hairs intersected the skin behind the
    # lobe, and the older moustache mesh reached as far as the sideburn.
    retired=[]
    for ob in list(bpy.context.scene.objects):
        if ob.hide_render or ob.type not in ('CURVE','MESH') or not ob.name.startswith(('Beard |','Moustache |')):continue
        pts,counts=geometry.surface(ob);tf=np.array(head.matrix_world.inverted_safe()@ob.matrix_world);inv=np.linalg.inv(tf);p=pts[:,:3]@tf[:3,:3].T+tf[:3,3]
        x,y,z=p.T.copy()
        lateral=np.clip((abs(x)-.39)/.10,0,1)
        behind=np.clip((y+.20)/.08,0,1)*np.clip((z+.48)/.11,0,1)
        w=lateral*behind
        # Recess physical hair as well as its colour. The old strands cast
        # shadows even at very small radius under the lobe.
        p[:,0]-=np.sign(x)*.20*w
        if ob.name=='Moustache | upper lip and cheek curls':
            trim=lateral*np.clip((y+.37)/.16,0,1)
            p[:,0]-=np.sign(x)*trim*.085
        pts[:,:3]=p@inv[:3,:3].T+inv[:3,3];geometry.assign(ob,pts,counts)
        if np.any(w>.5):retired.append((ob.name,int((w>.5).sum())))
    # Match the traced roots to the actual facial surface. A dark image edge
    # can express an outer silhouette but cannot position a follicle in depth.
    ob=bpy.data.objects['Beard | traced wavy growth'];hair=ob.data;hair.bevel_depth*=.60
    guides=np.load(root/'results/sikh556-beard/traced-growth.npz',allow_pickle=False)['paths']
    for i,sp in enumerate(hair.splines):
        guide=guides[i//9];s=guide[:,0];a=guide[:,1]
        co=np.empty((32,4),'f');sp.points.foreach_get('co',co.ravel())
        root_coverage=np.clip((s-.25-.074*np.maximum(0.,np.cos(a)))/.135,0,1)
        r=np.empty(32,'f');sp.points.foreach_get('radius',r);sp.points.foreach_set('radius',(r*root_coverage).astype('f'))
        if s[0]<.51:
            seed=Vector(co[0,:3]);near,n,_,_=skin.find_nearest(seed)
            if near is not None:
                offset=np.array(near+n*.002)-co[0,:3]
                blend=np.clip((.51-s)/.20,0,1)**1.6
                co[:,:3]+=blend[:,None]*offset[None,:]
                sp.points.foreach_set('co',co.ravel())
    # The short sublabial growth belongs on skin. Reconstruct its surface
    # placement, and stop the free end just as it reaches the longer beard.
    lip=bpy.data.objects['Beard | tapered sublabial growth']
    for sp in lip.data.splines:
        co=np.empty((len(sp.points),4),'f');sp.points.foreach_get('co',co.ravel())
        for i,row in enumerate(co):
            near,n,_,_=skin.find_nearest(Vector(row[:3]))
            if near is not None:co[i,:3]=np.array(near+n*(.002+.006*np.sin(np.pi*i/len(co))))
        sp.points.foreach_set('co',co.ravel())
    return dict(reference_volume=True,retired_under_ear_points=retired,registered_traced_roots=True)


def model_lock_relief(bpy, head, root, h, geometry):
    """Give photographed locks their own depth, value and length in all layers."""
    study = root / 'results/sikh556-beard/study-relief.npz'
    h.checked(study, 'b7c671093d5cabed20bf549ffabc47d0826db53fdaa6b8dae807b9090cff47da')
    with np.load(study, allow_pickle=False) as data:
        relief = data['surface']
        locks = data['locks']
    outer = bpy.data.objects['Beard | two-view reference volume']
    grid = np.array([v.co[:] for v in outer.data.vertices]).reshape(164,257,3)
    centers = np.median(grid, axis=1)
    covered = []
    for obj in bpy.context.scene.objects:
        if obj.hide_render or not obj.name.startswith('Beard |') or obj.type not in ('MESH','CURVE'):
            continue
        if obj.name.endswith('sublabial growth'):
            continue
        points, counts = geometry.surface(obj)
        matrix = np.array(head.matrix_world.inverted_safe() @ obj.matrix_world)
        inverse = np.linalg.inv(matrix)
        p = points[:,:3] @ matrix[:3,:3].T + matrix[:3,3]
        x,y,z = p.T.copy()
        row = np.interp(z,centers[::-1,2],np.arange(163,-1,-1))
        j = row.astype(int)
        rx = np.maximum(.08,np.max(grid[:,:,0],axis=1)[j]-centers[j,0])
        ry = np.maximum(.09,centers[j,1]-np.min(grid[:,:,1],axis=1)[j])
        ang = np.arctan2((x-centers[j,0])/rx,(centers[j,1]-y)/ry)
        k = np.clip(((ang+np.pi)*256/(2*np.pi)).astype(int),0,256)
        value = relief[j,k]
        lower = np.clip((row-44)/69,0,1)
        front = np.maximum(0,np.cos(ang))
        # Carve valleys between locks while keeping their outward faces full.
        depth = (.063*value-.022)*lower
        p[:,0] += depth*np.sin(ang)
        p[:,1] -= depth*np.cos(ang)
        p[:,0] *= 1-.11*lower*np.abs(np.sin(ang))
        p[:,2] += lower**2*(.10*np.abs(np.sin(ang))+.062*np.maximum(0,-value))
        # Pull back only the band between the lower lip and the hanging lengths.
        p[:,1] += .115*front**3*np.exp(-((row-67)/23)**2)
        points[:,:3]=p@inverse[:3,:3].T+inverse[:3,3]
        geometry.assign(obj,points,counts)
        covered.append(obj.name)
    hair = bpy.data.objects['Beard | traced wavy growth'].data
    hair.materials.clear()
    for level in np.linspace(.009,.077,9):
        mat=bpy.data.materials.new('Rider beard | source lock value')
        mat.use_nodes=True
        shader=mat.node_tree.nodes['Principled BSDF']
        shader.inputs['Base Color'].default_value=(level,level*.78,level*.66,1)
        shader.inputs['Roughness'].default_value=.70
        shader.inputs['Specular IOR Level'].default_value=.18
        hair.materials.append(mat)
    rng=np.random.default_rng(556167)
    for i,sp in enumerate(hair.splines):
        level=np.clip((locks[i//9]+13)/32,0,1)
        sp.material_index=int(np.clip(np.rint(8*level+rng.normal(0,.65)),0,8))
    return dict(reference_volume=True,reference_locks=len(locks),relief_layers=covered)


def fit_study_coat(bpy, head, root, h):
    """Put the actual wavy lock pattern on the native beard and cheek surface."""
    from mathutils import Matrix
    outer=bpy.data.objects['Beard | two-view reference volume']
    # Keep flyaways only around the silhouette; dense procedural growth hides
    # the identity-specific locks in both orthogonal views.
    for obj in bpy.context.scene.objects:
        if obj.hide_render or not obj.name.startswith('Beard |') or obj.type!='CURVE':
            continue
        if obj.name.endswith(('sublabial growth','sideburn follicles')):continue
        obj.data.bevel_depth*=.32 if obj.name.endswith('wavy growth') else .47
    mesh=outer.data
    coords=np.array([v.co[:] for v in mesh.vertices]).reshape(164,257,3)
    s,a=np.meshgrid(np.linspace(0,1,164),np.linspace(-np.pi,np.pi,257),indexing='ij')
    reach=np.clip((s-.27)/.30,0,1)*np.clip((1-s)/.085,0,1)
    coords[:,:,0]+=.035*reach*np.sin(a)
    coords[:,:,1]-=.035*reach*np.cos(a)
    mesh.vertices.foreach_set('co',coords.astype('f').ravel());mesh.update()
    images=[]
    for name,digest in [('front','9bf2eb9d36e7196e316d59f2b4ae02e7c40660a46308ea509a349f2cc5a3ef39'),('profile','eef254c07115f072731df1acffa9e82164f97c5df0793831d6265dc0852420dc')]:
        path=root/'results/sikh556-beard'/(name+'-coat.png');h.checked(path,digest)
        im=bpy.data.images.load(str(path));im.pack();images.append(im)

    def pigment(surface, weight, visibility):
        mat=bpy.data.materials.new('Rider hair | registered lock colour')
        mat.use_nodes=True;surface.materials.clear();surface.materials.append(mat)
        tree=mat.node_tree;shader=tree.nodes['Principled BSDF'];shader.inputs['Roughness'].default_value=.81
        shader.inputs['Specular IOR Level'].default_value=.09;shader.inputs['Emission Strength'].default_value=.42
        for name,data in [('Lateral projection',weight),('Visible hair',visibility)]:
            attr=surface.attributes.new(name,'FLOAT','POINT');attr.data.foreach_set('value',data.astype('f').ravel())
        side=tree.nodes.new('ShaderNodeAttribute');side.attribute_name='Lateral projection'
        coverage=tree.nodes.new('ShaderNodeAttribute');coverage.attribute_name='Visible hair'
        colors=[];alphas=[]
        for name,im in zip(('front','profile'),images):
            uv=tree.nodes.new('ShaderNodeUVMap');uv.uv_map=name+' beard study'
            tex=tree.nodes.new('ShaderNodeTexImage');tex.image=im;tex.extension='CLIP'
            tree.links.new(uv.outputs[0],tex.inputs[0]);colors.append(tex.outputs['Color']);alphas.append(tex.outputs['Alpha'])
        for inp,items in [('Base Color',colors),('Alpha',alphas)]:
            blend=tree.nodes.new('ShaderNodeMixRGB');tree.links.new(side.outputs['Fac'],blend.inputs[0])
            for i,item in enumerate(items):tree.links.new(item,blend.inputs[i+1])
            output=blend.outputs[0]
            if inp=='Alpha':
                product=tree.nodes.new('ShaderNodeMath');product.operation='MULTIPLY'
                tree.links.new(output,product.inputs[0]);tree.links.new(coverage.outputs['Fac'],product.inputs[1]);output=product.outputs[0]
            else:tree.links.new(output,shader.inputs['Emission Color'])
            tree.links.new(output,shader.inputs[inp])
    lateral=np.clip((abs(a)-.53)/.88,0,1)
    pigment(mesh,lateral*lateral*(3-2*lateral),np.clip((1-s)/.025,0,1))
    # A very shallow conforming layer carries the transition on actual fitted
    # skin. Register the two film orthographic cameras used in reconstruction.
    skin=head.data.copy()
    while len(skin.uv_layers):
        skin.uv_layers.remove(skin.uv_layers[0])
    ob=bpy.data.objects.new('Beard | registered cheek stubble',skin)
    bpy.context.scene.collection.objects.link(ob);ob.parent=head;ob.matrix_parent_inverse=Matrix.Identity(4)
    for key in list(ob.vertex_groups):ob.vertex_groups.remove(key)
    p=np.array([v.co[:] for v in skin.vertices]);n=np.array([v.normal[:] for v in skin.vertices]);p+=.0035*n
    skin.vertices.foreach_set('co',p.astype('f').ravel());skin.update()
    world=np.array(head.matrix_world);w=p@world[:3,:3].T+world[:3,3];mirrored=p.copy();mirrored[:,0]=-abs(p[:,0]);mw=mirrored@world[:3,:3].T+world[:3,3]
    ppu=600/(3.82*1.15);ids=np.array([l.vertex_index for l in skin.loops])
    for view,digest,world_points in [('front','dcdef3e1b743b4dccf18ede857bb6680e9360257cfc7a54b4c44c9b9e51dc24c',w),('profile','3d541a407eac727cbf28d9cf6b048be3cac679f50b366f7d6cbb0cb1a65fe4c4',mw)]:
        fp=root/f'.runtime/factory-native/sikh552-rider-face-turban-c152-lockfall151-{view}/frames.json';h.checked(fp,digest)
        camera=np.array(json.loads(fp.read_text())['frames'][0]['camera_matrix'])
        proj=(world_points-camera[:3,3])@camera[:3,:3]
        xx=300+ppu*proj[:,0];yy=300-ppu*proj[:,1]
        v=np.interp(yy,[280,310,335,359,381,409,446,474,499,521,542,545],[128,140,149,162,174,185,202,215,230,241,251,254])
        x=106+.49*(xx-298) if view=='front' else 211+.5*(xx-146)
        lo,hi=(.045,.219) if view=='front' else (.25,.394)
        uv=np.stack(((x/800-lo)/(hi-lo),1-(v*2172/800-362)/362),axis=-1)
        layer=skin.uv_layers.new(name=view+' beard study');layer.data.foreach_set('uv',uv[ids].astype('f').ravel())
    lateral=np.clip((abs(n[:,0])-.32)/.5,0,1)
    visibility=np.clip((abs(p[:,0])-.24)/.15,0,1)*np.clip((-.06-p[:,1])/.13,0,1)*np.clip((.27-p[:,2])/.12,0,1)*np.clip((p[:,2]+.68)/.20,0,1)
    pigment(skin,lateral,visibility)
    return dict(reference_volume=True,registered_lit_surface=True,upper_cheek_uses_fitted_skin=True)
