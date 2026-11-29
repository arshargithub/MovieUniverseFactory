"""Layer the outer lengths of the rider's beard on the existing follicle grid."""
import numpy as np

def feather(bpy,head,geometry,strength=1.):
    body=bpy.data.objects['Beard | registered rooted waves']
    mesh=body.data
    rows,cols=189,321
    if len(mesh.vertices)!=rows*cols or body.hide_render:
        raise ValueError('Expected the visible reference-registered beard')
    layers=[]
    for obj in bpy.context.scene.objects:
        if obj.hide_render or not obj.name.startswith('Beard |') or obj.type not in {'MESH','CURVE'}:
            continue
        pts,counts=geometry.surface(obj)
        transform=np.array(head.matrix_world.inverted_safe()@obj.matrix_world)
        inv=np.linalg.inv(transform)
        p=pts[:,:3]@transform[:3,:3].T+transform[:3,3]
        x,y,z=p.T.copy()
        lower=geometry.smooth((-.72-z)/.92)
        a=np.arctan2(x,-y-.65)
        # Gently round the lower corners and stagger adjacent wave groups.
        p[:,0]*=1-.15*lower*strength
        p[:,2]+=strength*lower*(.12*np.minimum(abs(x)/.69,1)**2-.065+.041*np.sin(8*a+.85*np.sin(3*a))+ .025*np.cos(13*a+2*z))
        selected=lower>0
        pts[selected,:3]=p[selected]@inv[:3,:3].T+inv[:3,3]
        geometry.assign(obj,pts,counts)
        layers.append([obj.name,int(selected.sum())])
    grid=np.array([v.co[:] for v in mesh.vertices]).reshape(rows,cols,3)
    row=np.linspace(0,1,rows)[:,None]
    theta=np.linspace(-np.pi,np.pi,cols)[None,:]
    end=.98+.015*np.sin(9*theta+.5)+.013*np.cos(16*theta)
    density=geometry.smooth((end-row)/.12)
    attr=mesh.attributes.new('Density at ends of locks','FLOAT','POINT')
    attr.data.foreach_set('value',density.astype('f').ravel())
    tree=mesh.materials[0].node_tree
    shader=tree.nodes['Principled BSDF']
    old=shader.inputs['Alpha'].links[0].from_socket
    att=tree.nodes.new('ShaderNodeAttribute');att.attribute_name=attr.name
    mul=tree.nodes.new('ShaderNodeMath');mul.operation='MULTIPLY'
    tree.links.new(old,mul.inputs[0]);tree.links.new(att.outputs['Fac'],mul.inputs[1]);tree.links.new(mul.outputs[0],shader.inputs['Alpha'])
    hair=bpy.data.curves.new('Outer lengths of dark wavy beard','CURVE');hair.dimensions='3D';hair.bevel_depth=.0022;hair.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | outer locks and tapered ends',hair);bpy.context.scene.collection.objects.link(obj);obj.parent=body
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    rng=np.random.default_rng(556);t=np.linspace(0,1,18)
    for a in np.linspace(-2.37,2.37,330):
        phase=rng.uniform(-3.14,3.14)
        finish=rng.uniform(.89,1.14)
        start=rng.uniform(.22,.67)
        for _ in range(11):
            frac=start+rng.normal(0,.025)+(finish-start+rng.normal(0,.033))*t
            angle=a+rng.normal(0,.013)+(.024*np.sin(8*t+phase)+.022*np.sin(4*t-phase))*t
            rr=np.minimum(frac,.99999)*(rows-1);cc=(angle+np.pi)*(cols-1)/(2*np.pi)
            j=rr.astype(int);k=cc.astype(int);u=(rr-j)[:,None];v=(cc-k)[:,None]
            path=(1-u)*((1-v)*grid[j,k]+v*grid[j,k+1])+u*((1-v)*grid[j+1,k]+v*grid[j+1,k+1])
            offset=.004+.015*np.sin(np.pi*t)+.009*np.sin(8*t+phase)*t*t
            path[:,0]+=offset*np.sin(angle);path[:,1]-=offset*np.cos(angle)
            path[:,2]-=.65*np.maximum(frac-1,0)
            spline=hair.splines.new('POLY');spline.points.add(len(t)-1);spline.material_index=int(rng.choice(4,p=[.27,.48,.23,.02]))
            spline.points.foreach_set('co',np.column_stack((path,np.ones(len(t)))).astype('f').ravel())
            spline.points.foreach_set('radius',(.85*np.minimum(1,.25+t*8)*(1-t**2)).astype('f'))
    return dict(edited_layers=layers,outer_fibres=len(hair.splines),fixed_upper_region=-.72)


