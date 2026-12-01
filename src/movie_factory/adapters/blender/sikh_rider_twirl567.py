"""Comb the existing rider's outer lip hairs through a registered, three-dimensional turn."""
import json
import numpy as np


def ease(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)


def smooth_path(controls):
    """Sample a nonuniform Catmull-Rom centreline and store its actual arc length."""
    padded=np.vstack([2*controls[0]-controls[1],controls,2*controls[-1]-controls[-2]])
    curves=[]
    for i in range(len(controls)-1):
        a,b,c,d=padded[i:i+4]
        t=np.linspace(0,1,24,endpoint=False)[:,None]
        curves.append(b+.5*t*(c-a+t*(2*a-5*b+4*c-d+t*(3*b-a-3*c+d))))
    p=np.vstack([*curves,controls[-1:]])
    arc=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
    return arc,p


def build(out,root,parent,control,h,geom):
    import bpy
    h.checked(parent,'d150e5014ab8ce96a8ae0d302e1fd6a04f6f0df8a15e6601d6c3efbde10f026a')
    guide=root/'results/sikh567-wrap-and-twirl/reference-curls.npz'
    h.checked(guide,'ad03b8fdebcce3116118a5f0ae34ac24bbbf890276615079cb48ee28998b71ac')
    guides=np.load(guide,allow_pickle=False)
    follicle='twirlfollicle' in out.name or 'twirlrelief' in out.name
    base_contour='twirlreliefbase' in out.name
    gathered='twirlreliefbasegather' in out.name
    # Save the original comb. Fit one smooth envelope from that source rather
    # than warping the same free ends through successive contour maps.
    original_beard=[]
    if base_contour:
        for ob in bpy.context.scene.objects:
            if ob.type in ('MESH','CURVE') and ob.name.startswith('Beard |') and not ob.hide_render:
                p,counts=geom.surface(ob);original_beard.append((ob,p,counts))
    valley='twirlvalley567' in out.name or follicle
    curtains='twirlcurtain567' in out.name or valley
    free='twirlfree567' in out.name or curtains
    locks='twirlstroke567' in out.name or free
    natural='twirlgrain567' in out.name or locks
    swept='twirlsweep567' in out.name or natural
    camera=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-front/frames.json'
    h.checked(camera,'f0d176f1a8c3409e3deedbe7960d74160ff860ff711fbdf5a02538ce7f280ec5')
    cam=np.array(json.loads(camera.read_text())['frames'][0]['camera_matrix'])
    basis,eye=cam[:3,:3],cam[:3,3];scale=768/(3.82*1.15)
    bed=bpy.data.objects['Moustache | traced wings on fitted lip']
    old=[o for o in bpy.context.scene.objects if o.name.startswith('Moustache |') and not o.hide_render and o.type in ('CURVE','MESH')]
    assert bed in old and len(old)>=3
    def projection(p,obj):
        m=np.array(obj.matrix_world)
        q=(p[:,:3]@m[:3,:3].T+m[:3,3]-eye)@basis*scale
        return np.column_stack((384+q[:,0],384-q[:,1],q[:,2]))
    def local(q,obj):
        m=np.linalg.inv(np.array(obj.matrix_world))
        w=eye+np.column_stack([q[:,0]-384,384-q[:,1],q[:,2]])@basis.T/scale
        return w@m[:3,:3].T+m[:3,3]
    x0,y0=258,385
    scene_depth=np.full((122,254),-np.inf);lip_depth=scene_depth.copy()
    for obj in bpy.context.scene.objects:
        if obj.hide_render or obj.type not in ('MESH','CURVE') or not (obj in old or obj.name.startswith('Beard |')):continue
        coords,_=geom.surface(obj);p=projection(coords[::2],obj)
        x=np.rint(p[:,0]-x0).astype(int);y=np.rint(p[:,1]-y0).astype(int)
        ok=(x>=0)&(x<scene_depth.shape[1])&(y>=0)&(y<scene_depth.shape[0])
        np.maximum.at(scene_depth,(y[ok],x[ok]),p[ok,2])
        if obj==bed:np.maximum.at(lip_depth,(y[ok],x[ok]),p[ok,2])
    # Fill sparse pixels with adjacent native depths; far outside the lip is
    # never queried. A smooth depth surface carries individual strands across
    # the cheek without isolating the tip from its root in reverse views.
    for _ in range(8):
        p=np.pad(scene_depth,1,mode='edge')
        scene_depth=np.where(np.isfinite(scene_depth),scene_depth,np.maximum.reduce([p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]]))
    scene_depth=np.where(np.isfinite(scene_depth),scene_depth,np.nanmedian(scene_depth[np.isfinite(scene_depth)]))
    for _ in range(5):
        p=np.pad(scene_depth,1,mode='edge')
        scene_depth=(4*scene_depth+p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/8
    def depth(x,y):
        u=np.clip(x-x0,0,scene_depth.shape[1]-1.01);v=np.clip(y-y0,0,scene_depth.shape[0]-1.01)
        i=u.astype(int);j=v.astype(int);fu=u-i;fv=v-j
        return (1-fv)*((1-fu)*scene_depth[j,i]+fu*scene_depth[j,i+1])+fv*((1-fu)*scene_depth[j+1,i]+fu*scene_depth[j+1,i+1])
    native=projection(geom.surface(bed)[0],bed)
    color=bed.data.color_attributes['Wing pigment'];rgba=np.empty((len(native),4),'f');color.data.foreach_get('color',rgba.ravel())
    data=bpy.data.curves.new('Registered growing lip hair through curl','CURVE')
    data.dimensions='3D';data.bevel_depth=.00245;data.bevel_resolution=1
    curl=bpy.data.objects.new('Moustache | outer natural twirl',data);bpy.context.scene.collection.objects.link(curl)
    curl.parent=bed.parent;curl.matrix_world=bed.matrix_world.copy()
    if locks:
        metrology=root/'results/sikh567-wrap-and-twirl/profile-curl-surface.npz'
        h.checked(metrology,'f83b39cec88f4c7ca735cfdc61682f16fb9acccb5a183fd9143cb7b55587d92a')
        skin=np.load(metrology,allow_pickle=False)['depth']
        def skin_at(x,y):
            u=np.clip(x-266,0,skin.shape[1]-1.01);v=np.clip(y-396,0,skin.shape[0]-1.01)
            a=u.astype(int);b=v.astype(int);fu=u-a;fv=v-b
            return (1-fv)*((1-fu)*skin[b,a]+fu*skin[b,a+1])+fv*((1-fu)*skin[b+1,a]+fu*skin[b+1,a+1])
    for val in ([.004,.009,.017,.032,.055,.089,.139] if swept else [.009,.015,.023,.034,.046,.064,.092]):
        mat=bpy.data.materials.new('Moustache | dark turned strand');mat.use_nodes=True
        bs=mat.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(val,val*.75,val*.54,1)
        bs.inputs['Roughness'].default_value=.74;bs.inputs['Specular IOR Level'].default_value=.15
        data.materials.append(mat)
    def frame_at(s,arc,path):
        p=np.column_stack([np.interp(s,arc,path[:,k]) for k in range(2)])
        dx=np.interp(s,arc,np.gradient(path[:,0],arc));dy=np.interp(s,arc,np.gradient(path[:,1],arc))
        sign=np.sign(path[0,0]-382)
        return p,np.column_stack([-sign*dy,sign*dx])
    paths={};rng=np.random.default_rng(567)
    for sign,side in [(-1,'left'),(1,'right')]:
        controls=guides[side].copy()
        if swept:
            # The fitted face has cheek hair closer to the mouth than the art.
            # Keep the returned tip over the little area of skin beside it.
            controls[4:,0]-=sign*np.array([1,3,4,6,8,10])
            controls[4:,1]-=np.array([1,2,3,4,6,7])
            if natural:controls[-3:,1]+=np.array([.6,1.9,2.5])
            if locks:
                # Preserve the free return on both sightlines. Give one wing
                # an extra hair's breadth of lift and the other a longer turn.
                controls[4:,0]+=sign*np.array([0.,1.,2.,3.5,4.5,6.0])
                controls[-3:,1]-=np.array([.4,1.4,2.1])*(1.25 if sign<0 else .80)
        arc,path=smooth_path(controls);paths[sign]=(arc,path)
        # Continuous strands overlap through the low point. Only the longest
        # hairs turn the full corner; the terminal profile thins progressively.
        if locks:
            clumps=rng.uniform(-1,1,43)
            kink=rng.normal(0,1.3,len(clumps))
            tones=rng.choice(7,len(clumps),p=[.17,.22,.23,.15,.13,.07,.03])
        for j in range(720 if locks else 680 if swept else 440):
            start=rng.uniform(27 if natural else 19,66);end=min(arc[-1]+.4,start+rng.uniform(34,89))
            if swept and j%3==0:
                end=rng.uniform(.94,1.02)*arc[-1]
            if natural:
                # Different lengths along the turn keep the very end fine.
                end=min(end,arc[-1]*rng.uniform(.82,1.005))
                if free:
                    # The body of the wing stays on the cheek. The longest
                    # fibres clear it in a forward roll visible on either orbit.
                    if j%10<5:end=rng.uniform(.91,1.002)*arc[-1]
                    else:end=min(end,rng.uniform(.76,.94)*arc[-1])
            s=np.linspace(start,end,41);progress=s/arc[-1];t=(s-start)/(end-start)
            pts,norm=frame_at(s,arc,path)
            half=np.interp(progress,[.0,.35,.56,.72,.85,1],[3.2,7.7,7.3,5.1,2.7,.65])
            if swept:half=np.interp(progress,[0,.35,.56,.72,.85,.95,1.02],[3.2,8.5,9.5,7.4,4.1,2.4,.40])
            offset=rng.uniform(-1,1);phase=rng.uniform(0,6.28)
            if locks:
                group=j%len(clumps)
                offset=np.clip(clumps[group]+rng.normal(0,.038),-1.15,1.15)
                phase=group*.84+rng.normal(0,.10)
                half*=1+.07*np.sin(6*progress+phase)
            pts+=norm*(half*offset+.60*np.sin(phase+7*t)*np.sin(np.pi*t))[:,None]
            if natural:
                # Individual follicles overlap across the wing. The first few
                # millimetres grow obliquely down; fibres gather as they curl.
                pts[:,0]+=sign*.9*np.sin(phase+8*t)*np.sin(np.pi*t)
                pts[:,1]-=(3.7+2.2*offset)*(1-ease(t/.48))*(1-ease((progress-.4)/.32))
                pts+=norm*(.55*np.sin(phase+t*13)*np.sin(np.pi*t))[:,None]
            if locks:
                pts[:,1]-=np.maximum(0,4.+kink[group])*np.exp(-((t-.12)/.27)**2)*(1-ease((progress-.5)/.33))
                pts+=norm*(kink[group]*np.sin(1.3*np.pi*t)*(.55+.45*np.sin(5*t+phase)))[:,None]
            x,y=pts.T
            z=depth(x,y)+.45+1.9*(1-offset**2)*np.sin(np.pi*t)+5.7*ease((progress-.56)/.44)
            if swept:
                # Roll the far end towards the viewer. Growing each fibre along
                # the cheek plane flattened the near hook in the portrait.
                corner=8+10*(1-offset**2)
                z+=corner*ease((progress-.50)/.39)
                z+=1.4*offset*np.sin(2*np.pi*progress)
                if natural:
                    # A fat cross-section in depth reads as a sawn-off end
                    # at three quarters even if it looks tapered from front.
                    turn=ease((progress-.7)/.29)
                    z-=((5.8+8.0*(1-offset**2))*turn)
                    z+=.82*np.sin(phase+5*t)*np.sin(np.pi*t)
                    if locks:z+=(10.8+.45*kink[group])*turn
            if locks:
                # Fit in the true side camera as well as in front: the outer
                # side-study traces lie 5-14 screen pixels outside bare skin.
                lift=np.interp(progress,[.0,.28,.50,.72,.87,1.02],[8.,10.,12.,12.,8.,5.])
                tgt=skin_at(x,y)+lift+(1-offset**2)*(2.3-1.7*ease((progress-.65)/.35))
                z=z+(tgt-z)*ease((progress-.21)/.31)
                if free:
                    roll=ease((progress-.51)/.43)
                    w=(.84+.16*np.sin(group)) if j%10<5 else .17+.26*(np.cos(group)**2)
                    z+=roll*(28.0 if sign==1 else 24.0)*w
                    x+=sign*(2.8 if sign==1 else 1.4)*roll*w
                    y-=2.1*roll*w
            q=local(np.column_stack((x,y,z)),bed)
            sp=data.splines.new('POLY');sp.points.add(len(s)-1)
            sp.points.foreach_set('co',np.column_stack((q,np.ones(len(q)))).astype('f').ravel())
            radius=rng.uniform(.65,1.13)*(.55+.45*np.sin(np.pi*(.05+.83*t)))*(1-.91*t**3)
            sp.points.foreach_set('radius',radius.astype('f'))
            sp.material_index=int(rng.choice(7,p=[.15,.24,.25,.17,.11,.06,.02]))
            if swept and offset<-.52 and end>.8*arc[-1]:
                sp.material_index=int(rng.choice([3,4,5,6],p=[.25,.35,.31,.09]))
            if locks:
                sp.material_index=int(np.clip(tones[group]+rng.choice([-1,0,1],p=[.12,.72,.16]),0,6))
        if free:
            # Loose, short down-growing hairs lay across the groomed wing.
            # Their roots start higher, giving a natural lip-to-tip transition.
            for j in range(285):
                start=rng.uniform(17,78);end=min(start+rng.uniform(9,24),.84*arc[-1])
                if end<=start:continue
                t=np.linspace(0,1,12);ss=start+(end-start)*t;progress=ss/arc[-1]
                pts,norm=frame_at(ss,arc,path);lateral=rng.uniform(-6.,5.)
                pts+=norm*(lateral+4.7*(t-.58)+rng.uniform(-.8,.8)*np.sin(np.pi*t))[:,None]
                x,y=pts.T;y-=3.0*(1-t)
                z=skin_at(x,y)+np.interp(progress,[0,.3,.6,1],[8.,11.,15.,9.])+1.8*np.sin(np.pi*t)
                q=local(np.column_stack((x,y,z)),bed);sp=data.splines.new('POLY');sp.points.add(11)
                sp.points.foreach_set('co',np.column_stack((q,np.ones(12))).astype('f').ravel())
                sp.points.foreach_set('radius',(rng.uniform(.62,.93)*(.45+.55*np.sin(np.pi*t))*(1-.9*t**2)).astype('f'))
                sp.material_index=int(rng.choice(7,p=[.14,.23,.20,.17,.14,.08,.04]))
    # Seat the old outer bed and its short down-growing hairs into the same
    # converging wedge. Keep the first 43 screen pixels exactly as fitted.
    for obj in old:
        p,counts=geom.surface(obj);q=projection(p,obj);original=q.copy()
        for sign,(arc,path) in paths.items():
            d=sign*(original[:,0]-382);pick=d>42
            if not np.any(pick):continue
            refd=sign*(native[:,0]-382);good=(rgba[:,3]>.015)&(refd>25)
            knots=np.arange(30,106,4)
            med=np.array([np.median(native[good&(abs(refd-k)<4),1]) if np.any(good&(abs(refd-k)<4)) else np.nan for k in knots])
            ok=np.isfinite(med);assert ok.sum()>4
            frac=np.clip((d[pick]-42)/53,0,1)
            # Most of the supporting hairs end in the trough. Scattered longer
            # strands then describe the lifted tips without a solid waxy hook.
            start=np.argmin(abs(sign*(path[:,0]-382)-42))
            length=arc[start]+frac*(.86*arc[-1]-arc[start])
            center,norm=frame_at(length,arc,path);oy=original[pick,1]-np.interp(d[pick],knots[ok],med[ok])
            pts=center+norm*(oy*(1-.78*ease(frac)))[:,None]
            z=depth(pts[:,0],pts[:,1])-.35+1.2*ease(frac)
            if swept:z+=6*ease((frac-.28)/.72)
            if locks:
                tgt=skin_at(pts[:,0],pts[:,1])+np.interp(frac,[0,.45,.75,1],[8.,10.,10.,7.])
                z+=(tgt-z)*ease(frac/.42)
            blend=ease((d[pick]-42)/22)
            q[pick]+=blend[:,None]*(np.column_stack((pts,z))-q[pick])
        p[:,:3]=local(q,obj);geom.assign(obj,p,counts)
        if obj.type=='CURVE':
            for m in obj.data.materials:
                bs=m.node_tree.nodes.get('Principled BSDF')
                if bs:
                    col=bs.inputs['Base Color'].default_value
                    bs.inputs['Base Color'].default_value=tuple(c*.72 for c in col[:3])+(1,)
                    bs.inputs['Specular IOR Level'].default_value=.15
    if curtains:
        # Let shorter hairs drop beside the mouth before long strands turn up.
        # Work in registered image coordinates, then seat every strand in
        # depth against the actual cheek and the groom surface of this rider.
        bristle=np.random.default_rng(567280)
        for sign in (-1,1):
            for j in range(960):
                distance=bristle.uniform(9.,76.)
                u=distance/76.
                center=382+sign*distance
                upper=418.+.28*distance+.0016*distance**2
                span=8.3+11.*np.sin(np.pi*u)**.65
                t=np.linspace(0.,1.,18)
                x=center+sign*((2.3+bristle.uniform(2.,7.))*t+1.2*np.sin(np.pi*t))
                y=upper+bristle.uniform(-6.5,4.5)+span*t*bristle.uniform(.52,1.26)
                z=np.maximum(depth(x,y),skin_at(x,y)+9.)+2.5+2.8*np.sin(np.pi*t)
                q=local(np.column_stack((x,y,z)),bed)
                sp=data.splines.new('POLY');sp.points.add(len(t)-1)
                sp.points.foreach_set('co',np.column_stack((q,np.ones(len(t)))).astype('f').ravel())
                sp.points.foreach_set('radius',(bristle.uniform(.57,1.13)*(.53+.47*np.sin(np.pi*t))*(1-.93*t**2)).astype('f'))
                sp.material_index=int(bristle.choice(7,p=[.14,.23,.23,.18,.13,.07,.02]))
        if valley:
            # Reference traces on the registered front show a narrow opening
            # under the part, widening down to the lip. Carry the descending
            # wing through this notch at both corners, retaining the free tips.
            for ob in [*old,curl]:
                pts,counts=geom.surface(ob)
                q=projection(pts,ob)
                d=abs(q[:,0]-382.0)
                drop=np.interp(d,[0.,6.,16.,31.,45.,56.,68.,79.,95.],[.4,2.,6.5,12.,15.5,14.,8.,1.8,0.])
                weight=ease((q[:,1]-(415.+.27*d))/18.)
                q[:,1]+=drop*weight
                q[:,2]+=(2.4*np.sin(np.pi*np.clip(d/82.,0.,1)))*weight
                pts[:,:3]=local(q,ob);geom.assign(ob,pts,counts)
            # Shorter beard-bound hairs split off below the long returned
            # wing. Vary length and depth to make a feathered lower boundary.
            for sign in (-1,1):
                for j in range(670):
                    d=bristle.uniform(12.,77.)
                    x0b=382.+sign*d
                    y0b=np.interp(d,[12,20,30,42,52,62,77],[428,430,435,441,445,447,450])
                    t=np.linspace(0,1,16)
                    x=x0b+sign*((2.1+bristle.uniform(.5,8.5))*t+1.2*np.sin(np.pi*t))
                    y=y0b+bristle.uniform(-4,2.5)+t*bristle.uniform(12,27)
                    z=np.maximum(depth(x,y),skin_at(x,y)+10.)+2.8+1.9*np.sin(np.pi*t)
                    q=local(np.column_stack((x,y,z)),bed)
                    sp=data.splines.new('POLY');sp.points.add(len(t)-1)
                    sp.points.foreach_set('co',np.column_stack((q,np.ones(len(t)))).astype('f').ravel())
                    sp.points.foreach_set('radius',(bristle.uniform(.55,1.0)*(.67+.33*np.sin(np.pi*t))*(1-.96*t**1.8)).astype('f'))
                    sp.material_index=int(bristle.choice(7,p=[.13,.23,.22,.19,.13,.08,.02]))
        for ob in bpy.context.scene.objects:
            if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('MESH','CURVE'):continue
            pts,counts=geom.surface(ob)
            coords=projection(pts,ob)
            x,y,z=coords.T.copy()
            weight=ease((y-514.)/143.)
            lateral=np.clip(abs(x-383.)/115.,0,1)
            coords[:,0]-=(x-383.)*(.155*weight)
            coords[:,1]-=weight*(1.2+13.*lateral**1.3+2.8*np.sin((x-371.)/13.))
            coords[:,2]-=weight*(3.5+1.7*np.cos((x-375.)/24.))
            pts[:,:3]=local(coords,ob);geom.assign(ob,pts,counts)
    proof=json.loads((parent.parent/'patch-evidence.json').read_text())
    proof.update(moustache_native_guides=len(data.splines),reference_trace='reference-curls.npz',groom_parent=parent.parent.name)
    if follicle:
        import importlib.util
        library=__import__('pathlib').Path(__file__).with_name('sikh_rider_follicles567.py')
        spec=importlib.util.spec_from_file_location('sikh_rider_follicles567',library)
        module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
        proof['visible_moustache_hairs']=module.fit(bpy,root,h,bed,old,curl,skin_at,local,geom,projection,smooth_path,guides,out.name)
    if base_contour:
        profile_path=root/'.runtime/factory-native/sikh552-rider-face-turban-c283-twirlfollicleroot567-profile/frames.json'
        m=np.array(json.loads(profile_path.read_text())['frames'][0]['camera_matrix'])
        axes=np.stack((cam[:3,0],-cam[:3,1],m[:3,0]))
        for ob,points,counts in original_beard:
            f=projection(points,ob)
            mw=np.array(ob.matrix_world);mi=np.linalg.inv(mw)
            w=points[:,:3]@mw[:3,:3].T+mw[:3,3]
            side=(w-m[:3,3])@m[:3,:3]*scale
            x=f[:,0]-382.;y=f[:,1];sx=384.+side[:,0]-145.;sy=384.-side[:,1]-59.
            mid=ease((y-543.)/106.);end=ease((y-615.)/64.)
            # Reference differences at the sides of the jaw fade to a gently
            # rounded chin. Limit spatial variation to the width of a real lock.
            delta_x=-3.*mid+.020*x*mid-.070*x*end
            flank=np.minimum((x/76.)**2,1.5)
            delta_y=end*(3.6-8.0*flank+1.8*np.cos((x+9.)/22.))
            depth=ease((sy-508.)/105.)*(6.5+3.3*np.exp(-((sx-118.)/65.)**2))
            if gathered:
                # Weight the *body* of the lower chin continuously from the
                # jaw, not just its long trailing tips. Ease the lateral apron
                # up toward the sideburn while the central lobes fall.
                jaw=ease((y-476.)/151.)
                flank=np.clip(abs(x)/112.,0.,1.)
                delta_y+=jaw*(8.5-26.*flank**1.52) - .56*np.maximum(y-681.,0)
                delta_x-=.067*x*jaw
                sideback=ease((sx-98.)/91.)*ease((sy-470.)/103.)
                depth-=9.5*sideback
                delta_y-=12.*sideback
            w+=np.column_stack((delta_x,delta_y,depth))@np.linalg.inv(axes.T)/scale
            points[:,:3]=w@mi[:3,:3].T+mi[:3,3];geom.assign(ob,points,counts)
        proof['beard_fit']='Single smooth field on original rooted fibres; frontal width and actual lateral lower apron fitted independently.'
    if 'fringelocksgrain' in out.name:
        lib=__import__('pathlib').Path(__file__).with_name('sikh_rider_beardgrain567.py')
        spec=__import__('importlib.util').util.spec_from_file_location('native_beardgrain',lib)
        mod=__import__('importlib.util').util.module_from_spec(spec);spec.loader.exec_module(mod)
        src=bpy.data.objects['Moustache | lifted guard hairs and narrowing free ends']
        proof['directional_surface_hairs']=mod.apply(bpy,root,h,geom,bpy.data.objects['Sikh rider head'],src,out.name)
    if 'arcbendround567' in out.name:
        from importlib.util import spec_from_file_location,module_from_spec
        from pathlib import Path
        spec=spec_from_file_location('rider_lower_sides',Path(__file__).with_name('sikh_rider_lower567.py'))
        lower=module_from_spec(spec);spec.loader.exec_module(lower)
        lower.fit(root,parent,h,geom,proof)
    bpy.context.view_layer.update();h.report(out,'patch-evidence.json',proof)
    h.report(out,'snapshot.json',h.snapshot(bpy));h.report(out,'dependencies.json',control.dependencies(bpy,root));h.report(out,'script-diagnostics.json',control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=str(out/'scene.blend'),compress=True,check_existing=False)
    return ['scene.blend','snapshot.json','dependencies.json','script-diagnostics.json','patch-evidence.json']
