"""A three-dimensional lip groom from short downhill hairs and a few longer, turning fibres."""
import numpy as np


def fit(bpy, root, h, host, original, generated, skin, local, geom, projection, smooth_path, guides, name):
    relief='twirlrelief' in name
    shaded='twirlfollicleshade567' in name or relief
    grain='twirlfolliclegrain567' in name or shaded
    needle='twirlfollicletip567' in name or grain
    rooted='twirlfollicleroot567' in name or needle
    if needle:
        trace=root/'results/sikh567-wrap-and-twirl/twirl-triangulated.npz'
        h.checked(trace,'6b01cd79b7f96d7e5089a3773ebca139f615c746ccf672fc6e22e3bb3535d04f')
        traced=np.load(trace,allow_pickle=False)
    field = root/'results/sikh567-wrap-and-twirl/lip-follicles.npz'
    h.checked(field, '67adcf5240b6c705ddd347f81a85c1e146aab39fd4a09aadc8bf11b8409b29df')
    art = np.load(field, allow_pickle=False)
    rng = np.random.default_rng(567282)
    groom = bpy.data.curves.new('Lip follicles, gathered into free tips', 'CURVE')
    groom.dimensions = '3D'
    groom.bevel_depth = .00265
    groom.bevel_resolution = 1
    result = bpy.data.objects.new('Moustache | fine registered downhill locks', groom)
    bpy.context.scene.collection.objects.link(result)
    result.parent = host.parent
    result.matrix_world = host.matrix_world.copy()
    for material in generated.data.materials:
        groom.materials.append(material)
    if shaded:
        for value in (.003,.0047,.0075,.010,.014,.019,.027):
            mat=generated.data.materials[0].copy()
            mat.name='Moustache | dark outer lock'
            shader=mat.node_tree.nodes['Principled BSDF']
            shader.inputs['Base Color'].default_value=(value,value*.82,value*.65,1)
            shader.inputs['Specular IOR Level'].default_value=.125
            groom.materials.append(mat)
    for ob in [*original, generated]:
        ob.hide_render = True

    if rooted:
        # A very short centre underlayer softens the follicles' junction and
        # fills the gap above the philtrum without supporting the outer turn.
        host.hide_render=False
        positions,_=geom.surface(host)
        xy=projection(positions,host)
        pigment=host.data.color_attributes['Wing pigment']
        rgba=np.empty((len(xy),4),'f');pigment.data.foreach_get('color',rgba.ravel())
        fade=np.clip((40.-abs(xy[:,0]-382.))/18.,0.,1.)
        rgba[:,3]*=fade*fade*(3.-2.*fade)
        pigment.data.foreach_set('color',rgba.ravel())
    def indices(x, y):
        return (np.clip(np.rint(y).astype(int)-401, 0, 84),
                np.clip(np.rint(x).astype(int)-276, 0, 215))

    def put(x, y, z, t, girth, tone):
        xyz = local(np.column_stack([x,y,z]),host)
        spline = groom.splines.new('POLY')
        spline.points.add(len(x)-1)
        spline.points.foreach_set('co', np.column_stack((xyz, np.ones(len(x)))).astype('f').ravel())
        spline.points.foreach_set('radius', (girth*(.47+.53*np.sin(np.pi*(.06+.85*t)))*(1-.94*t**2.4)).astype('f'))
        spline.material_index = int(np.clip(tone, 0, len(groom.materials)-1))

    # Upper and lower limits of the two rooted wings from the registered frontal study.
    knots = [0,4,10,18,30,42,53,65,75,82,88]
    upper = [421,419,416,415,418,425,431,439,447,453,455]
    lower = [441,443,447,451,456,462,467,470,468,464,460]
    for sign, side in ((-1,'left'),(1,'right')):
        if rooted:
            lower=[442,444,448,454,462,468,475,478,469,464,460]
        def bounds(d):
            return np.interp(d,knots,upper),np.interp(d,knots,lower)
        # Neighbouring follicles share direction locally, never the same endpoint.
        for j in range(4400):
            d0 = rng.uniform(-1.1 if rooted else 1.2,83.)
            top,base = bounds(d0)
            y0 = top + (base-top)*rng.beta(1.45,2.05) + rng.normal(0,1.4)
            x0 = 382 + sign*d0
            at = indices(x0,y0)
            a = art['direction'][at]
            vx,vy = abs(np.cos(a)),abs(np.sin(a))
            length = rng.uniform(9.5,26.5)*(1-.48*(d0/85)**2)
            dx = length*(.26+.50*vx)*sign
            dy = length*(.51+.48*vy)
            t = np.linspace(0,1,16)
            phase = rng.uniform(0,6.28)
            x = x0+dx*t+1.3*sign*np.sin(np.pi*t)*np.cos(phase+.8*t)
            y = y0+dy*t+.8*np.sin(np.pi*t)*np.sin(phase+4*t)
            d = abs(x-382);top,base = bounds(d)
            # The varying follicle length softens the edge, including hairs
            # that fall out of the lower moustache line into the cheek beard.
            clip = np.flatnonzero((y>base+rng.uniform(.3,3.2))|(d>87.))
            stop = max(2, int(clip[0])+1) if len(clip) else len(t)
            x,y,d,top,base = (v[:stop] for v in (x,y,d,top,base))
            t = np.linspace(0,1,len(x))
            v = np.clip((y-top)/(base-top+.1),0,1)
            dome = 5.5+11.3*np.sin(np.pi*v)**.7
            z = skin(x,y)+dome+rng.uniform(-.7,1.5)+1.35*np.sin(np.pi*t)
            tone = round((float(art['light'][at])-.048)*21+rng.normal(.5,1.1))
            if rooted:
                # Stagger and narrow the edge of neighbouring locks.
                z+=.9*np.sin(d*.31+y*.23)
                tone-=1.45
            put(x,y,z,t,rng.uniform(.68,1.08) if rooted else rng.uniform(.74,1.18),tone)
        if grain:
            # The short undercoat and long turning fibres alone look soft in
            # studio light. Keep the reference's dark clefts and lit strands
            # on the domed surface of each principal lock.
            field_light=art['light']
            for j in range(3700):
                dist=rng.uniform(.9,79.)
                top,bottom=bounds(dist)
                height=rng.beta(1.25,1.3)
                xroot=382.+sign*dist
                yroot=top+(bottom-top)*height
                iy,ix=indices(xroot,yroot)
                r=int(iy);c=int(ix)
                lum=float(field_light[r,c]);patch=field_light[max(0,r-4):r+5,max(0,c-4):c+5]
                local_value=(lum-patch.mean())/(.023+patch.std())
                tone=int(np.clip(round(2.1+local_value*2.7+(lum-.11)*18),0,6))
                direction=art['direction'][iy,ix]
                dx=(.24+.70*abs(np.cos(direction)))*sign
                dy=.44+.55*abs(np.sin(direction))
                length=rng.uniform(5.,14.5)
                t=np.linspace(0.,1.,15)
                x=xroot+dx*length*t+sign*.8*np.sin(np.pi*t)
                y=yroot+dy*length*t+.55*np.sin(5*t)*t
                d=abs(x-382);hi,lo=bounds(d)
                crossing=np.flatnonzero((y>lo+1.7)|(d>83.))
                stop=max(2,int(crossing[0])+1) if len(crossing) else len(t)
                x,y,hi,lo=x[:stop],y[:stop],hi[:stop],lo[:stop]
                t=np.linspace(0.,1.,len(x))
                v=np.clip((y-hi)/(lo-hi+.1),0,1)
                z=skin(x,y)+7.9+11.7*np.sin(np.pi*v)**.7+1.3*np.sin(np.pi*t)
                # Short hairs partially shingle over the centre and inner
                # corners rather than tracing lines along the entire wing.
                if shaded:
                    tone=7+int(np.clip(round(2.6+local_value*1.9+(lum-.12)*12),0,6))
                    z-=.65
                put(x,y,z,t,rng.uniform(.57,.90) if shaded else rng.uniform(.71,1.15),tone)
        if needle:
            # The two traced projections constrain the centre of each upturn.
            # Limit its distance from the genuine skin in profile, then converge
            # both the lateral AND depth spread to a few final hairs.
            curve=traced[side].copy()
            xx,yy,zz=curve.T
            bare=skin(xx,yy)
            curve[:,2]=np.clip(zz,bare+9.,bare+38.)
            arc,path=smooth_path(curve)
            for j in range(1170):
                start=rng.uniform(.0,.50)
                end=rng.beta(3.8,1.6)*.59+.41
                if j%29==0:end=rng.uniform(.975,1.0)
                t=np.linspace(0,1,36);u=start+t*(end-start)
                xyz=np.column_stack([np.interp(u*arc[-1],arc,path[:,k]) for k in range(3)])
                dx,dy=np.gradient(xyz[:,:2],axis=0).T
                length=np.maximum(np.hypot(dx,dy),.001)
                half=np.interp(u,[0,.26,.48,.7,.86,.96,1.0],[8.,6.6,3.8,2.,1.25,.43,.15])
                side_off=rng.uniform(-1.,1.)*half
                side_off+=half*.18*np.sin(t*8.+rng.uniform(0,6.28))
                xyz[:,0]-=sign*dy/length*side_off;xyz[:,1]+=sign*dx/length*side_off
                xyz[:,2]+=rng.uniform(-1.,1.)*np.interp(u,[0,.42,.70,.93,1.],[6.8,5.2,2.3,.65,.12])
                tone=int(rng.choice(7,p=[.12,.23,.22,.19,.14,.08,.02]))
                put(*xyz.T,t,rng.uniform(.5,.9),tone)
            continue
        # Long hairs follow the returning curve. Far fewer survive to the tip.
        ctrl=guides[side].copy()
        ctrl[4:,0] -= sign*np.array([0.,1.,1.4,1.5,1.8,1.8])
        if rooted:
            ctrl[4:,0]-=sign*np.array([.4,1.5,3.,5.,6.,6.])
            ctrl[4:,1]-=np.array([.2,.8,2.,3.,4.5,4.9])
        arc,path=smooth_path(ctrl)
        for j in range(920 if rooted else 795):
            start=rng.uniform(.38,.78)
            end=float(rng.choice([rng.uniform(.77,.94),rng.uniform(.94,1.005)],p=[.70,.30]))
            if end<start+.075:end=start+.075
            t=np.linspace(0,1,30);u=start+(end-start)*t
            x=np.interp(u*arc[-1],arc,path[:,0]);y=np.interp(u*arc[-1],arc,path[:,1])
            dx=np.gradient(x);dy=np.gradient(y);den=np.maximum(np.hypot(dx,dy),.001)
            off=rng.uniform(-1.,1.)*np.interp(u,[.35,.61,.76,.9,.98,1.02],[8.,7.6,4.1,2.1,.78,.32])
            off+=rng.uniform(-1.6,1.6)*np.sin(np.pi*t)+.55*np.sin(t*7+rng.uniform(0,6.28))
            x-=sign*dy/den*off
            y+=sign*dx/den*off
            roll=np.clip((u-.55)/.43,0,1);roll=roll**2*(3-2*roll)
            lift=np.interp(u,[.35,.61,.8,1.02],[13.3,14.7,9.,4.8])
            z=skin(x,y)+lift+(rng.uniform(14.,25.) if end>.94 else rng.uniform(3.,15.))*roll
            z+=rng.uniform(-1,2.8)*np.sin(np.pi*t)
            if rooted:
                # Wisp-sized differences at the turn dissolve parallel bands.
                y+=rng.uniform(-3.2,3.2)*np.sin(np.pi*t*.85)
                x+=sign*rng.uniform(-2.5,2.5)*t**1.4
                z+=(6.0 if end>.92 else 0.)*roll
            put(x,y,z,t,rng.uniform(.48,.85),rng.choice(7,p=[.12,.22,.24,.17,.13,.09,.03]))
    # Keep the chin long, with a narrow centre of gravity and irregular ends.
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('MESH','CURVE'):
            continue
        pts,counts=geom.surface(ob)
        q=projection(pts,ob)
        d=q[:,0]-383.;w=np.clip((q[:,1]-540.)/132.,0,1);w*=w*(3-2*w)
        q[:,1]+=w*(12.5+5.*np.cos(d/17.)-5.2*np.minimum(abs(d)/78.,1.))
        if needle:
            # At rows 685-705 in the registered frontal study the chin still
            # has two substantial lobes. C283 narrowed to a few central fibres.
            q[:,0]+=.105*d*w-3.8*w
            q[:,1]+=w*(9.0+.22*np.minimum(abs(d),67.))
        pts[:,:3]=local(q,ob)
        geom.assign(ob,pts,counts)
    if relief:
        from importlib.util import spec_from_file_location, module_from_spec
        from pathlib import Path
        spec=spec_from_file_location('liprelief',Path(__file__).with_name('sikh_rider_liprelief567.py'))
        module=module_from_spec(spec);spec.loader.exec_module(module)
        return module.fit(bpy,root,h,host,skin,local,geom,projection,smooth_path,result,art,traced,name)
    return len(groom.splines)
