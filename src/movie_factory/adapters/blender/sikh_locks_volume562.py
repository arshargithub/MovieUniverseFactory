"""Build independent, overlapping clumps with a cross-section, a tapered tip and soft split edges."""
import json
import numpy as np

def ease(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)

def fit(bpy,head,root,h,geo):
    packet=root/'results/sikh562-groom/lock-centrelines.npz'
    h.checked(packet,'a12fae72d989baca2e6bbf44be83cafb74d3316152e8db80513ff71555c9ea8d')
    guides=np.load(packet,allow_pickle=False);H=np.asarray(head.matrix_world);scale=768/(3.82*1.15)
    F,S=[np.array(json.loads((root/f'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-{k}/frames.json').read_text())['frames'][0]['camera_matrix']) for k in ('front','profile')]
    basis=np.array([F[:3,0],S[:3,0],F[:3,1]]);org=np.array([F[:3,3]@basis[0],S[:3,3]@basis[1],F[:3,3]@basis[2]])
    invbasis=np.linalg.inv(basis)
    def to_world(x,s,y):return (np.stack([x-384,s-239,384-y],axis=-1)/scale+org)@invbasis.T
    rows=[390,425,454,475,500,525,540,555,570,585,600,615,630,645,660,675,682,689,697]
    lf=[252,243,235,231,231,234,237,242,247,250,259,269,280,292,306,326,344,365,380]
    rt=[505,504,506,508,507,506,508,509,503,499,497,492,484,473,459,444,428,400,384]
    pf=[83,72,66,57,49,41,39,39,41,42,44,46,49,54,61,69,79,87,98]
    bk=[237,240,241,242,240,235,230,224,217,207,188,177,162,149,132,118,114,108,105]
    def bounds(y):return [np.interp(y,rows,l) for l in [lf,rt,pf,bk]]
    rng=np.random.default_rng(205562)
    by_view=[[] for i in range(2)]
    for guide,(view,tier,width,phase,var) in zip(guides['path'],guides['opt']):
        view=int(view);tier=int(tier);n=len(guide);t=np.linspace(0,1,n)[:,None]
        # The two fields overlap on the turning plane of the jaw. Each lock
        # nevertheless has one uninterrupted three-dimensional centreline.
        for side in ([1,-1] if view else [1]):
            u=np.linspace(-1,1,21)[None,:]
            tangent=np.gradient(guide,axis=0);tangent/=np.maximum(.1,np.linalg.norm(tangent,axis=1))[:,None]
            normal=np.stack([-tangent[:,1],tangent[:,0]],axis=1)
            broad=width*(.75+.33*np.sin(t*np.pi))*(1-.96*ease((t-.59)/.45))
            broad*=1+.14*np.sin(phase+7*t)
            shift=u*broad+.48*np.sin(phase+8*t+6*u)*t
            points=guide[:,None,:]+normal[:,None,:]*shift[:,:,None]
            sx,sy=points[...,0],points[...,1]
            y=sy+59 if view else sy.copy();l,r,p,q=bounds(y)
            mid=(l+r)*.5;mid2=(p+q)*.5;rx=np.maximum(3,(r-l)/2);dy=np.maximum(3,(q-p)/2)
            if view:
                s=sx.copy();co=np.clip((mid2-s)/dy,-.995,.995)
                sin=side*np.sqrt(1-co*co);x=mid+rx*sin
                if np.median(abs(sin))<.35:continue
            else:
                x=sx.copy();sin=np.clip((x-mid)/rx,-.995,.995)
                co=np.sqrt(1-sin*sin);s=mid2-dy*co
                if np.median(co)<.21:continue
            # The free end can finish independently of the sampled source's
            # collar edge. Texture coordinates still follow the original lock.
            free=ease((t-.45)/.55)
            y=y+(rng.uniform(-3,8) if not tier else rng.uniform(-2,4))*free
            ridge=(1-u*u)**.68
            tilt=rng.uniform(-.42,.42);depth=(4.5+2.2*np.sin(phase+4*t))*ridge+tilt*u*broad
            depth+=-2.4+ease(t/.26)*(4.4+2.0*np.sin(phase+3.8*t))+tier*.62
            x=x+sin*depth;s=s-co*depth
            w=to_world(x,s,y);v=(w-H[:3,3])@np.linalg.inv(H[:3,:3]).T
            # Soft edges narrow into small changing families of fibres.
            tooth=.12*np.cos(16*u+phase+3*t)+.06*np.cos(39*u+2*t)
            coverage=ease((1-np.abs(u)+.09*tooth)/(.22+.17*free))*ease(t/.15)*(.93-.15*free)
            coverage*=ease((y-493)/34)
            if view:coverage*=ease((sy-402)/36)
            texxy=points.copy()
            # At a distal tip carry its true pigment from a few pixels above,
            # while its entire visible width comes from the taper in geometry.
            texxy[...,1]-=2.5*free
            by_view[view].append((v,texxy,coverage))
    for view,locks in enumerate(by_view):
        pic='side' if view else 'front'
        source=root/f'results/sikh562-groom/locks-matte-{pic}.png'
        h.checked(source,['07ac2291d83c12ad576ce76f1c00bbd4cf153e83f200da21895865eb48f58fe5','6c028069f142af9b5af83513c060f97838bb82b06b4330542405578caa1fd971'][view])
        image=bpy.data.images.load(str(source),check_existing=False);image.pack()
        verts=[];faces=[];weights=[];uvs=[]
        for v,xy,a in locks:
            n,m=v.shape[:2];base=len(verts);verts.extend(v.reshape(-1,3).tolist())
            faces.extend([(base+j*m+i,base+j*m+i+1,base+(j+1)*m+i+1,base+(j+1)*m+i) for j in range(n-1) for i in range(m-1)])
            uv=np.stack([xy[...,0]/image.size[0],1-xy[...,1]/image.size[1]],axis=-1)
            weights.extend(a.ravel());uvs.extend(uv.reshape(-1,2))
        mesh=bpy.data.meshes.new('Separated jaw groups '+pic);mesh.from_pydata(verts,[],faces);mesh.update()
        o=bpy.data.objects.new('Beard | free group volumes '+pic,mesh);bpy.context.scene.collection.objects.link(o);o.parent=head
        mesh.polygons.foreach_set('use_smooth',np.ones(len(faces),bool))
        attr=mesh.attributes.new('Cloud of fibres','FLOAT','POINT');attr.data.foreach_set('value',np.asarray(weights,'f'))
        ids=np.array([p.vertex_index for p in mesh.loops]);uv=mesh.uv_layers.new(name='Hair along lock');uv.data.foreach_set('uv',np.asarray(uvs,'f')[ids].ravel())
        m=bpy.data.materials.new('Jaw | independently rooted dark locks');m.use_nodes=True;mesh.materials.append(m)
        nt=m.node_tree;bs=nt.nodes['Principled BSDF'];tex=nt.nodes.new('ShaderNodeTexImage');tex.image=image;tex.extension='EXTEND'
        a=nt.nodes.new('ShaderNodeAttribute');a.attribute_name='Cloud of fibres'
        nt.links.new(tex.outputs['Color'],bs.inputs['Base Color']);nt.links.new(a.outputs['Fac'],bs.inputs['Alpha'])
        nt.links.new(tex.outputs['Color'],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.36
        bs.inputs['Roughness'].default_value=.82;bs.inputs['Specular IOR Level'].default_value=.08
        bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.22;bump.inputs['Distance'].default_value=.017
        nt.links.new(tex.outputs['Color'],bump.inputs['Height']);nt.links.new(bump.outputs[0],bs.inputs['Normal'])
    return dict(individual_lock_volumes562=[len(g) for g in by_view])
