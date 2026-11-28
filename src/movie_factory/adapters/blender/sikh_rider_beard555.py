"""Rebuild the beard's profile envelope from the jaw out, preserving the fitted skin."""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def smooth(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)

def surface(obj):
    if obj.type=='MESH':
        pts=np.empty(len(obj.data.vertices)*3,'f');obj.data.vertices.foreach_get('co',pts)
        return pts.reshape(-1,3),None
    counts=np.array([len(s.points) for s in obj.data.splines])
    pts=np.empty((counts.sum(),4),'f');off=0
    for sp,n in zip(obj.data.splines,counts):
        sp.points.foreach_get('co',pts[off:off+n].ravel());off+=n
    return pts,counts

def assign(obj,pts,counts):
    if counts is None:
        obj.data.vertices.foreach_set('co',np.ascontiguousarray(pts[:,:3]).ravel());obj.data.update()
    else:
        off=0
        for sp,n in zip(obj.data.splines,counts):
            sp.points.foreach_set('co',pts[off:off+n].ravel());off+=n

def transform(bpy,head,variant):
    obs=[o for o in bpy.context.scene.objects if o.name.startswith('Beard |') and not o.hide_render and o.type in ('CURVE','MESH')]
    if not obs:raise ValueError('BEARD_OBJECTS_MISSING')
    objects=[(o,*surface(o)) for o in obs]
    combined=np.concatenate([v[:,:3] for _,v,_ in objects])
    zs=np.linspace(-2.23,-.35,96)
    front=[];width=[];near=[]
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    for z in zs:
        slab=combined[np.abs(combined[:,2]-z)<.034];front.append(float(np.quantile(slab[:,1],.003)) if len(slab)>20 else np.nan)
        width.append(float(np.quantile(abs(slab[:,0]),.997)) if len(slab)>20 else np.nan)
        v=skin.ray_cast(Vector((0,-3,z)),Vector((0,1,0)),4.)[0]
        near.append(v.y if v is not None else .2)
    def fill(xs):
        xs=np.array(xs);ok=np.isfinite(xs);return np.interp(zs,zs[ok],xs[ok])
    front=fill(front);width=fill(width)
    # In profile this is the outside of freely hanging hair. Start under the
    # low lip, follow the chin, then carry the centre of gravity back toward
    # the throat. Do not advance the hair in front of the nasal silhouette.
    guide=np.interp(zs,[-2.23,-1.88,-1.65,-1.40,-1.15,-.96,-.78,-.60,-.35],[-.92,-.99,-1.045,-1.09,-1.13,-1.15,-1.17,-1.20,-1.25])
    guide=np.minimum(guide,np.array(near)-.043)
    move=np.maximum(0,guide-front)
    for o,pts,counts in objects:
        v=pts[:,:3];x,y,z=v.copy().T
        neck=smooth((-.48-z)/.38)
        shift=np.interp(z,zs,move)
        # Preserve cross-sectional curvature. The front of the beard moves
        # back more than the rear attachment at the angle of the jaw.
        front_weight=.38+.62*smooth((.37-y)/1.20)
        v[:,1]=y+shift*neck*front_weight
        xweight=smooth((-.58-z)/.71)
        v[:,0]=x*(1-.15*xweight-.085*xweight*smooth((-.96-z)/.67))
        if o.name=='Beard | continuous cheek to tip waves':
            # The existing large swoops were driving the profile sideways.
            # Follow gravity below the jaw; keep the small irregularities in each lock.
            groups=v.reshape(len(counts),-1,3);t=np.linspace(0,1,groups.shape[1])[None,:,None]
            anchor=groups[:,:1,:2];tip=groups[:,-1:,:2];trend=(1-t)*anchor+t*tip
            groups[:,:,:2]=trend+.52*(groups[:,:,:2]-trend)
            for m in o.data.materials:
                sh=m.node_tree.nodes.get('Principled BSDF')
                if sh:sh.inputs['Roughness'].default_value=.74;sh.inputs['Sheen Weight'].default_value=.009
        assign(o,pts,counts)
    allp=np.concatenate([v[:,:3] for _,v,_ in objects]);bands=[]
    for z in (-.70,-.95,-1.2,-1.5,-1.7):
        a=combined[abs(combined[:,2]-z)<.036];b=allp[abs(allp[:,2]-z)<.036]
        bands.append(dict(z=z,before_y=float(np.quantile(a[:,1],.003)),after_y=float(np.quantile(b[:,1],.003)),before_half_width=float(np.quantile(abs(a[:,0]),.997)),after_half_width=float(np.quantile(abs(b[:,0]),.997))))
    return dict(beard_profiles=bands,actual_beard_objects=[o.name for o,_,_ in objects],protected_skin=True)