def portrait_locks(bpy, head, root, h):
    """Register the central beard colour to the front study and curl its free locks."""
    import json

    body = bpy.data.objects['Beard | registered rooted waves']
    mesh = body.data
    frames = root / '.runtime/factory-native/sikh552-rider-face-turban-c152-lockfall151-front/frames.json'
    ref = root / '.runtime/art-direction/sikh552-head/guides/actor-turnaround.png'
    h.checked(frames, 'dcdef3e1b743b4dccf18ede857bb6680e9360257cfc7a54b4c44c9b9e51dc24c')
    h.checked(ref, '25a701433545747bbdd94ba4a11baba99ce936eef9b60a6a404984ac0561db6a')
    m = np.array(json.loads(frames.read_text())['frames'][0]['camera_matrix'])
    grid = np.array([v.co[:] for v in mesh.vertices]).reshape(189,321,3)
    xyz = grid.reshape(-1,3)
    world = np.array(body.matrix_world)
    camera = (xyz @ world[:3,:3].T + world[:3,3] - m[:3,3]) @ m[:3,:3]
    x = 300 + camera[:,0] * (600 / (3.82*1.15))
    y = 300 - camera[:,1] * (600 / (3.82*1.15))
    # Mouth corners, chin and hem picked in the 600px render and 800px turnaround.
    levels = [310,335,359,381,409,446,473,498,522,544]
    v = np.interp(y, levels, [140,149,162,174,185,202,215,230,241,251])
    u = 106 + (x-298) * np.interp(y,levels,[.51,.51,.50,.49,.50,.49,.48,.48,.46,.40])
    # End the frontal projection before the support's ears/neck and background.
    span = np.interp(v,[140,150,164,181,204,222,235,246,252],[29,38,46,49,49,44,36,21,6])
    feather = np.clip((span-abs(u-106))/6,0,1)
    weight = feather*np.clip((y-343)/32,0,1)*np.clip((547-y)/12,0,1)
    weight *= np.clip((np.cos(np.tile(np.linspace(-np.pi,np.pi,321),189))+.22)/.8,0,1)
    previous = mesh.uv_layers.active
    uv = mesh.uv_layers.new(name='Rider frontal beard study')
    ids = np.array([loop.vertex_index for loop in mesh.loops])
    uv.data.foreach_set('uv',np.column_stack((u/800,1-v/(800*724/2172)))[ids].astype('f').ravel())
    mesh.uv_layers.active = previous
    mask = mesh.attributes.new('Frontal beard registration','FLOAT','POINT')
    mask.data.foreach_set('value',weight.astype('f'))
    tree = mesh.materials[0].node_tree
    bsdf = tree.nodes['Principled BSDF']
    previous_color = bsdf.inputs['Base Color'].links[0].from_socket
    coords = tree.nodes.new('ShaderNodeUVMap'); coords.uv_map=uv.name
    tex = tree.nodes.new('ShaderNodeTexImage'); tex.image=bpy.data.images.load(str(ref));tex.image.pack()
    tree.links.new(coords.outputs[0],tex.inputs[0])
    attr = tree.nodes.new('ShaderNodeAttribute');attr.attribute_name=mask.name
    mix = tree.nodes.new('ShaderNodeMixRGB')
    tree.links.new(attr.outputs['Fac'],mix.inputs[0]);tree.links.new(previous_color,mix.inputs[1]);tree.links.new(tex.outputs['Color'],mix.inputs[2])
    for name in ['Base Color','Emission Color']:
        tree.links.new(mix.outputs[0],bsdf.inputs[name])
    # Replace the long combed layer with short overlapping curly clumps. Preserve roots.
    old = bpy.data.objects['Beard | outer locks and tapered ends']
    old.hide_render=True
    hair = bpy.data.curves.new('Irregular cheek and jaw curls','CURVE')
    hair.dimensions='3D';hair.bevel_depth=.0021;hair.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | irregular overlapping curls',hair)
    bpy.context.scene.collection.objects.link(obj);obj.parent=body
    for mat in old.data.materials: hair.materials.append(mat)
    rng=np.random.default_rng(55603);t=np.linspace(0,1,21)
    for group in range(1150):
        a=rng.uniform(-2.45,2.45)
        start=rng.uniform(.065,.92)
        end=min(rng.uniform(.985,1.055),start+rng.uniform(.12,.36))
        phase=rng.uniform(-np.pi,np.pi);turn=rng.uniform(3,7.5);amp=rng.uniform(.016,.042)
        for _ in range(5):
            s=start+(end-start)*t+rng.normal(0,.007)
            theta=a+rng.normal(0,.011)+.035*np.sin(phase+turn*t)
            rr=np.minimum(s,.99999)*188;cc=(theta+np.pi)*320/(2*np.pi)
            j=rr.astype(int);k=cc.astype(int);f=(rr-j)[:,None];g=(cc-k)[:,None]
            p=(1-f)*((1-g)*grid[j,k]+g*grid[j,k+1])+f*((1-g)*grid[j+1,k]+g*grid[j+1,k+1])
            lift=.004+amp*(.48+.52*np.sin(phase+t*turn))*(.3+.7*t)
            p[:,0]+=lift*np.sin(theta);p[:,1]-=lift*np.cos(theta)
            p[:,2]+=.011*np.cos(phase+t*turn)*t-.5*np.maximum(s-1,0)
            sp=hair.splines.new('POLY');sp.points.add(len(t)-1)
            sp.material_index=int(rng.choice(4,p=[.23,.47,.27,.03]))
            sp.points.foreach_set('co',np.column_stack((p,np.ones(len(t)))).astype('f').ravel())
            sp.points.foreach_set('radius',(.8*np.minimum(1,.22+8*t)*(1-t**2)).astype('f'))
    return dict(frontal_reference=ref.name,
                registered_vertices=int((weight>.1).sum()),curl_fibres=len(hair.splines))


