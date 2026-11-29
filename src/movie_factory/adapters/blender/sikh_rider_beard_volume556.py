"""Reconstruct the hanging beard from the same actor's frontal and profile studies."""
import json
import numpy as np


def build(bpy,head,root,h,geometry):
    D=root/'results/sikh556-beard'
    scales=[.045,.219,.25,.394]
    rows=np.array([140,150,160,170,180,190,200,210,220,228,235,240,244,248,252,255])
    bounds=np.array([[52,51,48,47,46,47,48,50,52,57,64,72,77,85,95,105],
              [158,157,158,159,160,160,158,157,155,152,148,143,138,131,119,108],
              [221,219,216,216,212,210,210,209,209,211,213,216,218,222,232,238],
              [294,296,300,302,302,299,295,290,283,279,273,266,259,249,236,238]])
    mats=[]
    for view,digest in [('front','dcdef3e1b743b4dccf18ede857bb6680e9360257cfc7a54b4c44c9b9e51dc24c'),('profile','3d541a407eac727cbf28d9cf6b048be3cac679f50b366f7d6cbb0cb1a65fe4c4')]:
        p=root/f'.runtime/factory-native/sikh552-rider-face-turban-c152-lockfall151-{view}/frames.json'
        h.checked(p,digest);mats.append(np.array(json.loads(p.read_text())['frames'][0]['camera_matrix']))
    # Recess the opaque support and remove the previous free-length trials.
    retained={'Beard | registered rooted waves','Beard | independent tapered ends','Beard | follicle-rooted cheek growth','Beard | tapered sublabial growth'}
    for obj in list(bpy.context.scene.objects):
        if obj.hide_render or not obj.name.startswith('Beard |'):continue
        if obj.name not in retained:
            obj.hide_render=True;continue
        if obj.name.endswith('sublabial growth'):continue
        pts,cnt=geometry.surface(obj)
        z=pts[:,2].copy();w=np.clip((-.57-z)/.83,0,1);w=w*w*(3-2*w)
        pts[:,0]*=1-.31*w;pts[:,1]+=.19*w;pts[:,2]+=.30*w
        geometry.assign(obj,pts,cnt)
    nr,na=164,257
    v,a=np.meshgrid(np.linspace(140,254,nr),np.linspace(-np.pi,np.pi,na),indexing='ij')
    left,right,fore,aft=[np.interp(v,rows,r) for r in bounds]
    # A thin overscan admits the real partial-opacity edge from the reference.
    fx=(left+right)/2+((right-left)/2+1.8)*np.sin(a)
    sx=(fore+aft)/2-((aft-fore)/2+1.8)*np.cos(a)
    py=np.interp(v,[140,149,162,174,185,202,215,230,241,251,254],
                  [310,335,359,381,409,446,474,499,521,542,545])
    px=298+(fx-106)/.49
    sidepx=146+(sx-211)/.50
    ppu=600/(3.82*1.15)
    front,side=mats
    axes=np.stack([front[:3,0],side[:3,0],front[:3,1]])
    rhs=np.stack([(px-300)/ppu+front[:3,3]@axes[0],
                  (sidepx-300)/ppu+side[:3,3]@axes[1],
                  (300-py)/ppu+front[:3,3]@axes[2]],axis=-1)
    world=rhs@np.linalg.inv(axes).T
    inv=np.linalg.inv(np.array(head.matrix_world));p=world@inv[:3,:3].T+inv[:3,3]
    # Award neighbouring locks different depth and outline rather than baking
    # the source lighting into one flat front-facing image.
    lower=np.clip((v-165)/65,0,1);rw=.026*lower*np.sin(13*a+.15*v+.75*np.sin(v*.082+2*a))
    p[:,:,0]+=rw*np.sin(a);p[:,:,1]-=rw*np.cos(a)
    faces=[(j*na+k,(j+1)*na+k,(j+1)*na+k+1,j*na+k+1) for j in range(nr-1) for k in range(na-1)]
    mesh=bpy.data.meshes.new('Beard guide cross-sections reconstructed from two views')
    mesh.from_pydata(p.reshape(-1,3).tolist(),[],faces);mesh.update()
    ob=bpy.data.objects.new('Beard | two-view reference volume',mesh);bpy.context.scene.collection.objects.link(ob);ob.parent=head
    mesh.polygons.foreach_set('use_smooth',np.ones(len(faces),bool))
    mat=bpy.data.materials.new('Dark beard | fitted frontal and lateral pigment');mat.use_nodes=True;mesh.materials.append(mat)
    tree=mat.node_tree;sh=tree.nodes['Principled BSDF'];sh.inputs['Roughness'].default_value=.9;sh.inputs['Specular IOR Level'].default_value=.045
    textures=[];ids=np.array([l.vertex_index for l in mesh.loops])
    for i,(name,x,digest) in enumerate([('front',fx,'84fb17749347666eaac2279d43b777f5229aad381f2db317a16b4cd7a0f314f5'),('profile',sx,'a15df4d625ff84f744b453919410d64c3410878e945c9f1289134d3391ddb7b5')]):
        src=D/(name+'-volume.png');h.checked(src,digest);tex=tree.nodes.new('ShaderNodeTexImage');tex.image=bpy.data.images.load(str(src));tex.image.pack();tex.extension='CLIP'
        low,high=[int(2172*k) for k in scales[2*i:2*i+2]]
        uvpx=np.stack(((x*2172/800-low)/(high-low),1-(v*2172/800-362)/362),axis=-1)
        uv=mesh.uv_layers.new(name=name+' beard study');uv.data.foreach_set('uv',uvpx.reshape(-1,2)[ids].astype('f').ravel())
        node=tree.nodes.new('ShaderNodeUVMap');node.uv_map=uv.name;tree.links.new(node.outputs[0],tex.inputs[0]);textures.append(tex)
    side_w=np.clip((abs(a)-.62)/.87,0,1);side_w=side_w**2*(3-2*side_w)
    attr=mesh.attributes.new('Profile influence','FLOAT','POINT');attr.data.foreach_set('value',side_w.astype('f').ravel())
    att=tree.nodes.new('ShaderNodeAttribute');att.attribute_name=attr.name
    for output,names in [('Color',['Base Color','Emission Color']),('Alpha',['Alpha'])]:
        mix=tree.nodes.new('ShaderNodeMixRGB');tree.links.new(att.outputs['Fac'],mix.inputs[0])
        for i,texture in enumerate(textures):tree.links.new(texture.outputs[output],mix.inputs[i+1])
        for name in names:tree.links.new(mix.outputs[0],sh.inputs[name])
    sh.inputs['Emission Strength'].default_value=.38
    return dict(reference_volume=True,section_count=nr,circumference_samples=na,source='The same actor in front and profile')


