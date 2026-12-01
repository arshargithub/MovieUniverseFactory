"""Fit the artwork's divided lip volume in native depth, including hair-sized edge relief."""
from pathlib import Path
import json
import numpy as np


def fit(bpy,root,h,host,skin,local,geom,projection,smooth_path,result,art,traced,name):
    base_contour='twirlreliefbase' in name
    gathered='twirlreliefbasegather' in name
    fringe='twirlreliefbasegatherfringe' in name
    longlocks='twirlreliefbasegatherfringelocks' in name
    anatomical='twirlreliefform567' in name or base_contour
    broken='fringelocksgrain' in name
    bilateral='locksgrainarc' in name
    return_fit='locksgrainarcbend' in name
    if anatomical:
        f=root/'results/sikh567-wrap-and-twirl/anatomical-chin-contours.npz'
        h.checked(f,'3d1fb24c2b8db4b28c9dde2d9e861d32cacae7dd0dcbf79cff6b332222a959f4')
        forms=np.load(f,allow_pickle=False)
    core=root/'results/sikh562-groom/wing-guide.npz'
    h.checked(core,'a9bcd4dac386a7ec7b50e4bbb225cbf6ab94610378ff869d2ed7d13b547fe382')
    guide=np.load(core,allow_pickle=False)
    rgba=guide['alpha'].copy()
    yy,xx=np.mgrid[408:408+rgba.shape[0],286:286+rgba.shape[1]]
    dx=abs(xx-382.)
    edge=np.clip((85.-dx)/13.,0.,1.)
    rgba*=edge*edge*(3.-2.*edge)
    if gathered:
        # The original lower matte continues across beard hairs below the
        # returning moustache. Fit its own free border before applying pigment.
        lo=np.interp(dx,[0,8,18,30,44,55,66,76,87,100],
                          [441,447,455,459,464,466,465,464,462,458])
        lo+=.95*np.sin(xx*1.11)+.65*np.sin(xx*.43)
        fade=np.clip((lo-yy+1.4)/5.6,0.,1.)
        rgba*=fade*fade*(3.-2.*fade)
        outer=np.clip((80.-dx)/21.,0.,1.)
        rgba*=outer*outer*(3.-2.*outer)
    val=art['light'][yy-401,xx-276]
    t=np.clip((yy-guide['top'])/np.maximum(2,guide['bottom']-guide['top']),0,1)
    # Recess the central part and avoid a dark overhanging lip rim. Every
    # vertex follows the actor's skin in depth and both sides of the face.
    def rise(x,y,phase):
        d=abs(x-382.)
        cross=np.sin(np.pi*np.clip(phase,0,1))**.88
        crown=(5.8+2.6*np.clip(d/55.,0,1))*cross
        part=1.-.47*np.exp(-(d/4.4)**2)
        if gathered:
            return 1.9+part*crown*(1.-.48*np.clip((d-35.)/39.,0.,1.))
        return 1.9+part*crown+np.clip((d-44.)/31.,0,1)*5.7
    relief=rise(xx,yy,t)
    # The distance of the surface carries a shallow directional wave following
    # the individual lock grain rather than a smooth swelled envelope.
    fine=val-(np.roll(val,2,axis=1)+np.roll(val,-2,axis=1))/2
    relief+=np.clip(18*fine,-1.3,1.3)
    z=skin(xx,yy)+relief
    if broken:
        # Lower just the loose bottom edge at the corners. Keep the central
        # part and the short hairs immediately under the nose attached.
        yy_native=yy+4.6*np.sin(np.pi*np.clip((dx-10.)/62.,0,1))**1.5*t**1.35
    else:yy_native=yy
    pts=local(np.column_stack((xx.ravel(),yy_native.ravel(),z.ravel())),host)
    nr,nc=xx.shape
    mask=np.maximum.reduce((rgba[1:,1:],rgba[:-1,:-1],rgba[1:,:-1],rgba[:-1,1:]))>.04
    row,col=np.nonzero(mask);idx=row*nc+col
    mesh=bpy.data.meshes.new('Feathered follicle relief on the upper lip')
    mesh.from_pydata(pts.tolist(),[],np.column_stack((idx+nc,idx+nc+1,idx+1,idx)).tolist())
    mesh.update()
    obj=bpy.data.objects.new('Moustache | cheek-bound registered hair relief',mesh)
    bpy.context.scene.collection.objects.link(obj);obj.parent=host.parent;obj.matrix_world=host.matrix_world.copy()
    for poly in mesh.polygons:poly.use_smooth=True
    color=mesh.color_attributes.new('Registered hair value','FLOAT_COLOR','POINT')
    # Sample individual dark separations and highlights from the actual study.
    # The coloured albedo carries hair detail under the scene's own two lights.
    val=np.clip(val+.37*fine,.024,.62)
    linear=np.clip(((val+.055)/1.055)**2.4,.002,.13)
    color.data.foreach_set('color',np.stack([linear,linear*.84,linear*.72,rgba],axis=-1).astype('f').ravel())
    mat=bpy.data.materials.new('Moustache | source-directed naturally dark hair');mat.use_nodes=True
    tree=mat.node_tree;bs=tree.nodes['Principled BSDF'];v=tree.nodes.new('ShaderNodeVertexColor');v.layer_name=color.name
    tree.links.new(v.outputs['Color'],bs.inputs['Base Color']);tree.links.new(v.outputs['Alpha'],bs.inputs['Alpha'])
    bs.inputs['Roughness'].default_value=.82;bs.inputs['Specular IOR Level'].default_value=.10
    # Fill the deepest local occlusion slightly. Keep the diffuse and rim response to scene lighting.
    tree.links.new(v.outputs['Color'],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.16
    obj.data.materials.append(mat)
    host.hide_render=True;result.hide_render=True
    strand=bpy.data.curves.new('Fine hair over the registered parted lip','CURVE')
    strand.dimensions='3D';strand.bevel_depth=.00205;strand.bevel_resolution=1
    hair=bpy.data.objects.new('Moustache | lifted guard hairs and narrowing free ends',strand)
    bpy.context.scene.collection.objects.link(hair);hair.parent=host.parent;hair.matrix_world=host.matrix_world.copy()
    for m in result.data.materials:strand.materials.append(m)
    rng=np.random.default_rng(567287)
    omitted=0
    counts_by_region={}
    region='lip'
    def put(x,y,z,w,tone):
        nonlocal omitted
        if broken and region.startswith('short'):
            distance=abs(x-382.)
            low=np.clip((y-(416.+.27*distance))/23.,0.,1.)
            y=y+4.6*np.sin(np.pi*np.clip((distance-10.)/62.,0,1))**1.5*low**1.35
        stat=counts_by_region.setdefault(region,[0,0,0])
        valid=bool(np.all((z>=-2000)&(z<=-1760)))
        continuous=bool(np.max(np.abs(np.diff(z)))<=6.5)
        if longlocks and not(valid and continuous):
            # Reject rather than extend a strand through unobserved space.
            stat[1 if not valid else 2]+=1
            omitted+=1
            return
        stat[0]+=1
        q=local(np.column_stack((x,y,z)),host)
        sp=strand.splines.new('POLY');sp.points.add(len(q)-1)
        sp.points.foreach_set('co',np.column_stack((q,np.ones(len(q)))).astype('f').ravel())
        sp.points.foreach_set('radius',w.astype('f'));sp.material_index=int(np.clip(tone,0,6))
    for sign,side in ((-1,'left'),(1,'right')):
        # Short broken surface hairs rotate from outward to down/out. Their
        # varied roots cross the mesh edge without drawing another border.
        region='short_'+side
        for j in range(1250):
            x0=382+sign*rng.uniform(1.,78.)
            c=int(x0)-286
            y0=rng.uniform(guide['top'][c]-1.,guide['bottom'][c]+1.)
            if rng.random()>rgba[int(y0)-408,c]:continue
            pigment=val[int(y0)-408,c]
            ang=art['direction'][int(y0)-401,int(x0)-276]
            t=np.linspace(0,1,15);length=rng.uniform(5.,16.)
            x=x0+sign*length*(.22+.57*abs(np.cos(ang)))*t
            y=y0+length*(.5+.48*abs(np.sin(ang)))*t
            k=np.clip(x.astype(int)-286,0,nc-1)
            keep=np.flatnonzero((y>guide['bottom'][k]+rng.uniform(1.,4.))|(abs(x-382)>82.))
            stop=max(2,int(keep[0])+1) if len(keep) else len(x)
            x,y,k=x[:stop],y[:stop],k[:stop];t=np.linspace(0,1,len(x))
            phase=(y-guide['top'][k])/np.maximum(1,guide['bottom'][k]-guide['top'][k])
            z=skin(x,y)+rise(x,y,phase)+.85+1.4*np.sin(np.pi*t)
            put(x,y,z,rng.uniform(.45,.91)*(.65+.35*np.sin(np.pi*t))*(1-.90*t**2),
                round((pigment-.045)*19+rng.normal(.4,.85)))
        if longlocks:
            # These fibres begin within the rooted upper lip. A single loose
            # group follows a descending arc, gathers, and makes the return.
            # The previous free ends grew from a second, disconnected arc.
            region='return_'+side
            targets=traced[side].copy()
            if broken and not bilateral:
                # The nearer tip doubles back only a few hairs. Allow a better
                # view of the short upstroke instead of a long skin-coloured loop.
                inward=np.linspace(0,1,len(targets))**5
                targets[:,0]+=sign*(8.2 if sign<0 else 2.8)*inward
                targets[:,1]+=1.1*inward
            outer_skin=skin(*targets[:,:2].T)
            ceiling=(63. if sign<0 else 43.) if bilateral else (39. if sign<0 else 33.)
            # Allow the free hairs to leave the rounded cheek. A 39-pixel
            # ceiling made successive points project onto the same x in the
            # reverse camera, turning the target loop into a vertical spike.
            if bilateral:
                advance=np.linspace(0.,1.,len(targets))
                ceiling=np.minimum(ceiling,12.+65.*np.sin(np.pi*np.clip(.04+.84*advance,0,1))**.82)
            targets[:,2]=np.clip(targets[:,2],outer_skin+4.,outer_skin+ceiling)
            if return_fit and sign<0:
                # Control the far silhouette directly. The frontal x/y marks
                # still govern the entire path. Adjust depth to give the
                # extreme point and the final tip a small visible separation.
                def camera(key):
                    f=root/f'.runtime/factory-native/sikh552-rider-face-turban-c289-twirlreliefbase567-{key}/frames.json'
                    return np.array(json.loads(f.read_text())['frames'][0]['camera_matrix'])
                cf,cr=camera('front'),camera('right');scale=768./(3.82*1.15)
                world=cf[:3,3]+np.column_stack((targets[:,0]-384.,384.-targets[:,1],targets[:,2]))@cf[:3,:3].T/scale
                horizontal=384.+(world-cr[:3,3])@cr[:3,0]*scale
                goal=np.array([horizontal[0],horizontal[1],horizontal[2],229.5,226.5,224.,222.4,222.1,223.,225.0,226.1])
                targets[:,2]+=(goal-horizontal)/(cf[:3,2]@cr[:3,0])
                targets[:,1]+=1.5*np.linspace(0,1,len(targets))**3
            prefix=np.array([[5.,419.],[15.,422.],[28.,429.],[41.,437.]])
            px=382.+sign*prefix[:,0];py=prefix[:,1]
            rootpath=np.column_stack([px,py,skin(px,py)+np.array([4.,9.,10.,10.])])
            knots=np.vstack((rootpath,targets))
            length,path=smooth_path(knots)
            dist=np.concatenate(([0.],np.cumsum(np.linalg.norm(np.diff(path[:,:2],axis=0),axis=1))))
            dist/=dist[-1]
            for group in range(92):
                start=rng.uniform(.015,.54)
                end=rng.choice([rng.uniform(.43,.78),rng.uniform(.76,.95),rng.uniform(.95,1.)],p=[.56,.31,.13])
                end=max(start+.20,end)
                phase=rng.uniform(0,2*np.pi);spread=rng.normal(0,.55)
                for j in range(13):
                    t=np.linspace(0,1,37);u=start+rng.normal(0,.013)+(end-start+rng.normal(0,.027))*t
                    u=np.clip(u,0,1)
                    q=np.column_stack([np.interp(u,dist,path[:,k]) for k in range(3)])
                    tangent=np.gradient(q[:,:2],axis=0)
                    norm=np.column_stack((-tangent[:,1],tangent[:,0]))/np.maximum(np.linalg.norm(tangent,axis=1),.01)[:,None]
                    thick=np.interp(u,[0,.17,.40,.62,.78,.90,1.],[5.,8.6,6.7,4.2,2.3,1.4,.15])
                    wav=spread+.24*np.sin(phase+u*13.)+rng.normal(0,.13)
                    q[:,:2]+=sign*norm*(thick*wav)[:,None]
                    q[:,1]+=1.7*np.sin(np.pi*u)**2 + .65*np.sin(phase+u*11.)
                    q[:,2]+=np.interp(u,[0,.3,.65,.9,1.],[1.1,3.6,2.3,1.4,.2])*(.43+np.sin(phase)+rng.normal(0,.26))
                    pigment=art['light'][int(np.clip(q[len(q)//2,1]-401,0,84)),int(np.clip(q[len(q)//2,0]-276,0,215))]
                    tone=int(np.clip(round(pigment*21.+rng.normal(-.36,.7)),0,6))
                    rad=rng.uniform(.42,.84)*np.sin(np.pi*np.clip(.09+.89*t,0,1))**.7*(1.-.65*t**3)
                    if broken:
                        # Coherent small groups, separated by slightly unequal
                        # low points. Dark root hairs yield visually to the finer
                        # and irregularly lit hairs at the final sweep.
                        q[:,1]+=np.interp(u,[0,.24,.47,.72,.91,1.],[0,1.8,4.0,1.7,.3,0])
                        q[:,1]+=np.sin(phase+u*12.)*(.2+1.4*np.sin(np.pi*u)**2)
                        q[:,2]-=2.6*(1-u)**.9
                        rad*=.64 if group%8 else .84
                        tone=max(0,tone-(1 if group%7 else 0))
                    if return_fit:
                        # Some long hairs fall out of the sweep at its low
                        # point and join the beard. Only the gathered minority
                        # define the most elevated free end.
                        release=np.clip((u-.52)/.32,0.,1.)
                        if group%5==0:
                            q[:,1]+=(5.+3.5*np.cos(phase))*release**1.4
                            q[:,2]-=(6.+5.*np.sin(phase))*release
                            q[:,0]+=sign*1.2*np.cos(phase)*release
                        else:
                            rad*=1.-.24*np.clip((u-.74)/.24,0,1)
                    put(*q.T,rad,tone)
            continue
        curve=traced[side].copy();x,y,z=curve.T;bare=skin(x,y);curve[:,2]=np.clip(z,bare+6.,bare+36.)
        arc,path=smooth_path(curve)
        # A loose, slender three-dimensional return. Inner and outer surfaces
        # share a common final tangent; the last few hairs break up naturally.
        for j in range(670 if gathered else 1070):
            t=np.linspace(0,1,34);a=rng.uniform(0,.53)
            b=.49+.51*rng.beta(3.2,1.6)
            if j%36==0:b=rng.uniform(.96,1.)
            u=a+(max(a+.12,b)-a)*t
            q=np.column_stack([np.interp(u*arc[-1],arc,path[:,k]) for k in range(3)])
            dx,dy=np.gradient(q[:,:2],axis=0).T;den=np.maximum(np.hypot(dx,dy),.001)
            half=np.interp(u,[0,.29,.52,.72,.9,1.02],[8.,6.,3.4,2.,.8,.22])
            if anatomical:
                half*=1.-.34*np.clip((u-.47)/.45,0.,1.)
            if gathered:
                half*=np.interp(u,[0,.28,.52,.78,1.],[.94,.86,.71,.85,.9])
            off=half*(rng.uniform(-1,1)+.21*np.sin(9*t+rng.uniform(0,6.28)))
            q[:,0]-=sign*dy/den*off;q[:,1]+=sign*dx/den*off
            q[:,2]+=rng.uniform(-1,1)*np.interp(u,[0,.45,.72,.93,1.],[5.2,3.5,1.8,.6,.1])
            w=rng.uniform(.51,.98)*(.52+.48*np.sin(np.pi*t))*(1-.93*t**2.4)
            tone=rng.choice(7,p=[.13,.21,.22,.19,.13,.09,.03])
            if anatomical:
                end=np.clip((u-.58)/.4,0,1)
                q[:,1]-=2.85*end*end*(3.-2.*end)
                q[:,0]-=sign*1.25*end**2
                if j%36==0:
                    tone=int(rng.choice([3,4,5],p=[.3,.51,.19]))
                    q[:,2]+=1.1*end
            if base_contour and j%21==0:
                # A few independent finish hairs catch the native light around
                # the arc. Their varied endpoints keep the return open and fine.
                end=np.clip((u-.57)/.4,0,1)
                q[:,1]-=(1.0+1.4*np.cos(j))*end
                q[:,0]-=sign*.75*np.sin(j)*end
                q[:,2]+=1.7*np.sin(t*np.pi)*end
                tone=int(rng.choice([3,4,5],p=[.34,.5,.16]))
            if gathered:
                # Let part of the lock follow gravity into the low point.
                # Separate the flyaways before the turn without thickening its tip.
                q[:,1]+=np.interp(u,[0,.22,.49,.72,1.],[0,2.8,2.4,.2,0])
                drift=rng.uniform(-1.35,1.35)*np.sin(np.pi*t)
                q[:,1]+=drift;q[:,2]+=rng.uniform(-1.8,.9)*np.sin(np.pi*t)
                w*=.82
            if fringe:
                # Resolve the open loop on the near quarter. Keep the lowest
                # point of the curl supported by the long fine hairs beneath.
                wide=np.clip((u-.47)/.3,0,1)
                q[:,2]-=(3.5 if sign<0 else .9)*wide*(1-.65*t)
                q[:,1]+=1.5*wide*(1.-t)
            put(*q.T,w,tone)
    if fringe:
        f=root/'results/sikh567-wrap-and-twirl/perioral.npz'
        h.checked(f,'e47d772e807fcfdbaa57c1b4dcf4a6fbba2147d53b1451e59ea6b87cafdf8baf')
        data=np.load(f,allow_pickle=False)
        integ=data['depth'];pigment=data['rgb']
        def surface(x,y):
            u=np.clip(x-269.,0,integ.shape[1]-1.01);v=np.clip(y-415.,0,integ.shape[0]-1.01)
            i=u.astype(int);k=v.astype(int);fu=u-i;fv=v-k
            return ((1-fu)*(1-fv)*integ[k,i]+fu*(1-fv)*integ[k,i+1]+
                    (1-fu)*fv*integ[k+1,i]+fu*fv*integ[k+1,i+1])
        region='underlip'
        for _ in range(6600):
            x0=rng.uniform(285.,478.);d=x0-382.;a=abs(d)
            # From beneath the lower lip at centre up to the hair-bearing
            # cheek at the corners. Never plant hairs on the lips.
            border=np.interp(a,[0,15,27,37,50,66,85,98],[468,469,474,475,469,458,448,446])
            if longlocks and a>70.:continue
            y0=rng.uniform(border,507. if longlocks else 511.)
            r,g,b=pigment[int(y0)-415,int(x0)-269]
            dense=np.clip((.62-r)/.45,0,1)**2
            if rng.random()>dense:continue
            if r>=.36 and a<53:continue
            t=np.linspace(0,1,13);ang=rng.uniform(.25,.65)*np.sign(d)
            length=rng.uniform(6.,24.)*(.77+.37*dense)
            x=x0+ang*length*t+rng.uniform(-1.5,1.5)*np.sin(t*np.pi)
            y=y0+length*t
            bare=surface(x,y)
            if longlocks:
                # This cluster grows only on visible chin skin. Shorten hairs
                # at the receding jaw; the next patch is already real beard.
                bad=~((bare>=-1990.)&(bare<=-1770.))
                bad[1:]|=np.abs(np.diff(bare))>5.0
                end=np.flatnonzero(bad)
                if len(end):
                    keep=int(end[0])
                    if keep<5:continue
                    x,y,bare=x[:keep],y[:keep],bare[:keep]
                    t=np.linspace(0,1,keep)
            z=bare+.72+1.25*np.sin(t*np.pi)+1.0*t
            put(x,y,z,rng.uniform(.49,1.03)*(.65+.35*np.sin(t*np.pi))*(1.-.97*t**1.8),
                np.clip(round(1.+4.*g+rng.normal(0,.9)),0,5))
        # A second set of roots near the tips breaks up the boundary between
        # downward cheek growth and longer hairs swept into the turn.
        for sign in (-1,1):
            region='corner_'+str(sign)
            for _ in range(360):
                t=np.linspace(0,1,17);d=rng.uniform(52.,82.)
                x0=382+sign*d
                y0=np.interp(d,[52,64,72,82],[445,452,456,454])+rng.uniform(-4,4)
                x=x0+sign*(rng.uniform(-1.5,4.)*t+rng.uniform(2,5)*np.sin(t*np.pi))
                y=y0+rng.uniform(9.,23.)*t
                z=surface(x,y)+2.4+rng.uniform(4,9)*np.sin(t*np.pi)
                put(x,y,z,rng.uniform(.53,.98)*(.68+.32*np.sin(t*np.pi))*(1-.97*t**2),
                    rng.choice([0,1,2,3,4],p=[.19,.40,.26,.12,.03]))
    # Fit the lower rear of the beard in actual lateral projection, moving
    # depth without disturbing the frontal width of the two chin lobes.
    r=root/'.runtime/factory-native/sikh552-rider-face-turban-c283-twirlfollicleroot567-profile/frames.json'
    m=np.array(json.loads(r.read_text())['frames'][0]['camera_matrix']);scale=768/(3.82*1.15)
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('MESH','CURVE'):continue
        pts,counts=geom.surface(ob);mw=np.array(ob.matrix_world);inv=np.linalg.inv(mw)
        world=pts[:,:3]@mw[:3,:3].T+mw[:3,3]
        projected=(world-m[:3,3])@m[:3,:3]*scale
        x=384+projected[:,0]-145;y=384-projected[:,1]-59
        w=np.clip((y-475.)/122.,0,1);w*=w*(3.-2.*w)
        rear=np.clip((x-72.)/122.,0,1)
        delta=-w*(6.+23.*rear**1.5)
        world+=delta[:,None]*m[:3,0]/scale
        if anatomical:
            front_file=root/'.runtime/factory-native/sikh552-rider-face-turban-c283-twirlfollicleroot567-front/frames.json'
            fm=np.array(json.loads(front_file.read_text())['frames'][0]['camera_matrix'])
            fq=(world-fm[:3,3])@fm[:3,:3]*scale
            sq=(world-m[:3,3])@m[:3,:3]*scale
            fx,fy=384.+fq[:,0],384.-fq[:,1]
            sx,sy=384.+sq[:,0]-145.,384.-sq[:,1]-59.
            activation=np.clip((fy-523.)/134.,0.,1.);activation*=activation*(3.-2.*activation)
            # The frontal study's neck shadow continues to row 711, but
            # the actual wispy chin lobes finish at about 690.
            drop=-18.3*activation
            def remap(value,y_old,y_new,original,destination):
                lo,hi=(np.interp(y_old,original[:,0],original[:,j]) for j in (1,2))
                a,b=(np.interp(y_new,destination[:,0],destination[:,j]) for j in (1,2))
                ratio=np.clip((b-a)/np.maximum(hi-lo,10.),.63,1.38)
                return (a+b)*.5+(value-(lo+hi)*.5)*ratio
            newx=remap(fx,fy,fy+drop,forms['front_native'],forms['front_source'])
            # The actual rider lip sits slightly lower in the lateral camera.
            newside=remap(sx,sy,sy+drop-7.,forms['side_native'],forms['side_source'])
            delta=np.column_stack((np.clip(newx-fx,-30.,30.)*activation,drop,
                                   np.clip(newside-sx,-32.,32.)*activation))
            axes=np.stack((fm[:3,0],-fm[:3,1],m[:3,0]))
            world+=delta@np.linalg.inv(axes.T)/scale
        pts[:,:3]=world@inv[:3,:3].T+inv[:3,3];geom.assign(ob,pts,counts)
    if longlocks:
        assert len(strand.splines)>1700 and omitted<len(strand.splines)*.08, counts_by_region
        assert min(counts_by_region["return_"+side][0] for side in ("left","right"))>=800
        hair["missed_surface_paths_omitted"]=omitted
        hair["visible_strands_by_region"]=json.dumps(counts_by_region)
    return len(strand.splines)