def loosen_perimeter(bpy, geometry):
    """Shorten the solid undercoat and continue its outer volume in curling fibres."""
    body = bpy.data.objects['Beard | registered rooted waves']
    grid = np.array([v.co[:] for v in body.data.vertices]).reshape(189,321,3)
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in {'MESH','CURVE'}:
            continue
        pts,counts=geometry.surface(ob)
        z=pts[:,2].copy()
        free=np.clip((-1.02-z)/.65,0,1)
        pts[:,2]+=.12*free**2
        geometry.assign(ob,pts,counts)
    hair = bpy.data.curves.new('Graduated broken edge','CURVE')
    hair.dimensions='3D';hair.bevel_depth=.0026;hair.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | free curling edge and cheek flyaways',hair)
    bpy.context.scene.collection.objects.link(obj);obj.parent=body
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    rng=np.random.default_rng(55604);t=np.linspace(0,1,26)
    for group in range(780):
        a=rng.uniform(-2.54,2.54)
        lower=rng.random()<.5
        start=rng.uniform(.70,.86) if lower else rng.uniform(.10,.66)
        end=rng.uniform(.96,1.08) if lower else start+rng.uniform(.13,.31)
        phase=rng.uniform(-np.pi,np.pi);speed=rng.uniform(5,9.8);amp=rng.uniform(.025,.073)
        if not lower:amp*=1.28
        for fibre in range(7):
            phi=phase+rng.normal(0,.17);theta=a+rng.normal(0,.012)
            s=start+(end-start)*t+rng.normal(0,.006)
            r=np.clip(s,0,.99999)*188;c=(theta+np.pi)*320/(2*np.pi)
            j=r.astype(int);k=int(c);f=(r-j)[:,None];g=c-k
            p=(1-f)*((1-g)*grid[j,k]+g*grid[j,k+1])+f*((1-g)*grid[j+1,k]+g*grid[j+1,k+1])
            env=np.sin(t*np.pi*.61)**1.18
            along=amp*env*np.sin(phi+speed*t)
            across=amp*env*(.84+.75*np.cos(phi+speed*t))
            p[:,0]+=across*np.sin(theta)+along*np.cos(theta)
            p[:,1]+=-across*np.cos(theta)+along*np.sin(theta)
            p[:,2]+=.035*env*np.sin(phi+speed*t+.9)-1.4*np.maximum(0,s-1)
            sp=hair.splines.new('POLY');sp.points.add(len(t)-1)
            sp.material_index=int(rng.choice(4,p=[.22,.44,.3,.04]))
            sp.points.foreach_set('co',np.column_stack((p,np.ones(len(t)))).astype('f').ravel())
            sp.points.foreach_set('radius',(.95*np.minimum(1,.3+8*t)*(1-t**2)).astype('f'))
    return dict(curved_edge_fibres=len(hair.splines),undercoat_tip_shortening=.12)


