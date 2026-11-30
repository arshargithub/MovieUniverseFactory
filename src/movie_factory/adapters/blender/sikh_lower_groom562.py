"""Construct the lower beard as overlapping fibre groups on its actual native envelope."""
import json
import numpy as np


def ease(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)


def build(bpy,head,root,h,geometry,retain_hem=False,protect_chin=False):
    controls=root/'results/sikh562-groom/lower-guides.npz'
    h.checked(controls,'7e9d772529347141d4b91cc2277897fd99bde24ec0b0785bf31afb03430b1ba9')
    record=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json'
    h.checked(record,'f0d176f1a8c3409e3deedbe7960d74160ff860ff711fbdf5a02538ce7f280ec5')
    cam=np.asarray(json.loads(record.read_text())['frames'][0]['camera_matrix'])
    basis,origin=cam[:3,:3],cam[:3,3];scale=768/(3.82*1.15)
    inv=np.linalg.inv(np.asarray(head.matrix_world))
    X=np.arange(204,566,3);Y=np.arange(460,721,3)
    samples=[];layers=[]
    for ob in bpy.context.scene.objects:
        if not ob.name.startswith('Beard |') or ob.hide_render or ob.type not in ('MESH','CURVE'):continue
        pts,counts=geometry.surface(ob);mat=np.asarray(ob.matrix_world)
        world=pts[:,:3]@mat[:3,:3].T+mat[:3,3]
        camxyz=(world-origin)@basis*scale
        x=384+camxyz[:,0];y=384-camxyz[:,1];z=camxyz[:,2]
        if ob.name=='Beard | neighbouring growth and open tips':
            # Feather the inward-facing portion of the cheek until the original
            # lip corners and the moustache-cheek junction are both readable.
            margin=np.interp(y,[370,395,416,439,470,491,516,544,570],[485,480,472,461,452,444,426,395,369])
            keep=.03+.97*ease((x-margin+3)/30)
            keep=1-(1-keep)*ease((y-348)/45)*ease((583-y)/35)
            sizes=np.r_[0,np.cumsum(counts)]
            for sp,a,b in zip(ob.data.splines,sizes[:-1],sizes[1:]):
                rr=np.empty(b-a,'f');sp.points.foreach_get('radius',rr)
                sp.points.foreach_set('radius',(rr*keep[a:b]).astype('f'))
        ix=np.flatnonzero((x>=X[0])&(x<=X[-1])&(y>=Y[0])&(y<=Y[-1]))
        if len(ix):
            samples.append(np.column_stack((x[ix],y[ix],z[ix])))
            layers.append((ob,pts,counts,mat,ix,x[ix],y[ix],z[ix]))
    sample=np.concatenate(samples)
    field=np.full((len(Y),len(X)),np.nan)
    for j,y in enumerate(Y):
        band=sample[np.abs(sample[:,1]-y)<3.8]
        for i,x in enumerate(X):
            zz=band[np.abs(band[:,0]-x)<3.8,2]
            if len(zz):field[j,i]=np.quantile(zz,.95)
    for j,row in enumerate(field):
        ok=np.isfinite(row)
        if ok.any():row[:]=np.interp(X,X[ok],row[ok])
        elif j:row[:]=field[j-1]
    for j in range(len(field)-2,-1,-1):
        if not np.isfinite(field[j]).all():field[j]=field[j+1]
    for _ in range(12):
        pad=np.pad(field,1,mode='edge');field=(4*field+pad[:-2,1:-1]+pad[2:,1:-1]+pad[1:-1,:-2]+pad[1:-1,2:])/8
    def depth(x,y):
        a=np.clip((x-X[0])/3,0,len(X)-1.01);b=np.clip((y-Y[0])/3,0,len(Y)-1.01)
        i=a.astype(int);j=b.astype(int);f=a-i;g=b-j
        return (1-f)*((1-g)*field[j,i]+g*field[j+1,i])+f*((1-g)*field[j,i+1]+g*field[j+1,i+1])
    def hem(x):
        return np.interp(x,[221,231,236,248,265,288,309,335,368,396,429,457,478,496,509,517],
          [470,521,549,580,608,641,661,677,685,686,675,663,641,603,546,475])
    if retain_hem:
        mask=root/'results/sikh562-groom/front-occupancy.npz'
        h.checked(mask,'83fdafb35fe6987cdbde2434a116106c378346d8c6e978139603d9dce107a5ca')
        coverage=np.load(mask,allow_pickle=False)['coat']
    def inside(x,y):
        return coverage[np.clip((y/2).astype(int),0,383),np.clip((x/2).astype(int),0,383)]
    for ob,pts,counts,mat,ix,x,y,z in layers:
        front=ease((z-depth(x,y)+56)/43)
        inset=ease((y-481)/44)*front
        up=np.maximum(0,y-hem(x)+21)*.80*ease((y-541)/65)
        if protect_chin:
            keep=ease((np.abs(x-382)-32)/25)+ease((y-510)/25)
            inset*=np.clip(keep,0,1)
        if retain_hem:
            # Keep the supporting hem continuous, including outlying filaments.
            up=np.minimum(up*.12,2.5)
        world_delta=(up[:,None]*basis[:,1]-7.8*inset[:,None]*basis[:,2])/scale
        pts[ix,:3]+=world_delta@np.linalg.inv(mat[:3,:3]).T;geometry.assign(ob,pts,counts)
    data=np.load(controls,allow_pickle=False)
    rng=np.random.default_rng(562188);all_t=np.linspace(0,1,32)
    curves=bpy.data.curves.new('Lower jaw | overlapping locks','CURVE')
    curves.dimensions='3D';curves.bevel_depth=.0029;curves.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | lower jaw fine and coarse locks',curves)
    bpy.context.scene.collection.objects.link(obj);obj.parent=head
    for val in [.007,.012,.020,.034,.052,.078,.105,.142]:
        m=bpy.data.materials.new('Beard | lower lock umber');m.use_nodes=True
        bs=m.node_tree.nodes['Principled BSDF']
        bs.inputs['Base Color'].default_value=(val,val*.83,val*.70,1)
        bs.inputs['Roughness'].default_value=.64;bs.inputs['Specular IOR Level'].default_value=.23
        curves.materials.append(m)
    for guide,(kind,n,light,contrast) in zip(data['xy'],data['props']):
        kind=int(kind);n=int(n);g=guide[:n]
        t=all_t[:n];gx,gy=g.T
        if retain_hem:
            gy=gy+13.0*ease((gy-557)/126)
        if rng.random()>ease((gy[0]-476)/28):continue
        if retain_hem and rng.random()>max(.03,inside(gx[:4],gy[:4]).mean()):continue
        axis=np.gradient(g,axis=0);axis/=np.maximum(.01,np.linalg.norm(axis,axis=1))[:,None]
        normal=np.stack((axis[:,1],-axis[:,0]),axis=1)
        phase=rng.uniform(0,6.28);curl=rng.uniform(2.1,5.0)
        r=rng.uniform(*[(1.2,2.7),(2.4,5.6),(3.5,7.4)][kind])
        # Each group emerges from underneath its neighbour, lifts in relief
        # and rolls back into depth as its smaller fibres diverge at the tip.
        envelope=depth(gx,np.minimum(gy,hem(gx)-12))
        group_z=envelope-3+ease(t/.31)*(4+kind*2+r*np.sin(t*curl+phase)+rng.uniform(-2,2))
        pigment=int(np.clip((light-14)/9 + contrast*.1,0,6))
        if retain_hem:
            pigment=max(0,pigment-1)
        for _ in range([5,8,12][kind]):
            rr=r*rng.uniform(.10,1.)**.55
            az=rng.uniform(0,6.28);a=az+t*curl
            spread=rr*np.sin(a)+rng.uniform(-4,4)*ease((t-.5)/.5)+rng.uniform(.15,1.)*np.sin(t*rng.uniform(8,14)+az)
            x=gx+normal[:,0]*spread;y=gy+normal[:,1]*spread;z=group_z+rr*np.cos(a)
            length=rng.integers(max(9,int(n*.67)),n+1)
            x=x[:length];y=y[:length];z=z[:length]
            world=origin+((x-384)[:,None]*basis[:,0]+(384-y)[:,None]*basis[:,1]+z[:,None]*basis[:,2])/scale
            co=world@inv[:3,:3].T+inv[:3,3]
            sp=curves.splines.new('POLY');sp.points.add(length-1)
            sp.points.foreach_set('co',np.column_stack((co,np.ones(length))).astype('f').ravel())
            tt=np.linspace(0,1,length);rad=rng.uniform(.60,1.14)*(.32+.68*ease(tt/.19))*(1-tt**2.2)*ease((y-476)/22)
            if retain_hem:
                # Feather at real skin and at the old edge, keeping the exterior
                # stragglers carried by the deep layer beneath these groups.
                rad*=.12+.88*inside(x,y)
                rad*=ease((y-481)/22)
            sp.points.foreach_set('radius',rad.astype('f'))
            sp.material_index=int(np.clip(pigment+rng.choice([-1,0,1],p=[.2,.55,.25]),0,7))
    return dict(reference_volume=True,neighbors562=True,mouth_window562=True,lower_groom562=True,fibres=len(curves.splines))