def root_and_fray(bpy,head,root,h):
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    ob=bpy.data.objects['Beard | two-view reference volume'];mesh=ob.data
    grid=np.array([v.co[:] for v in mesh.vertices]).reshape(164,257,3)
    t,ang=np.meshgrid(np.linspace(0,1,164),np.linspace(-np.pi,np.pi,257),indexing='ij')
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    for j,k in zip(*np.nonzero(t<.34)):
        p=grid[j,k]
        nearest,normal,_,_=skin.find_nearest(Vector(p))
        if nearest is None:continue
        w=np.clip((.34-t[j,k])/.27,0,1);w=w*w*(3-2*w)
        grid[j,k]=(1-w)*p+w*(np.array(nearest)-.018*np.array(normal))
    shoulder=np.clip((t-.57)/.40,0,1)
    grid[:,:,0]*=1-.095*shoulder
    break_up=(.043*np.sin(9*ang+.4)+.024*np.sin(17*ang+1.4))*np.minimum(1,shoulder*1.4)
    grid[:,:,2]+=break_up
    mesh.vertices.foreach_set('co',grid.astype('f').ravel());mesh.update()
    tree=mesh.materials[0].node_tree;sh=tree.nodes['Principled BSDF']
    tex=sorted([n for n in tree.nodes if n.type=='TEX_IMAGE'],key=lambda n:n.image.name)
    for name,node,digest in zip(('front','profile'),tex,('7a23e5cf0431d503ece12f5d64ca593bc0aa023bcf4f535cefe076994f17b504','a404ef8186d01a1ca49489ffdc0027d37258b2843269498bc1a80f5d09fa503d')):
        p=root/'results/sikh556-beard'/(name+'-edge-pigment.png');h.checked(p,digest);node.image=bpy.data.images.load(str(p));node.image.pack()
    old=sh.inputs['Alpha'].links[0].from_socket
    # In silhouette both silhouettes constrain opacity. Inward, retain the
    # local projection so the far view cannot stencil a bald hole in a cheek.
    edge1=tree.nodes.new('ShaderNodeMath');edge1.operation='MULTIPLY'
    for i,node in enumerate(tex):tree.links.new(node.outputs['Alpha'],edge1.inputs[i])
    amount=np.clip((t-.34)/.30,0,1)*.94
    weight=mesh.attributes.new('Two-silhouette mix','FLOAT','POINT');weight.data.foreach_set('value',amount.astype('f').ravel())
    att=tree.nodes.new('ShaderNodeAttribute');att.attribute_name=weight.name
    mix=tree.nodes.new('ShaderNodeMixRGB');tree.links.new(att.outputs['Fac'],mix.inputs[0]);tree.links.new(old,mix.inputs[1]);tree.links.new(edge1.outputs[0],mix.inputs[2])
    fade=np.clip((.978+.015*np.cos(9*ang)-t)/.069,0,1)
    attr=mesh.attributes.new('Feather terminal section','FLOAT','POINT');attr.data.foreach_set('value',fade.astype('f').ravel())
    a=tree.nodes.new('ShaderNodeAttribute');a.attribute_name=attr.name;mult=tree.nodes.new('ShaderNodeMath');mult.operation='MULTIPLY'
    tree.links.new(a.outputs['Fac'],mult.inputs[0]);tree.links.new(mix.outputs[0],mult.inputs[1]);tree.links.new(mult.outputs[0],sh.inputs['Alpha'])
    hair=bpy.data.curves.new('Soft contours around the registered photos','CURVE');hair.dimensions='3D';hair.bevel_depth=.00165;hair.bevel_resolution=0
    strands=bpy.data.objects.new('Beard | free perimeter from source volume',hair);bpy.context.scene.collection.objects.link(strands);strands.parent=ob
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    rng=np.random.default_rng(556160);v=np.linspace(0,1,22)
    for _ in range(1550):
        a=rng.uniform(-2.73,2.73);start=rng.uniform(.24,.88)
        s=start+v*rng.uniform(.085,.18);s=np.minimum(.965,s)
        phase=rng.uniform(-3,3);wave=rng.uniform(.016,.048)
        phi=a+wave*np.sin(5*v+phase)+.018*v
        rr=s*163;cc=(phi+np.pi)*256/(2*np.pi);j=rr.astype(int);k=cc.astype(int);f=(rr-j)[:,None];g=(cc-k)[:,None]
        path=(1-f)*((1-g)*grid[j,k]+g*grid[j,k+1])+f*((1-g)*grid[j+1,k]+g*grid[j+1,k+1])
        off=(.004+rng.uniform(.014,.037)*np.sin(v*np.pi*.9))
        path[:,0]+=off*np.sin(phi);path[:,1]-=off*np.cos(phi);path[:,2]-=v**1.4*rng.uniform(.01,.085)
        sp=hair.splines.new('POLY');sp.points.add(21);sp.material_index=int(rng.choice(4,p=[.26,.48,.24,.02]))
        sp.points.foreach_set('co',np.column_stack((path,np.ones(len(v)))).astype('f').ravel());sp.points.foreach_set('radius',(.81*np.minimum(1,.32+7*v)*(1-v**1.8)).astype('f'))
    return dict(reference_volume=True,rooted_skin=True,actual_contour_fibres=len(hair.splines))