def relax_free_ends(bpy):
    """Lay projecting curls along gravity while retaining the irregular cheek edges."""
    hair = bpy.data.objects['Beard | free curling edge and cheek flyaways'].data
    rng = np.random.default_rng(55605)
    for strand in hair.splines:
        points = strand.points
        n = len(points)
        co = np.empty((n, 4), 'f')
        points.foreach_get('co', co.ravel())
        t = np.linspace(0.,1.,n)
        root = co[0,:3].copy()
        end = co[-1,:3].copy()
        line = root[None,:] + t[:, None]*(end-root)
        wave = co[:,:3]-line
        # Keep some curl on the sides and give the centre a quieter downward fall.
        side = min(1., abs(root[0])/.73)
        held = (.28+.21*side)*rng.uniform(.8,1.15)
        co[:,:2] = line[:,:2] + held*wave[:,:2]
        drop = max(.0,.115-(root[2]-end[2])) + rng.uniform(.026,.072)
        co[:,2] = line[:,2] + .56*wave[:,2] - drop*t**1.18
        points.foreach_set('co',co.ravel())
    hair.bevel_depth *= .69
    return dict(relaxed_fibres=len(hair.splines),visible_undercoat='Registered front and profile',method='Free tip and curl planar displacement adjusted relative to the existing follicle')


def lower_lip_growth(bpy, head, root, h):
    """Root tapered short chin hairs on the skin below the lower lip."""
    import json
    from mathutils import Vector, Matrix
    from mathutils.bvhtree import BVHTree

    frames=root/'.runtime/factory-native/sikh552-rider-face-turban-c152-lockfall151-front/frames.json'
    h.checked(frames,'dcdef3e1b743b4dccf18ede857bb6680e9360257cfc7a54b4c44c9b9e51dc24c')
    m=Matrix(json.loads(frames.read_text())['frames'][0]['camera_matrix'])
    local=head.matrix_world.inverted()@m
    direction=(local.to_3x3()@Vector((0,0,-1))).normalized()
    pixels=768/(3.82*1.15)
    tree=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    def skin(x,y):
        start=local@Vector(((x-384)/pixels,(384-y)/pixels,0))
        p,n,_,_=tree.ray_cast(start,direction,30)
        if p is None:raise ValueError('Missing chin support in frontal camera')
        return p,n
    hair=bpy.data.curves.new('Chin growth from skin','CURVE')
    hair.dimensions='3D';hair.bevel_depth=.0028;hair.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | tapered sublabial growth',hair)
    bpy.context.scene.collection.objects.link(obj);obj.parent=head
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    rng=np.random.default_rng(55606)
    for _ in range(3700):
        x=rng.uniform(328,437);dx=abs(x-382)
        if dx<5:continue
        margin=468.5+.0046*dx**2
        y=rng.uniform(margin,512)
        # Expose a narrow band beside the lower lip, thickening towards the chin.
        coverage=np.clip((y-margin-1)/19,0,1)**1.65
        if rng.random()>coverage:continue
        p,n=skin(x,y)
        length=rng.uniform(4.2,11.5)
        end,en=skin(x+np.sign(x-382)*length*rng.uniform(.13,.52),y+length)
        t=np.linspace(0,1,6);path=np.outer(1-t,np.array(p))+np.outer(t,np.array(end))
        path+=np.outer(.001+.010*np.sin(t*np.pi*.78),np.array(n))
        sp=hair.splines.new('POLY');sp.points.add(len(t)-1);sp.material_index=int(rng.choice(4,p=[.37,.46,.16,.01]))
        sp.points.foreach_set('co',np.column_stack((path,np.ones(len(t)))).astype('f').ravel())
        sp.points.foreach_set('radius',(np.array([.34,.70,.70,.59,.35,.035])*rng.uniform(.72,1.22)).astype('f'))
    return dict(short_chin_fibres=len(hair.splines),roots='Facial surface ray intersection',lip_exclusion='Curved zone beneath lower vermilion')


