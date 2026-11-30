"""Root irregular, curling boundary hairs on the actual beard volume all around the jaw."""
import numpy as np

def ease(v):
    v=np.clip(v,0,1);return v*v*(3-2*v)

def grow(bpy,head,geometry):
    inv=np.linalg.inv(np.asarray(head.matrix_world));cloud=[]
    for o in bpy.context.scene.objects:
        if o.hide_render or not o.name.startswith('Beard |') or o.type not in ('MESH','CURVE'):continue
        m=inv@np.asarray(o.matrix_world)
        pts,_=geometry.surface(o)
        cloud.append(pts[::4,:3]@m[:3,:3].T+m[:3,3])
    a=np.concatenate(cloud)
    bottom,q30,q60=np.quantile(a[:,2],[.003,.30,.64])
    sector_z=np.linspace(bottom+.025,q60,22)
    sector_phi=np.linspace(-np.pi,np.pi,81)
    rng=np.random.default_rng(562191)
    # Follow the moving centre of individual horizontal slices. This keeps the
    # side roots wrapped onto the beard, including those hidden from the front.
    roots=[]
    for zi,z in enumerate(sector_z):
        row=a[np.abs(a[:,2]-z)<.045]
        if len(row)<100:continue
        center=(np.quantile(row[:,:2],.015,axis=0)+np.quantile(row[:,:2],.985,axis=0))*.5
        xy=row[:,:2]-center;angle=np.arctan2(xy[:,0],-xy[:,1])
        for phi in sector_phi[:-1]:
            dist=np.abs((angle-phi+np.pi)%(2*np.pi)-np.pi)
            samples=row[dist<.10];diff=xy[dist<.10]
            if len(samples)<10:continue
            radial=np.linalg.norm(diff,axis=1)
            near=samples[(radial>np.quantile(radial,.79))&(radial<np.quantile(radial,.97))]
            if not len(near):continue
            # Clustered growth on the lateral edges and below the chin; keep the
            # front chin silhouette clear rather than coating its entire surface.
            select=.14+.28*abs(np.sin(phi))**2+.29*ease((q30-z)/.21)
            if np.cos(phi)<-.4:select*=.27
            if rng.random()>select:continue
            anchor=near[rng.integers(len(near))]
            roots.append((anchor,phi,z))
    data=bpy.data.curves.new('Jaw | free curling boundary','CURVE')
    data.dimensions='3D';data.bevel_depth=.0024;data.bevel_resolution=0
    ob=bpy.data.objects.new('Beard | irregular free curling boundary',data)
    bpy.context.scene.collection.objects.link(ob);ob.parent=head
    for val in [.009,.016,.027,.042,.064,.093]:
        m=bpy.data.materials.new('Beard | loose edge hair');m.use_nodes=True
        bs=m.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(val,val*.83,val*.68,1)
        bs.inputs['Roughness'].default_value=.70;bs.inputs['Specular IOR Level'].default_value=.19
        data.materials.append(m)
    for anchor,phi,z in roots:
        normal=np.array([np.sin(phi),-np.cos(phi),0])
        tangent=np.array([np.cos(phi),np.sin(phi),0])
        r=rng.uniform(.019,.055)
        length=rng.uniform(.11,.29)
        phase=rng.uniform(-.75,.75);bend=rng.uniform(2.8,7.4)
        twist=rng.choice([-1,1]);sweep=rng.uniform(-.06,.06);out=rng.uniform(.036,.09)
        for k in range(rng.integers(4,12)):
            t=np.linspace(0,rng.uniform(.74,1.0),28)
            cycle=phase+t*bend
            radius=r*rng.uniform(.76,1.16)
            along=twist*radius*(np.sin(cycle)-np.sin(phase))+sweep*t+rng.uniform(-.023,.023)*t**1.6
            outer=out*ease(t/.46)-.026+radius*.52*(np.cos(phase)-np.cos(cycle))
            down=-length*t+(np.sin(cycle)-np.sin(phase))*radius*.48
            strand=anchor+outer[:,None]*normal+along[:,None]*tangent
            strand[:,2]+=down
            strand+=rng.normal(0,.0042,(1,3))
            sp=data.splines.new('POLY');sp.points.add(len(t)-1)
            sp.points.foreach_set('co',np.column_stack((strand,np.ones(len(t)))).astype('f').ravel())
            u=t/t[-1];rad=rng.uniform(.52,1.15)*(.48+.52*ease(u/.22))*(1-u**2.5)
            sp.points.foreach_set('radius',rad.astype('f'))
            sp.material_index=int(rng.choice(6,p=[.19,.29,.26,.15,.08,.03]))
    return dict(fringe562=True,loose_groups=len(roots),loose_boundary_fibres=len(data.splines))