def inner_growth(bpy,root,h):
    outer=bpy.data.objects['Beard | two-view reference volume']
    mesh=outer.data.copy()
    inner=bpy.data.objects.new('Beard | dense interior beneath irregular ends',mesh)
    bpy.context.scene.collection.objects.link(inner);inner.parent=outer
    p=np.array([v.co[:] for v in mesh.vertices]).reshape(164,257,3)
    t,a=np.meshgrid(np.linspace(0,1,164),np.linspace(-np.pi,np.pi,257),indexing='ij')
    # Keep a narrow fringe of loose hairs. The camera must not see sky through
    # the middle of a thick lock in either profile or the oblique reveal.
    mid=(p[:,:,1].min(1)+p[:,:,1].max(1))[:,None]*.5
    p[:,:,0]*=.953
    p[:,:,1]=mid+(p[:,:,1]-mid)*.95
    lower=np.clip((t-.45)/.47,0,1)
    p[:,:,2]+=lower*(.032+.021*np.sin(9*a+.55)+.012*np.sin(16*a))
    ripple=.015*lower*np.sin(12*a+.22*t+.75*np.cos(6*t+3*a))
    p[:,:,0]+=ripple*np.sin(a);p[:,:,1]-=ripple*np.cos(a)
    mesh.vertices.foreach_set('co',p.astype('f').ravel());mesh.update()
    mat=outer.data.materials[0].copy();mesh.materials.clear();mesh.materials.append(mat)
    tree=mat.node_tree;sh=tree.nodes['Principled BSDF']
    for n in tree.nodes:
        if n.type!='TEX_IMAGE':continue
        side=n.image.name.startswith('profile')
        digest=('73bd08b0552ba19ed83f7a32cc35c018405a1ba3d514d5445be64c0d12638677' if side else 'd3fc8e16f4011cc770fbdc5af08f9117a48984fb8606a896a29774691320dba9')
        src=root/'results/sikh556-beard'/('profile-undercoat.png' if side else 'front-undercoat.png');h.checked(src,digest)
        n.image=bpy.data.images.load(str(src));n.image.pack()
    # Let the existing skin-rooted moustache, soul patch and sideburns own the
    # upper boundary. Dense, textured hair starts underneath the actual junction.
    start=.30+.055*np.maximum(0,np.cos(a))
    alpha=np.clip((t-start)/.09,0,1)*np.clip((.993+.008*np.sin(12*a)-t)/.048,0,1)
    attr=mesh.attributes.new('Inner hair coverage','FLOAT','POINT');attr.data.foreach_set('value',alpha.astype('f').ravel())
    att=tree.nodes.new('ShaderNodeAttribute');att.attribute_name=attr.name;tree.links.new(att.outputs['Fac'],sh.inputs['Alpha'])
    sh.inputs['Emission Strength'].default_value=.27
    edge=bpy.data.objects['Beard | free perimeter from source volume'].data;edge.bevel_depth*=.78
    return dict(reference_volume=True,inner_body='Opaque registered hair beneath two transparent outer silhouettes',side_clearance=True)