def lay_portrait_locks(bpy, geometry, root, h):
    """Drape lofted, feather-edged locks over a recessed inner beard."""
    body=bpy.data.objects['Beard | registered rooted waves']
    mesh=body.data;grid=np.array([p.co[:] for p in mesh.vertices]).reshape(189,321,3)
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in {'MESH','CURVE'}:continue
        pts,counts=geometry.surface(ob)
        x,y,z=pts[:,:3].T.copy()
        angle=np.arctan2(x,-y-.63)
        weight=np.clip((-1.00-z)/.68,0,1)**1.6
        pts[:,2]+=weight*(.15+.055*np.sin(8*angle+.8)+.035*np.cos(13*angle))
        pts[:,0]*=1-.057*weight
        geometry.assign(ob,pts,counts)
    mat=mesh.materials[0];tree=mat.node_tree;bsdf=tree.nodes['Principled BSDF'];old=bsdf.inputs['Alpha'].links[0].from_socket
    row,theta=np.meshgrid(np.linspace(0,1,189),np.linspace(-np.pi,np.pi,321),indexing='ij')
    side=np.clip((abs(theta)-.42)/.45,0,1)
    soften=1-side*(1-np.clip((row+.008*np.sin(26*theta))/.125,0,1))
    fuzz=mesh.attributes.new('Cheek transition softness','FLOAT','POINT');fuzz.data.foreach_set('value',soften.astype('f').ravel())
    a=tree.nodes.new('ShaderNodeAttribute');a.attribute_name=fuzz.name
    mul=tree.nodes.new('ShaderNodeMath');mul.operation='MULTIPLY';tree.links.new(old,mul.inputs[0]);tree.links.new(a.outputs['Fac'],mul.inputs[1]);tree.links.new(mul.outputs[0],bsdf.inputs['Alpha'])
    cheek=bpy.data.objects['Beard | follicle-rooted cheek growth'].data
    cheek.bevel_depth*=.73
    atlas=root/'results/sikh556-beard/portrait-locks.png'
    h.checked(atlas,'fac096a1a8647ef398bcf03e79ba286f339a44e3714fef210a75a52b8751fabb')
    locks=bpy.data.materials.new('Rider dark interlocking lengths');locks.use_nodes=True
    tree=locks.node_tree;shader=tree.nodes['Principled BSDF'];shader.inputs['Roughness'].default_value=.89;shader.inputs['Specular IOR Level'].default_value=.09
    tx=tree.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load(str(atlas));tx.image.pack()
    for name in ['Base Color','Emission Color']:tree.links.new(tx.outputs['Color'],shader.inputs[name])
    shader.inputs['Emission Strength'].default_value=.20;tree.links.new(tx.outputs['Alpha'],shader.inputs['Alpha'])
    rng=np.random.default_rng(55616);verts=[];faces=[];uvs=[]
    ns,nt=29,9
    T,V=np.meshgrid(np.linspace(0,1,ns),np.linspace(-1,1,nt),indexing='ij')
    for layer,number in enumerate((35,29)):
        for i,angle in enumerate(np.linspace(-2.52,2.52,number)):
            angle+=rng.uniform(-.05,.05)
            start=rng.uniform(.18,.44) if not layer else rng.uniform(.44,.65)
            finish=rng.uniform(.75,.94) if not layer else rng.uniform(.95,1.13)
            s=start+(finish-start)*T;phase=rng.uniform(-np.pi,np.pi)
            direction=rng.choice([-1.,1.])
            central=angle+direction*.085*T+.077*np.sin(phase+7*T)*T
            width=rng.uniform(.115,.195)*(.43+.57*np.sin(np.pi*(.03+.93*T))**.6)*(1-.20*T)
            th=central+width*V
            rr=np.minimum(s,.99999)*188;cc=(th+np.pi)*320/(2*np.pi)
            j=rr.astype(int);k=cc.astype(int);f=(rr-j)[:,:,None];g=(cc-k)[:,:,None]
            p=(1-f)*((1-g)*grid[j,k]+g*grid[j,k+1])+f*((1-g)*grid[j+1,k]+g*grid[j+1,k+1])
            bulge=.012+(.027+.031*np.cos(V*np.pi/2)) *np.sin(T*np.pi*.87)+.016*layer
            p[:,:,0]+=bulge*np.sin(th);p[:,:,1]-=bulge*np.cos(th)
            p[:,:,2]-=1.8*np.maximum(0,s-1)+.025*(1-V**2)*T
            offset=len(verts);verts.extend(p.reshape(-1,3).tolist())
            tile=int(rng.integers(4));uvs.extend(np.stack(((tile+.015+.97*(V+1)/2)/4,1-T),axis=2).reshape(-1,2).tolist())
            for j in range(ns-1):
                for k in range(nt-1):
                    ix=offset+j*nt+k;faces.append((ix,ix+nt,ix+nt+1,ix+1))
    coat=bpy.data.meshes.new('Individually lofted beard locks');coat.from_pydata(verts,[],faces);coat.update()
    ob=bpy.data.objects.new('Beard | staggered substantial locks',coat);bpy.context.scene.collection.objects.link(ob);ob.parent=body
    coat.materials.append(locks);coat.polygons.foreach_set('use_smooth',np.ones(len(faces),bool))
    uv=coat.uv_layers.new(name='Painted hair lengths');idx=np.array([l.vertex_index for l in coat.loops])
    uv.data.foreach_set('uv',np.asarray(uvs,dtype='f')[idx].ravel())
    return dict(lofted_locks=sum((35,29)),source=atlas.name,root_density='Softened at the exposed cheeks')


