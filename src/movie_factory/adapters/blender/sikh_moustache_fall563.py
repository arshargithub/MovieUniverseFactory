"""Grow short rooted lip hairs in the two downhill fans on the actual fitted lip."""
import json
import numpy as np


def fit(bpy,head,root,h,outer=False):
    guide=root/'results/sikh562-groom/wing-guide.npz'
    h.checked(guide,'a9bcd4dac386a7ec7b50e4bbb225cbf6ab94610378ff869d2ed7d13b547fe382')
    alpha=np.load(guide,allow_pickle=False)['alpha']
    rows,cols=alpha.shape
    bed=bpy.data.objects['Moustache | traced wings on fitted lip']
    mesh=bed.data
    xyz=np.empty((len(mesh.vertices),3),'f')
    mesh.vertices.foreach_get('co',xyz.ravel())
    xyz=xyz.reshape(rows,cols,3)
    dv,du=np.gradient(xyz,axis=(0,1))
    normal=np.cross(dv,du)
    normal/=np.maximum(1.e-7,np.linalg.norm(normal,axis=2))[:,:,None]
    normal*=np.where(normal[:,:,1]>0,-1,1)[:,:,None]
    cam=np.asarray(json.loads((root/'.runtime/factory-native/sikh552-rider-face-turban-c219-lowerattached562-front/frames.json').read_text())['frames'][0]['camera_matrix'])
    T=np.asarray(bed.matrix_world)
    screen=(xyz@T[:3,:3].T+T[:3,3]-cam[:3,3])@cam[:3,:2]*(768/(3.82*1.15))
    screen[:,:,0]+=384
    screen[:,:,1]=384-screen[:,:,1]
    sy,sx=np.gradient(screen,axis=(0,1))

    def at(field,u,v):
        u=np.clip(u,0,cols-1.001);v=np.clip(v,0,rows-1.001)
        x=u.astype(int);y=v.astype(int);a=u-x;b=v-y
        if field.ndim==3:a=a[:,None];b=b[:,None]
        return (1-b)*((1-a)*field[y,x]+a*field[y,x+1])+b*((1-a)*field[y+1,x]+a*field[y+1,x+1])

    for obj in bpy.context.scene.objects:
        if not outer and obj.name.startswith('Moustache |') and obj!=bed:obj.hide_render=True;obj.hide_viewport=True
    color=mesh.color_attributes['Wing pigment']
    rgba=np.empty((rows*cols,4),'f');color.data.foreach_get('color',rgba.ravel())
    rgba[:,:3]=[.012,.0088,.0068];rgba[:,3]=alpha.ravel()*.19
    color.data.foreach_set('color',rgba.ravel())
    data=bpy.data.curves.new('Short downhill moustache fibres','CURVE')
    data.dimensions='3D';data.bevel_depth=.0018 if outer else .00215;data.bevel_resolution=1
    hair=bpy.data.objects.new('Moustache | long overlapping diagonal fibres' if outer else 'Moustache | downward and outward rooted fans',data)
    bpy.context.scene.collection.objects.link(hair);hair.parent=bed.parent;hair.matrix_world=bed.matrix_world.copy()
    palette=[.005,.012,.025,.047,.081,.125,.176] if outer else [.006,.011,.019,.032,.050,.076,.105]
    for value in palette:
        mat=bpy.data.materials.new('Lip hair | umber');mat.use_nodes=True
        bs=mat.node_tree.nodes.get('Principled BSDF')
        bs.inputs['Base Color'].default_value=(value,value*.79,value*.65,1)
        bs.inputs['Roughness'].default_value=.62;bs.inputs['Specular IOR Level'].default_value=.21
        data.materials.append(mat)
    rng=np.random.default_rng(563222 if outer else 563221)
    # A few neighbouring hairs share an inclination and pigment, but emerge
    # at separate follicles. Outer thirds curve around the corner of the lip.
    n=1250 if outer else 2300
    u=rng.uniform(3,cols-4,n);v=rng.uniform(2,rows-4,n)
    if outer:
        guides=np.load(guide,allow_pickle=False)
        upper=np.interp(u,np.arange(cols),guides['top'])-411
        lower=np.interp(u,np.arange(cols),guides['bottom'])-411
        v=upper+(lower-upper)*rng.uniform(.01,.61,n)
    valid=rng.random(n)<at(alpha,u,v)
    u=u[valid];v=v[valid];n=len(u);copies=3 if outer else 7
    tone=np.repeat(rng.choice(6,n,p=[.12,.25,.25,.22,.12,.04]),copies)
    if outer:
        # Neighbours follow the same distinct lock for most of its run. The
        # crest and shadow of the group remain readable at portrait distance.
        pigment=np.load(guide,allow_pickle=False)['pigment']
        value=at(pigment,u,v)
        tone=np.repeat(np.clip(np.digitize(value,np.quantile(value,[.10,.28,.47,.64,.82,.95])),0,6),copies)
    tilt=np.repeat(rng.normal(0,.12,n),copies)
    u=np.repeat(u,copies)+rng.normal(0,1.15,n*copies)
    v=np.repeat(v,copies)+rng.normal(0,1.55,n*copies)
    n=len(u);xy=at(screen,u,v);dist=np.abs(xy[:,0]-382)
    sign=np.where(xy[:,0]<382,-1.,1.)
    phi=np.interp(dist,[0,8,27,50,74,100],[.20,.37,.55,.71,.77,.61])+tilt+rng.normal(0,.047,n)
    speed=rng.uniform(.74,1.10,n)
    lifetime=rng.integers(10,31,n)
    if outer:lifetime=rng.integers(21,43,n)
    step_count=44 if outer else 32;paths=[];counts=np.zeros(n,int)
    live=at(alpha,u,v)>.14;phase=rng.uniform(0,6.28,n);height=rng.uniform(.005,.019,n)
    if outer:
        edge_extension=rng.uniform(.6,3.7,n)
        height=rng.uniform(.014,.036,n)
    for k in range(step_count):
        # Downhill is defined after the native lip clearance deformation.
        # This avoids converting a steep reference strand into a horizontal one.
        t=k/np.maximum(lifetime,1)
        uvx=at(sx,u,v);uvy=at(sy,u,v)
        a=phi+.14*t+.09*np.sin(phase+3*t)
        dx=sign*np.sin(a)*speed;dy=np.cos(a)*speed
        det=uvx[:,0]*uvy[:,1]-uvy[:,0]*uvx[:,1]
        if outer:
            lo=np.interp(u,np.arange(cols),guides['bottom'])-411
            # Avoid painting a hard common cut line. Short tips overlap the
            # edge by different amounts, with no wholesale shift of the lip.
            live&=(v<lo+edge_extension)&(u>3)&(u<cols-4)&(det>.16)&(k<=lifetime)
        else:
            live&=(at(alpha,u,v)>.11)&(det>.16)&(k<=lifetime)
        counts+=live
        rise=.001+height*(.2+.8*np.sin(np.pi*np.clip(t,0,1)))+.005*t
        if outer:
            rise=.004+height*np.sin(np.pi*(.09+.81*np.clip(t,0,1)))+.007*t
        paths.append(at(xyz,u,v)+rise[:,None]*at(normal,u,v))
        d=np.maximum(.2,det)
        u+=np.clip((uvy[:,1]*dx-uvy[:,0]*dy)/d,-2.2,2.2)
        v+=np.clip((uvx[:,0]*dy-uvx[:,1]*dx)/d,-1.4,2.5)
    paths=np.array(paths).transpose(1,0,2)
    for i in np.flatnonzero(counts>=4):
        length=counts[i];sp=data.splines.new('POLY');sp.points.add(length-1)
        sp.points.foreach_set('co',np.column_stack((paths[i,:length],np.ones(length))).astype('f').ravel())
        t=np.linspace(0,1,length)
        rad=rng.uniform(.62,1.19)*(.57+.43*np.sin(np.pi*t))*(1-.94*t**2.7)
        sp.points.foreach_set('radius',rad.astype('f'))
        sp.material_index=int(np.clip(tone[i]+rng.choice([-1,0,1],p=[.19,.58,.23]),0,6))
    return {('long_diagonal_hairs563' if outer else 'moustache_fall563'):len(data.splines)}