def terminal_groups(bpy):
    outer=bpy.data.objects['Beard | two-view reference volume']
    inner=bpy.data.objects['Beard | dense interior beneath irregular ends']
    raw=np.array([v.co[:] for v in outer.data.vertices]).reshape(164,257,3)
    # Sufficient transparent ray depth for crossing the layered wisps, roots
    # and inner volume, particularly where all layers converge near the chin.
    scene=bpy.context.scene;old_depth=scene.cycles.transparent_max_bounces
    scene.cycles.transparent_max_bounces=max(old_depth,64)
    t,a=np.meshgrid(np.linspace(0,1,164),np.linspace(-np.pi,np.pi,257),indexing='ij')
    w=np.clip((t-.71)/.25,0,1)**1.1
    for ob in (outer,inner):
        mesh=ob.data;p=np.array([v.co[:] for v in mesh.vertices]).reshape(164,257,3)
        p[:,:,2]+=w*(.095+.027*np.cos(8*a+.75*np.sin(3*a)))
        mesh.vertices.foreach_set('co',p.astype('f').ravel());mesh.update()
    # End rear-facing inner polygons well below the exposed upper cheek where
    # the underlying skin and individual rooted sideburn hairs already exist.
    alpha=inner.data.attributes['Inner hair coverage']
    d=np.empty(t.size,'f');alpha.data.foreach_get('value',d)
    alpha.data.foreach_set('value',(d.reshape(t.shape)*np.clip((t-.38)/.09,0,1)).astype('f').ravel())
    hair=bpy.data.curves.new('Substantial free locks following gravity','CURVE');hair.dimensions='3D';hair.bevel_depth=.0025;hair.bevel_resolution=0
    ob=bpy.data.objects.new('Beard | uneven free lock lengths',hair);bpy.context.scene.collection.objects.link(ob);ob.parent=outer
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    rng=np.random.default_rng(556162);q=np.linspace(0,1,26)
    for angle in np.linspace(-2.85,2.85,145):
        angle+=rng.normal(0,.012);phase=rng.uniform(-np.pi,np.pi)
        start=rng.uniform(.50,.69);release=rng.uniform(.78,.87);length=rng.uniform(.13,.28)
        curl=rng.uniform(.014,.037);turn=rng.uniform(5.4,9)
        for _ in range(41):
            free=np.clip((q-.58)/.42,0,1);sl=start+(release-start)*np.minimum(1,q/.58)
            phi=angle+rng.normal(0,.018)+.029*np.sin(phase+q*5.5)
            rr=sl*163;cc=(phi+np.pi)*256/(2*np.pi);j=rr.astype(int);k=cc.astype(int);f=(rr-j)[:,None];g=(cc-k)[:,None]
            path=(1-f)*((1-g)*raw[j,k]+g*raw[j,k+1])+f*((1-g)*raw[j+1,k]+g*raw[j+1,k+1])
            lateral=curl*(np.sin(phase+turn*free)-np.sin(phase))*free+rng.normal(0,.013)*free
            out=.005+.014*np.sin(q*np.pi)+.020*free*np.cos(phase+turn*free)
            path[:,0]+=out*np.sin(phi)+lateral*np.cos(phi);path[:,1]-=out*np.cos(phi)-lateral*np.sin(phi)
            path[:,2]-=length*rng.uniform(.74,1.16)*free+.014*free*np.sin(phase+turn*free)
            sp=hair.splines.new('POLY');sp.points.add(len(q)-1);sp.material_index=int(rng.choice(4,p=[.25,.46,.26,.03]))
            sp.points.foreach_set('co',np.column_stack((path,np.ones(len(q)))).astype('f').ravel())
            sp.points.foreach_set('radius',(.89*np.minimum(1,.28+6*q)*(1-q**2)).astype('f'))
    return dict(reference_volume=True,free_lock_groups=145,individual_ends=len(hair.splines),transparency_depth=[old_depth,scene.cycles.transparent_max_bounces])


