"""Follow the seated wings with lock-scale relief and tapered, crossing, directional hairs."""
import numpy as np

def grow(bpy,head,root,h):
    p=root/'results/sikh562-groom/wing-guide.npz'
    h.checked(p,'a9bcd4dac386a7ec7b50e4bbb225cbf6ab94610378ff869d2ed7d13b547fe382')
    data=np.load(p,allow_pickle=False);alpha=data['alpha'];pig=data['pigment'];flow=data['flow'];nr,nc=alpha.shape
    bed=bpy.data.objects['Moustache | traced wings on fitted lip']
    arr=np.empty(len(bed.data.vertices)*3,'f');bed.data.vertices.foreach_get('co',arr);arr=arr.reshape(nr,nc,3)
    vaxis,uaxis=np.gradient(arr,axis=(0,1));norm=np.cross(vaxis,uaxis);norm/=np.maximum(1e-8,np.linalg.norm(norm,axis=2))[:,:,None]
    norm*=np.where(norm[:,:,1]>0,-1,1)[:,:,None]
    def at(a,u,v):
        u=np.clip(u,0,nc-1.01);v=np.clip(v,0,nr-1.01);i=u.astype(int);j=v.astype(int);f=u-i;g=v-j
        if a.ndim>2:f=f[:,None];g=g[:,None]
        return (1-f)*((1-g)*a[j,i]+g*a[j+1,i])+f*((1-g)*a[j,i+1]+g*a[j+1,i+1])
    # Add shallow physical relief following light and dark hairs in the guide.
    # Fade to zero at the lip edge to preserve the seated placement.
    relief=np.clip((pig-.035)/.055,-.5,1)*.008*alpha
    bed.data.vertices.foreach_set('co',(arr+norm*relief[:,:,None]).astype('f').ravel());bed.data.update()
    root_mat=bed.data.materials[0];nt=root_mat.node_tree
    b=nt.nodes.get('Principled BSDF');vcol=next(n for n in nt.nodes if n.type=='VERTEX_COLOR')
    bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.32;bump.inputs['Distance'].default_value=.025
    nt.links.new(vcol.outputs['Color'],bump.inputs['Height']);nt.links.new(bump.outputs['Normal'],b.inputs['Normal'])
    curves=bpy.data.curves.new('Moustache | separate sweeping locks','CURVE');curves.dimensions='3D';curves.bevel_depth=.0025;curves.bevel_resolution=1
    obj=bpy.data.objects.new('Moustache | fine ends of swept groups',curves);bpy.context.scene.collection.objects.link(obj);obj.parent=head
    levels=[.008,.015,.027,.048,.078,.120,.165]
    for l in levels:
        m=bpy.data.materials.new('Wing | distinct brown-black shafts');m.use_nodes=True
        bs=m.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(l,l*.78,l*.62,1);bs.inputs['Roughness'].default_value=.57;bs.inputs['Specular IOR Level'].default_value=.28
        curves.materials.append(m)
    rng=np.random.default_rng(562197)
    for _ in range(560):
        u=rng.uniform(5,nc-6);hi=np.interp(u,np.arange(nc),data['top'])-411;lo=np.interp(u,np.arange(nc),data['bottom'])-411
        v=hi+(lo-hi)*rng.uniform(.02,.76)
        if at(alpha,np.array([u]),np.array([v]))[0]<.54:continue
        sign=np.sign(u+286-382);seed=np.array([u,v]);n=22
        intensity=rng.uniform(.8,1.5);phase=rng.uniform(0,6.28)
        heading=np.array([sign*.40,1.]);points=[]
        for j in range(n):
            a0=at(alpha,np.array([u]),np.array([v]))[0]
            if a0<.19:break
            points.append([u,v]);direction=np.array([at(layer,np.array([u]),np.array([v]))[0] for layer in flow])
            if np.dot(direction,heading)<0:direction=-direction
            heading=.49*heading+.34*direction+.17*np.array([sign*.55,.9]);heading/=np.linalg.norm(heading)
            u+=heading[0]*intensity;v+=heading[1]*intensity
        if len(points)<7:continue
        xy=np.array(points);t=np.linspace(0,1,len(xy));axis=np.gradient(xy,axis=0);axis/=np.maximum(1e-6,np.linalg.norm(axis,axis=1))[:,None]
        cross=np.column_stack((axis[:,1],-axis[:,0]));tint=int(np.clip((np.median(at(pig,*xy.T))+.003)/.018,0,5))
        for k in range(rng.integers(5,13)):
            roll=rng.uniform(0,6.28);width=rng.uniform(.5,2.2);az=roll+2.9*t+phase
            path=xy+cross*(width*np.sin(az)*np.sin(np.pi*(t*.82+.05)))[:,None]
            reach=rng.integers(max(6,len(t)-6),len(t)+1);uu,vv=path[:reach].T
            rad=np.sin(t[:reach]*np.pi)*rng.uniform(.004,.012)+.0015+width*np.cos(az[:reach])*.002
            pos=at(arr,uu,vv)+rad[:,None]*at(norm,uu,vv)
            sp=curves.splines.new('POLY');sp.points.add(reach-1);sp.points.foreach_set('co',np.column_stack((pos,np.ones(reach))).astype('f').ravel())
            tt=np.linspace(0,1,reach);sp.points.foreach_set('radius',(rng.uniform(.68,1.08)*(.55+.45*np.sin(np.pi*tt))*(1-tt**2.6)).astype('f'))
            sp.material_index=int(np.clip(tint+rng.choice([-1,0,1,2],p=[.26,.33,.32,.09]),0,len(levels)-1))
    return dict(wing_groups562=True,group_fibres=len(curves.splines))