def matte_locks(bpy, root, h):
    coat=bpy.data.objects['Beard | staggered substantial locks'];mesh=coat.data
    tree=mesh.materials[0].node_tree
    pigment=root/'results/sikh556-beard/matte-locks.png'
    h.checked(pigment,'596956d458668cf591414b1f93c0c8380583848e0138344ac4419f3e39ca438a')
    tx=next(n for n in tree.nodes if n.type=='TEX_IMAGE')
    tx.image=bpy.data.images.load(str(pigment));tx.image.pack()
    # Unequal lengths and individual fibre ends let the separate locks overlap.
    lengths=np.array([v.co[:] for v in mesh.vertices]).reshape(64,29,9,3)
    rng=np.random.default_rng(55607)
    hair=bpy.data.curves.new('Soft ends grown from individual locks','CURVE');hair.dimensions='3D';hair.bevel_depth=.0018;hair.bevel_resolution=0
    ob=bpy.data.objects.new('Beard | strands from each free lock',hair);bpy.context.scene.collection.objects.link(ob);ob.parent=coat
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    for grid in lengths:
        T=np.linspace(0,1,29)[:,None]
        x=grid[-1,4,0]
        grid[:,:,2]+=T**1.7*(.038*abs(x)-.052+rng.uniform(-.035,.035))
        for _ in range(64):
            t=np.linspace(0,1,19);v=rng.uniform(1,7)
            s=rng.uniform(.49,.79)+(1.065-rng.uniform(.50,.78))*t
            s=np.linspace(s[0],rng.uniform(.95,1.10),19)
            rr=np.minimum(.99999,s)*28;cc=v+.28*np.sin(5*t+rng.uniform(-3,3))
            j=rr.astype(int);k=cc.astype(int);u=(rr-j)[:,None];w=(cc-k)[:,None]
            p=(1-u)*((1-w)*grid[j,k]+w*grid[j,k+1])+u*((1-w)*grid[j+1,k]+w*grid[j+1,k+1])
            p[:,2]-=.96*np.maximum(0,s-1)
            p[:,1]-=.003
            sp=hair.splines.new('POLY');sp.points.add(len(t)-1);sp.material_index=int(rng.choice(4,p=[.34,.40,.24,.02]))
            sp.points.foreach_set('co',np.column_stack((p,np.ones(len(t)))).astype('f').ravel())
            sp.points.foreach_set('radius',(.77*np.minimum(1,.3+6*t)*(1-t**1.6)).astype('f'))
    mesh.vertices.foreach_set('co',lengths.astype('f').ravel());mesh.update()
    bpy.data.objects['Beard | tapered sublabial growth'].data.bevel_depth*=.67
    return dict(lofted_locks=64,free_fibres=len(hair.splines),diffuse_source=pigment.name)