def distribute_length(bpy,head,geometry):
    modified=[]
    for obj in bpy.context.scene.objects:
        if obj.hide_render or not obj.name.startswith('Beard |') or obj.type not in {'CURVE','MESH'}:continue
        pts,counts=geometry.surface(obj);m=np.array(head.matrix_world.inverted_safe()@obj.matrix_world);inv=np.linalg.inv(m)
        p=pts[:,:3]@m[:3,:3].T+m[:3,3];x,y,z=p.T.copy()
        a=np.arctan2(x,-y-.66);w=np.clip((-1.00-z)/.69,0,1)**1.18
        side=np.clip(abs(x)/.73,0,1);back=np.clip((y+1.22)/.90,0,1)
        fall=-.16+.21*side**1.8+.25*back**1.5+.036*np.sin(7*a+.7)+.017*np.sin(13*a)
        p[:,2]+=w*fall
        p[:,0]*=1-.079*w
        # Taper the underside back towards the throat. Keep the front locks
        # under the centre of the chin instead of projecting ahead of it.
        p[:,1]+=.025*w*(1-side)
        pts[:,:3]=p@inv[:3,:3].T+inv[:3,3];geometry.assign(obj,pts,counts)
        modified.append(obj.name)
    bpy.data.objects['Beard | uneven free lock lengths'].data.bevel_depth*=.49
    return dict(reference_volume=True,redistributed_layers=modified,profile='Front-to-back and side-to-chin graduated length')


