"""Build a continuous short coat and overlapping, independently turning jaw wisps."""
import json
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def ease(x):
    x=np.clip(x,0.,1.)
    return x*x*(3.-2.*x)


def build(bpy,head,root,checks,geometry):
    controls=root/'results/sikh562-groom/guides.npz'
    checks.checked(controls,'2111a7baed35285726e2b84f94b5a01c6f99d339ff4d6eb17eb581501e67b588')
    pose=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-profile/frames.json'
    checks.checked(pose,'85aad5ee6afbcd174e4f59adefdbf1cfa670740ee7d050750db3e3fc5c210cc6')
    camera=np.asarray(json.loads(pose.read_text())['frames'][0]['camera_matrix'])
    transform=np.asarray(head.matrix_world);inv=np.linalg.inv(transform)
    basis,origin=camera[:3,:3],camera[:3,3]
    scale=768/(3.82*1.15)
    def upper(x):
        return np.interp(x,[58,95,110,125,150,178,199,218,240],[419,401,398,374,345,317,282,295,357])
    def footprint(x,y):
        return ease((x-61)/36)*ease((241-x)/31)*ease((y-upper(x)+8)/17)*ease((558-y)/41)
    layers=[];sample=[]
    for ob in bpy.context.scene.objects:
        if not ob.name.startswith('Beard |') or ob.hide_render or ob.type not in ('MESH','CURVE'):continue
        pts,counts=geometry.surface(ob);matrix=np.asarray(ob.matrix_world)
        world=pts[:,:3]@matrix[:3,:3].T+matrix[:3,3]
        pix=(world-origin)@basis*scale
        x=239+pix[:,0];y=325-pix[:,1];z=pix[:,2]
        ix=np.flatnonzero((x>42)&(x<260)&(y>268)&(y<580))
        if len(ix):
            sample.append(np.column_stack((x[ix],y[ix],z[ix])))
            layers.append((ob,pts,counts,matrix,ix,x[ix],y[ix],z[ix]))
    sample=np.concatenate(sample);Y=np.arange(268,581,3);X=np.arange(42,261,3)
    surface=np.full((len(Y),len(X)),np.nan);bare=surface.copy()
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    ray=(head.matrix_world.inverted_safe().to_3x3()@Vector(-basis[:,2])).normalized()
    for j,y in enumerate(Y):
        stripe=sample[abs(sample[:,1]-y)<4]
        for i,x in enumerate(X):
            near=stripe[abs(stripe[:,0]-x)<4,2]
            if len(near):surface[j,i]=np.quantile(near,.97)
            world=origin+((x-239)*basis[:,0]+(325-y)*basis[:,1])/scale
            hit=skin.ray_cast(Vector(inv[:3,:3]@world+inv[:3,3]),ray,28)[0]
            if hit is not None:bare[j,i]=(transform[:3,:3]@np.asarray(hit)+transform[:3,3]-origin)@basis[:,2]*scale
    for j,row in enumerate(bare):
        ok=np.isfinite(row)
        if ok.any():row[:]=np.interp(X,X[ok],row[ok])
        elif j:row[:]=bare[j-1]
    surface=np.maximum(bare,np.where(np.isfinite(surface),surface,bare))
    for _ in range(10):
        p=np.pad(surface,1,mode='edge')
        surface=(4*surface+p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,2:]+p[1:-1,:-2])/8
    def at(grid,x,y):
        u=np.clip((x-X[0])/3,0,len(X)-1.01);v=np.clip((y-Y[0])/3,0,len(Y)-1.01)
        i=u.astype(int);j=v.astype(int);f=u-i;g=v-j
        return (1-f)*((1-g)*grid[j,i]+g*grid[j+1,i])+f*((1-g)*grid[j,i+1]+g*grid[j+1,i+1])
    # Compress inherited surface detail into a continuous, recessed short coat.
    # Preserve every face and all backing opacity across the new wisps.
    for ob,pts,counts,matrix,ix,x,y,z in layers:
        weight=footprint(x,y)*ease((z-at(surface,x,y)+48)/31)
        delta=9*weight if ob.type=='MESH' else 13*weight
        if ob.name.endswith(('skin through jaw lock','near cheek traced density transition')):
            delta+=12*weight
        pts[ix,:3]-=delta[:,None]*np.linalg.solve(matrix[:3,:3],basis[:,2])/scale
        geometry.assign(ob,pts,counts)
    data=np.load(controls,allow_pickle=False)
    rng=np.random.default_rng(562);t=np.linspace(0,1,32)
    curves=bpy.data.curves.new('Cheek | undercoat and interleaved groups','CURVE')
    curves.dimensions='3D';curves.bevel_depth=.0021;curves.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | neighbouring growth and open tips',curves)
    bpy.context.scene.collection.objects.link(obj);obj.parent=head
    pigments=[.008,.014,.026,.046,.076,.115]
    for val in pigments:
        mat=bpy.data.materials.new('Jaw | umber fibre');mat.use_nodes=True
        sh=mat.node_tree.nodes['Principled BSDF']
        sh.inputs['Base Color'].default_value=(val,val*.81,val*.67,1)
        sh.inputs['Roughness'].default_value=.68;sh.inputs['Specular IOR Level'].default_value=.22
        curves.materials.append(mat)
    groups=[0,0,0]
    for guide,(kind,lum,contrast,seed) in zip(data['xy'],data['properties']):
        kind=int(kind);gx,gy=guide.T;area=footprint(gx,gy)
        if rng.random()>area.mean():continue
        groups[kind]+=1
        tang=np.gradient(guide,axis=0);tang/=np.maximum(.01,np.linalg.norm(tang,axis=1))[:,None]
        normal=np.column_stack((tang[:,1],-tang[:,0]))
        # Lock silhouettes come from adjacent fibre groups with different bends.
        # Each free end takes a separate route through depth and partly fans out.
        radius=rng.uniform(*[(.5,1.2),(1.2,3.4),(2.3,5.3)][kind])
        curl=rng.uniform(.6,1.5)*np.pi;phase=rng.uniform(0,6.28)
        depth_phase=rng.uniform(-1,1)
        z_skin=at(bare,gx,gy);z_coat=at(surface,gx,gy)
        attached=ease((gy-upper(gx)-4)/43)
        under=np.maximum(z_skin+.28,z_coat-9)
        envelope=z_skin+(under-z_skin)*attached
        extension=ease(t/.3)*ease((gy-upper(gx))/23)
        center=envelope+extension*(3+kind*2.7+3.1*np.sin(phase+t*curl)+3*depth_phase)
        base=int(np.clip((np.clip(lum,14,64)-14)/12 + contrast*.05,0,4))
        for k in range([4,8,12][kind]):
            r=rng.uniform(.1,1.)**.55;az=rng.uniform(0,6.28)
            a=az+curl*t
            cross=radius*r*np.sin(a)
            cross+=rng.uniform(-2.9,2.9)*ease((t-.56)/.44)+rng.uniform(.15,.85)*np.sin(phase+rng.uniform(7,18)*t)
            x=gx+normal[:,0]*cross;y=gy+normal[:,1]*cross
            z=center+radius*r*np.cos(a)+rng.uniform(-1,1)*extension
            length=rng.integers(21,33);ix=slice(0,length)
            # A strand rooted below longer hair emerges gradually. Preserve its
            # actual surface contact where the start is visible at the hairline.
            z[0]=min(z[0],at(bare,x[:1],y[:1])[0]+.16)
            z[1:3]=np.minimum(z[1:3],z[0]+np.maximum(0,z[3]-z[0])*np.array([.38,.77]))
            world=origin+((x[ix]-239)[:,None]*basis[:,0]+(325-y[ix])[:,None]*basis[:,1]+z[ix,None]*basis[:,2])/scale
            pos=world@inv[:3,:3].T+inv[:3,3]
            sp=curves.splines.new('POLY');sp.points.add(length-1)
            sp.material_index=int(np.clip(base+rng.choice([-1,0,1],p=[.2,.61,.19]),0,5))
            sp.points.foreach_set('co',np.column_stack((pos,np.ones(length))).astype('f').ravel())
            tt=np.linspace(0,1,length)
            rad=rng.uniform(.66,1.2)*(.3+.7*ease(tt/.2))*(1-tt**2.4)*np.minimum(1,1.8*area[ix]+.04)
            sp.points.foreach_set('radius',rad.astype('f'))
    return dict(reference_volume=True,neighbors562=True,groups=groups,individual_fibres=len(curves.splines))