def fibre_locks(bpy, geometry):
    """Use each sculpted lock as a guide for curved fibres of unequal arclength."""
    coat=bpy.data.objects['Beard | staggered substantial locks']
    grids=np.array([v.co[:] for v in coat.data.vertices]).reshape(64,29,9,3)
    bpy.data.objects['Beard | strands from each free lock'].hide_render=True
    tree=coat.data.materials[0].node_tree;bsdf=tree.nodes['Principled BSDF']
    base=bsdf.inputs['Alpha'].links[0].from_socket
    opacity=tree.nodes.new('ShaderNodeMath');opacity.operation='MULTIPLY';opacity.inputs[1].default_value=.40
    tree.links.new(base,opacity.inputs[0]);tree.links.new(opacity.outputs[0],bsdf.inputs['Alpha'])
    hair=bpy.data.curves.new('Swept lock fibres','CURVE');hair.dimensions='3D';hair.bevel_depth=.0022;hair.bevel_resolution=0
    ob=bpy.data.objects.new('Beard | individual strands through locks',hair);bpy.context.scene.collection.objects.link(ob);ob.parent=coat
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    rng=np.random.default_rng(55608);t=np.linspace(0,1,31)
    for grid in grids:
        for _ in range(112):
            start=rng.uniform(.02,.32);end=rng.uniform(.82,1.01)
            s=start+(end-start)*t
            phase=rng.uniform(-np.pi,np.pi);width=rng.uniform(.5,7.5)
            cc=np.clip(width+.58*np.sin(6*t+phase)+.28*np.sin(10*t+phase),.01,7.99)
            rr=np.minimum(.99999,s)*28;j=rr.astype(int);k=cc.astype(int);f=(rr-j)[:,None];g=(cc-k)[:,None]
            p=(1-f)*((1-g)*grid[j,k]+g*grid[j,k+1])+f*((1-g)*grid[j+1,k]+g*grid[j+1,k+1])
            grow=np.clip((t-.65)/.35,0,1)**1.2
            p[:,0]+=grow*rng.uniform(-.029,.029)+.007*np.sin(8*t+phase)*np.sin(np.pi*t)
            p[:,1]-=.009+.008*np.sin(np.pi*t)
            p[:,2]-=rng.uniform(.002,.035)*grow
            sp=hair.splines.new('POLY');sp.points.add(len(t)-1);sp.material_index=int(rng.choice(4,p=[.31,.45,.22,.02]))
            sp.points.foreach_set('co',np.column_stack((p,np.ones(len(t)))).astype('f').ravel())
            sp.points.foreach_set('radius',(.81*np.minimum(1,.25+8*t)*(1-t**2)).astype('f'))
    return dict(lofted_locks=64,guided_fibres=len(hair.splines),tip='Distributed arclength inside the natural, curved end of each lock')