def registered(bpy,head,root,h):
    """One reference-registered beard surface, continued by actual fine tip hairs."""
    import math
    data=root/'results/sikh555-rider'
    geom=data/'registered-growth.npy';albedo=data/'lip-and-cheek-growth.png'
    h.checked(geom,'e8bb0f2166fe2924ac1b272a1e1367b5c58162c495b7d5dc8833d1cb89a1f9d0')
    h.checked(albedo,'d11e8fe9dff801d9c3a4907e44a72dc8dfdee6be32c684f73e666ca4cfe92325')
    grid=np.load(geom,allow_pickle=False)
    if grid.shape!=(189,321,3) or not np.isfinite(grid).all() or abs(grid).max()>2.35:raise ValueError('BEARD_REGISTERED_BOUNDS')
    for ob in bpy.context.scene.objects:
        if not ob.name.startswith('Beard |'):continue
        if ob.name=='Beard | follicle-rooted cheek growth':
            ob.data.bevel_depth*=.68
            for sp in ob.data.splines:
                for k,p in enumerate(sp.points):p.radius*=max(.005,1-(k/(len(sp.points)-1))**1.5)
        else:ob.hide_render=True;ob.hide_viewport=True
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    m,n=grid.shape[:2];a=np.linspace(-math.pi,math.pi,n)
    crown=next(o for o in bpy.context.scene.objects if o.type=='MESH' and o.data.shape_keys and o.data.shape_keys.key_blocks.get('Cover tucked above left ear'))
    cover=crown.data.shape_keys.key_blocks['Cover tucked above left ear']
    points=[p.co.copy() for p in list(cover.data)[56175:]]
    quads=[(row*11+i,row*11+i+1,row*11+i+12,row*11+i+11) for row in range(76) for i in range(10)]
    boundary=BVHTree.FromPolygons(points,quads)
    # At an edge of the old mask two angularly adjacent rays can hit different folds.
    # Use its inner surface, including the adjacent cell, for the hair envelope.
    envelope=np.full((180,360),np.inf)
    strip=np.array([tuple(p) for p in points]).reshape(77,11,3)
    for t in np.linspace(0,1,9):
        for u in np.linspace(0,1,7):
            xyz=(1-t)*((1-u)*strip[:-1,:-1]+u*strip[:-1,1:])+t*((1-u)*strip[1:,:-1]+u*strip[1:,1:])
            x,y,z=xyz.reshape(-1,3).T
            rows=np.clip(np.floor((z+2.5)/.02).astype(int),0,179)
            cols=np.degrees(np.arctan2(x,-y)).astype(int)%360
            np.minimum.at(envelope,(rows,cols),np.hypot(x,y))
    aperture=np.pad(envelope,((3,3),(0,0)),constant_values=np.inf)
    envelope=np.minimum.reduce([np.roll(aperture[i:i+180],d,axis=1) for i in range(7) for d in range(-3,4)])
    # Build the hanging part from its outside profile. A radial ray through
    # the back of the neck can hit the nape even when the beard ends in front
    # of it. Extending to that hit created a right angle under the ear.
    raw=grid.copy()
    tcoord=np.linspace(0,1,m)[:,None]
    theta=np.linspace(-math.pi,math.pi,n)[None,:]
    lateral=smooth((np.abs(theta)-1.24)/1.38)
    # In the true side view the chin has a pad of hair in depth. The loose
    # bottom sweeps under it across an arc, rather than meeting at one spike.
    hem=-1.68+.029*(1-np.cos(theta))+.085*np.sin(theta)**2+.70*smooth((np.abs(theta)-1.48)/1.27)
    hem+=.021*np.sin(13*theta+.4)+.011*np.sin(31*theta)+.008*np.cos(47*theta)
    grid[:,:,2]+=(hem-raw[-1:,:,2])*tcoord**1.45
    z=grid[:,:,2]
    back=np.interp(z,[-2,-1.82,-1.60,-1.40,-1.17,-.93,-.71,-.47,-.18,.18],
                    [-.67,-.54,-.38,-.35,-.26,-.14,-.03,.085,.12,.14])
    front=np.interp(z,[-2,-1.78,-1.52,-1.29,-1.04,-.82,-.57,-.25,.18],
                     [-.98,-1.04,-1.105,-1.15,-1.17,-1.185,-1.19,-1.19,-1.08])
    profile=.5*(front+back)+.5*(front-back)*np.cos(theta)
    undulation=.013*np.sin(12*theta+2.5*tcoord)+.009*np.sin(24*theta-tcoord*4.5)
    profile-=undulation*np.cos(theta)
    profile+=.12*smooth((tcoord-.82)/.18)*np.maximum(0,np.cos(theta))
    shape_weight=smooth((.06-z)/.68)
    grid[:,:,1]=(1-shape_weight)*raw[:,:,1]+shape_weight*profile
    for j,line in enumerate(grid):
        t=j/(m-1)
        for k,v in enumerate(line):
            x,y,z=v
            radial=math.hypot(x,y)
            if radial<.005:continue
            d=Vector((x/radial,y/radial,0.))
            p=skin.ray_cast(Vector((0,0,float(z)))+d*3,-d,5)[0]
            radius=radial
            if p is not None:
                skin_out=p.dot(d)+.006+.039*min(1,t*5)
                w=1-smooth(t/.33)
                # Join actual cheek and lip roots. Lower hair may disappear
                # naturally behind the skin instead of adopting the neck contour.
                adhesion=float(smooth((.32-t)/.21))
                skin_driven=max(skin_out,radial*(1-w)+skin_out*w)
                radius=radial*(1-adhesion)+skin_driven*adhesion
            limit=boundary.ray_cast(Vector((0,0,float(z)))+d*3,-d,5)[0]
            if limit is not None and limit.dot(d)>0:radius=min(radius,limit.dot(d)-.056)
            limit=envelope[int(np.clip((z+2.5)/.02,0,179)),int(math.degrees(math.atan2(x,-y)))%360]
            radius=min(radius,limit-.060)
            grid[j,k,:2]=(d.x*radius,d.y*radius)
    # Skin ends abruptly behind the chin. Hair crosses that boundary smoothly.
    # Fair the radius in material coordinates, keeping root position and hem height.
    radius=np.linalg.norm(grid[:,:,:2],axis=2);directions=grid[:,:,:2]/np.maximum(.0001,radius[:,:,None])
    for _ in range(5):
        along=np.pad(radius,((5,5),(0,0)),mode='edge')
        radius=sum(along[i:i+m] for i in range(11))/11.
        radius=sum(np.roll(radius,i,axis=1) for i in range(-3,4))/7.
    grid[:,:,:2]=directions*radius[:,:,None]
    # Recover the actual lower-face planes lost inside the photographic envelope.
    # The hair hugs the hollow below the lip, turns over the bony chin and falls
    # from under it. Let the cheeks retain their own deeper hair colour and width.
    z=grid[:,:,2].astype(float)
    front_plane=np.interp(z,[-2.,-1.72,-1.53,-1.32,-1.12,-1.00,-.92,-.85,-.79,-.73,-.67,-.60,-.52,-.45,-.38],
                          [-.90,-.955,-1.012,-1.034,-1.024,-1.015,-1.040,-1.087,-1.145,-1.173,-1.175,-1.145,-1.108,-1.118,-1.154])
    original_y=grid[:,:,1].copy()
    y=grid[:,:,1];crest=np.maximum(0,np.cos(theta))**2.8
    central_y=np.interp(z,[-2.,-1.72,-1.52,-1.29,-1.04,-.82,-.57,-.25,.18],
                         [-.98,-1.05,-1.105,-1.15,-1.17,-1.185,-1.19,-1.19,-1.08])
    y+=(front_plane-central_y)*crest*smooth((.02-z)/.36)
    # A light, tightly rooted coat over the frontal chin establishes its plane
    # even under the warm scene light. It grows into the longer jaw locks.
    chin_weight=crest*smooth((-.375-z)/.15)*smooth((z+.90)/.14)
    for row,col in zip(*np.nonzero(chin_weight>.01)):
        x,y0,zz=grid[row,col]
        loc=skin.ray_cast(Vector((x,-3,zz)),Vector((0,1,0)),5)[0]
        if loc is not None:
            w=.83*chin_weight[row,col]
            grid[row,col,1]=y0+w*np.clip(loc.y-.023-.012*math.cos(theta[0,col]*6)-y0,-.028,.030)
    # The anatomy is a change in curvature, without a groove across the hair.
    flex=grid[:,:,1]-original_y
    for _ in range(3):
        padded=np.pad(flex,((7,7),(0,0)),mode='edge')
        flex=sum(padded[i:i+m] for i in range(15))/15.
    grid[:,:,1]=original_y+flex
    for row,col in zip(*np.nonzero((z>-.89)&(z<-.38)&(crest>.07))):
        x,y0,zz=grid[row,col]
        loc=skin.ray_cast(Vector((x,-3,zz)),Vector((0,1,0)),5)[0]
        if loc is not None and loc.y<-.65:
            limit=loc.y-.032
            # A smooth minimum prevents the bony chin from cutting the beard
            # off in a straight line visible beside the small lower-lip tuft.
            grid[row,col,1]=.5*(y0+limit-math.sqrt((y0-limit)**2+.024**2))
    mesh=bpy.data.meshes.new('Registered continuous jaw growth')
    faces=[(j*n+k,(j+1)*n+k,(j+1)*n+k+1,j*n+k+1) for j in range(m-1) for k in range(n-1)]
    mesh.from_pydata(grid.reshape(-1,3).tolist(),[],faces);mesh.update()
    ob=bpy.data.objects.new('Beard | registered rooted waves',mesh);bpy.context.scene.collection.objects.link(ob);ob.parent=head
    mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),bool))
    uv=mesh.uv_layers.new(name='Registered guide');ids=np.array([v.vertex_index for v in mesh.loops])
    uv.data.foreach_set('uv',np.column_stack(((ids%n)/(n-1),1-(ids//n)/(m-1))).astype('f').ravel())
    mat=bpy.data.materials.new('Brunette facial hair | registered curls');mat.use_nodes=True
    tree=mat.node_tree;sh=tree.nodes['Principled BSDF'];sh.inputs['Roughness'].default_value=.85;sh.inputs['Specular IOR Level'].default_value=.06
    tx=tree.nodes.new('ShaderNodeTexImage');tx.image=bpy.data.images.load(str(albedo));tx.image.pack()
    pigment=tree.nodes.new('ShaderNodeMixRGB');pigment.blend_type='MULTIPLY';pigment.inputs[0].default_value=1
    pigment.inputs[2].default_value=(.61,.59,.56,1)
    tree.links.new(tx.outputs['Color'],pigment.inputs[1]);tree.links.new(pigment.outputs[0],sh.inputs['Base Color'])
    tree.links.new(pigment.outputs[0],sh.inputs['Emission Color']);sh.inputs['Emission Strength'].default_value=.22
    tree.links.new(tx.outputs['Alpha'],sh.inputs['Alpha'])
    bump=tree.nodes.new('ShaderNodeBump');bump.inputs['Distance'].default_value=.010;bump.inputs['Strength'].default_value=.10
    tree.links.new(tx.outputs['Color'],bump.inputs['Height']);tree.links.new(bump.outputs[0],sh.inputs['Normal']);mesh.materials.append(mat)
    rng=np.random.default_rng(555)
    hairs=bpy.data.curves.new('Loose ends of registered growth','CURVE');hairs.dimensions='3D';hairs.bevel_depth=.0017;hairs.bevel_resolution=0
    tips=bpy.data.objects.new('Beard | independent tapered ends',hairs);bpy.context.scene.collection.objects.link(tips);tips.parent=head
    for rgb in ((.010,.007,.005),(.019,.013,.009),(.030,.021,.014),(.049,.036,.025)):
        mat=bpy.data.materials.new('Beard fibre pigment');mat.use_nodes=True;sh=mat.node_tree.nodes['Principled BSDF']
        sh.inputs['Base Color'].default_value=(*rgb,1);sh.inputs['Roughness'].default_value=.80;sh.inputs['Specular IOR Level'].default_value=.09;hairs.materials.append(mat)
    t=np.linspace(0.,1.,21);angular=np.linspace(-2.34,2.34,355)
    for group,az in enumerate(angular):
        az+=rng.normal(0,.014);j0=rng.uniform(.29,.84)
        reach=rng.uniform(.12,.33) if group%3 else rng.uniform(.88,.995)-j0
        if group%3==0:j0=rng.uniform(.63,.79);reach=rng.uniform(.97,1.07)-j0
        ph=rng.uniform(-math.pi,math.pi);wav=rng.uniform(.016,.063)
        for _ in range(8):
            ang=az+(.47*np.sin(ph+t*6)+.36*np.sin(t*9+ph))*wav*t+rng.normal(0,.012)
            frac=j0+rng.normal(0,.026)+t*reach*rng.uniform(.89,1.13)
            rr=np.clip(frac*(m-1),0,m-1.00001);jj=rr.astype(int);v=rr-jj
            cc=(ang+math.pi)*(n-1)/(2*math.pi);kk=cc.astype(int);u=cc-kk
            P=((1-v[:,None])*((1-u[:,None])*grid[jj,kk]+u[:,None]*grid[jj,kk+1])+v[:,None]*((1-u[:,None])*grid[jj+1,kk]+u[:,None]*grid[jj+1,kk+1]))
            outward=.003+.014*np.sin(t*math.pi)+.009*np.sin(t*9+ph)*t**2
            P[:,0]+=outward*np.sin(ang);P[:,1]-=outward*np.cos(ang);P[:,2]-=np.maximum(frac-1,0)*.53
            free=np.clip((frac-.94)/.12,0,1)
            curl=free*(.022*np.sin(t*18+ph)+.009*np.cos(t*26+ph))
            P[:,0]+=np.cos(ang)*curl;P[:,1]+=np.sin(ang)*curl
            sp=hairs.splines.new('POLY');sp.points.add(len(t)-1);sp.material_index=int(rng.choice(4,p=[.38,.42,.17,.03]))
            sp.points.foreach_set('co',np.column_stack((P,np.ones(len(t)))).astype('f').ravel());sp.points.foreach_set('radius',(.75*np.sin(.83*math.pi*(.10+.90*t))*(1-t**3)).astype('f'))
    coat=BVHTree.FromPolygons(grid.reshape(-1,3).tolist(),faces)
    for i in range(1310):
        central=i<490
        if central:
            x=rng.normal(0,.086)
            if abs(x)>.215:continue
            z0=-.473-.13*abs(x/.23)**1.55+rng.normal(0,.032)
            shift=.062*x/.23+rng.normal(0,.026)
        else:
            sign=rng.choice((-1,1));x=sign*rng.uniform(.31,.54)
            z0=-.27-.40*(abs(x)-.31)+rng.normal(0,.037);shift=sign*rng.uniform(.01,.06)
        reach=rng.uniform(.125,.255);phase=rng.uniform(0,6.28)
        marks=[];tt=np.linspace(0,1,12)
        for t0 in tt:
            xx=x+shift*t0+.009*math.sin(phase+t0*5)*t0;zz=z0-reach*t0
            origin=Vector((xx,-3,zz));d=Vector((0,1,0));p=skin.ray_cast(origin,d,5)[0]
            if p is None:break
            g=coat.ray_cast(origin,d,5)[0]
            reach_y=min(p.y,g.y) if g is not None else p.y
            yy=p.y+(reach_y-p.y)*smooth(t0/.9)-.0025-.004*math.sin(math.pi*t0)
            marks.append((xx,yy,zz))
        if len(marks)==len(tt):
            sp=hairs.splines.new('POLY');sp.points.add(len(tt)-1);sp.material_index=int(rng.choice(4,p=[.32,.49,.17,.02]))
            sp.points.foreach_set('co',np.column_stack((marks,np.ones(len(tt)))).astype('f').ravel())
            sp.points.foreach_set('radius',((.28+.55*np.sin(math.pi*tt))*(1-tt**2)).astype('f'))
    for side in (-1,1):
        for _ in range(2400):
            az=rng.uniform(.33,1.79)
            j=int((side*az+math.pi)*(n-1)/(2*math.pi))
            top=float(grid[0,j,2])+rng.normal(-.018,.056)
            length=rng.uniform(.10,.30);sweep=rng.uniform(.036,.13)
            marks=[]
            for u in np.linspace(0,1,10):
                angle=side*(az-sweep*u);z=top-length*u
                d=Vector((math.sin(angle),-math.cos(angle),0.));origin=Vector((0,0,z))+d*3
                base=skin.ray_cast(origin,-d,5)[0]
                if base is None:break
                outer=coat.ray_cast(origin,-d,5)[0]
                gain=max(0,outer.dot(d)-base.dot(d)) if outer is not None else 0.
                loc=base+d*(.0018+.0035*math.sin(math.pi*u)+gain*smooth(u/.80))
                marks.append(tuple(loc))
            if len(marks)!=10:continue
            v=np.linspace(0,1,10);sp=hairs.splines.new('POLY');sp.points.add(9);sp.material_index=int(rng.choice(4,p=[.25,.42,.29,.04]))
            sp.points.foreach_set('co',np.column_stack((marks,np.ones(10))).astype('f').ravel())
            sp.points.foreach_set('radius',(.36+.45*np.sin(math.pi*v))*(1-v**2))
    bands=[]
    source=bpy.data.objects['Beard | continuous cheek to tip waves'];old=surface(source)[0]
    new=np.concatenate((grid.reshape(-1,3),surface(tips)[0][:,:3]))
    for z in (-.7,-.95,-1.2,-1.5,-1.7):
        x=old[np.abs(old[:,2]-z)<.035];y=new[np.abs(new[:,2]-z)<.035]
        bands.append(dict(z=z,before_y=float(np.quantile(x[:,1],.002)),after_y=float(np.quantile(y[:,1],.002)),after_half_width=float(np.quantile(abs(y[:,0]),.998))))
    return dict(beard_profiles=bands,continuous_growth_reference='Original turnaround, registered in three directions',separate_tip_hairs=len(hairs.splines),protected_skin=True)