def register_sideburn(bpy,head,root,h,geometry):
    from mathutils import Matrix,Vector
    from mathutils.bvhtree import BVHTree
    file=root/'.runtime/factory-native/sikh552-rider-face-turban-c163-jawfall163-sideburn-under-wrap/frames.json'
    h.checked(file,'230eb9ce847139284d6bffd954b49f08419a5df2eb5e0a45b414c955add7cb54')
    m=np.array(json.loads(file.read_text())['frames'][0]['camera_matrix']);scale=768/(2.15*1.15)
    world=np.array(head.matrix_world)
    def hairline(x):
        return np.interp(x,[405,429,448,472,504,546,588,605,625,649],[395,371,352,366,380,400,418,423,411,385])
    seen=[]
    for obj in list(bpy.context.scene.objects):
        if obj.hide_render or not obj.name.startswith('Beard |') or obj.type not in {'CURVE','MESH'}:continue
        pts,counts=geometry.surface(obj);tf=np.array(head.matrix_world.inverted_safe()@obj.matrix_world);inv=np.linalg.inv(tf)
        p=pts[:,:3]@tf[:3,:3].T+tf[:3,3];x,y,z=p.T.copy()
        angle=np.arctan2(x,-y-.68)
        lower=np.clip((-.45-z)/.55,0,1);centre=np.clip((-y-.62)/.47,0,1)
        p[:,1]+=.18*lower*centre**1.25
        cheek=np.exp(-((z+.96)/.48)**2);p[:,0]*=1-.090*cheek
        flank=np.sin(8*angle+3.9*z+.8*np.sin(3*angle-2.4*z))
        strand=np.sin(7.7*z+.6*np.sin(2.7*angle)+2*angle)
        p[:,0]+=.045*lower*strand*np.cos(angle)+.029*lower*flank*np.sin(angle)
        p[:,1]+=.045*lower*strand*np.sin(angle)-.029*lower*flank*np.cos(angle)
        pts[:,:3]=p@inv[:3,:3].T+inv[:3,3];geometry.assign(obj,pts,counts)
        mirror=p.copy();mirror[:,0]=-abs(mirror[:,0]);q=(mirror@world[:3,:3].T+world[:3,3]-m[:3,3])@m[:3,:3]
        px=384+scale*q[:,0];py=384-scale*q[:,1]
        behind=np.interp(py,[300,340,365,386,410,445,475,505],[446,445,434,420,413,404,395,387])
        upper=np.clip((py-hairline(px))/13,0,1)
        boundary=upper*np.clip((px-behind)/14,0,1)
        # Restrict to the lateral jaw; the chin and moustache have their own roots.
        side=np.clip((abs(x)-.51)/.16,0,1)*np.clip((665-px)/40,0,1)*np.clip((515-py)/49,0,1)
        coverage=1-side*(1-boundary)
        if obj.type=='CURVE':
            off=0
            for sp,n in zip(obj.data.splines,counts):
                r=np.empty(n,'f');sp.points.foreach_get('radius',r)
                sp.points.foreach_set('radius',(r*coverage[off:off+n]).astype('f'));off+=n
        else:
            mesh=obj.data;attr=mesh.attributes.new('Natural preauricular hair boundary','FLOAT','POINT');attr.data.foreach_set('value',coverage.astype('f'))
            for old in list(mesh.materials):
                if not old or not old.use_nodes:continue
                b=old.node_tree.nodes.get('Principled BSDF')
                if b is None:continue
                nt=old.node_tree;s=b.inputs['Alpha'];up=s.links[0].from_socket if s.links else None
                a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name=attr.name;prod=nt.nodes.new('ShaderNodeMath');prod.operation='MULTIPLY'
                if up:nt.links.new(up,prod.inputs[0])
                else:prod.inputs[0].default_value=s.default_value
                nt.links.new(a.outputs['Fac'],prod.inputs[1]);nt.links.new(prod.outputs[0],s)
        seen.append([obj.name,int((coverage<.5).sum())])
    # Sparse tapered growth starts on skin and angles down and forward as it
    # enters denser beard. Nothing is planted behind the lobe.
    rng=np.random.default_rng(556164);local=head.matrix_world.inverted()@Matrix(m.tolist())
    direction=(local.to_3x3()@Vector((0,0,-1))).normalized()
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    hair=bpy.data.curves.new('Soft preauricular skin growth','CURVE');hair.dimensions='3D';hair.bevel_depth=.00142;hair.bevel_resolution=0
    ob=bpy.data.objects.new('Beard | individual sideburn follicles',hair);bpy.context.scene.collection.objects.link(ob);ob.parent=head
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:hair.materials.append(mat)
    for _ in range(3100):
        xx=rng.uniform(428,598);yy=hairline(xx)+rng.normal(7.5,7)
        origin=local@Vector(((xx-384)/scale,(384-yy)/scale,0));p,n,_,_=skin.ray_cast(origin,direction,25)
        if p is None:continue
        end=local.to_3x3()@Vector((rng.uniform(-2,7)/scale,-rng.uniform(8,21)/scale,0))
        t=np.linspace(0,1,7);path=np.array(p)[None,:]+t[:,None]*np.array(end)[None,:]+np.outer(.001+.009*np.sin(t*2.8),np.array(n))
        for sign in (-1,1):
            coords=path.copy();coords[:,0]=abs(coords[:,0])*sign
            sp=hair.splines.new('POLY');sp.points.add(6);sp.material_index=int(rng.choice(4,p=[.25,.49,.23,.03]))
            sp.points.foreach_set('co',np.column_stack((coords,np.ones(7))).astype('f').ravel());sp.points.foreach_set('radius',np.array([.28,.61,.70,.65,.50,.25,.03],'f'))
    return dict(reference_volume=True,rooted_cheek_fibres=len(hair.splines),thinned_layers=seen,front_recession=.18)
