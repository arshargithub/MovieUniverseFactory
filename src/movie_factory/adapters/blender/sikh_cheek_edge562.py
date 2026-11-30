"""Fit the short cheek coat to the actual skin on either side using the positive side study."""
import json
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def ease(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)

def fit(bpy,head,root,h,geometry,regrow=False):
    filename=root/'results/sikh562-groom/edge-guide.npz'
    h.checked(filename,'0b001fa1a9128d6390e8204f4776a43d833aba30f0848969a12982489bfa6154')
    edge=np.load(filename,allow_pickle=False)['exposure']
    pose=root/'.runtime/factory-native/sikh552-rider-face-turban-c180-graduated560-profile/frames.json'
    h.checked(pose,'85aad5ee6afbcd174e4f59adefdbf1cfa670740ee7d050750db3e3fc5c210cc6')
    cam=np.asarray(json.loads(pose.read_text())['frames'][0]['camera_matrix'])
    basis,origin=cam[:3,:3],cam[:3,3];scale=768/(3.82*1.15)
    H=np.asarray(head.matrix_world);inv=np.linalg.inv(H)
    flip=np.diag([-1.,1.,1.]);skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    X=np.arange(86,222,2);Y=np.arange(268,454,2)
    fibres=0
    if regrow:
        src=root/'results/sikh562-groom/stubble-guide.npz'
        h.checked(src,'5feab0c15e6148d005cdea82d0845c9a3273e91a7a892c83ca95637b31b3716b')
        growth=np.load(src,allow_pickle=False)
        rng=np.random.default_rng(197562)
        coat=bpy.data.curves.new('Cheeks | indigenous short follicles','CURVE');coat.dimensions='3D';coat.bevel_depth=.0024;coat.bevel_resolution=0
        obj=bpy.data.objects.new('Beard | gradual short cheek coat',coat);bpy.context.scene.collection.objects.link(obj);obj.parent=head
        for lum in [.009,.016,.029,.045,.07,.105]:
            mat=bpy.data.materials.new('Cheek | dark short shaft');mat.use_nodes=True
            bs=mat.node_tree.nodes['Principled BSDF'];bs.inputs['Base Color'].default_value=(lum,lum*.80,lum*.65,1);bs.inputs['Roughness'].default_value=.72;bs.inputs['Specular IOR Level'].default_value=.19;coat.materials.append(mat)
    count=0
    for side in [np.eye(3),flip]:
        # The profile-study camera defines the landmarks. Reflect its rays in
        # head-local space for the hidden cheek, never across the image plane.
        transform=H[:3,:3]@side@inv[:3,:3];offset=H[:3,3]-transform@H[:3,3]
        eye=transform@origin+offset;axes=transform@basis
        ray=Vector(inv[:3,:3]@(-axes[:,2])).normalized()
        bare=np.zeros((len(Y),len(X)));valid=np.zeros_like(bare)
        for j,y in enumerate(Y):
            for i,x in enumerate(X):
                world=eye+((x-239)*axes[:,0]+(325-y)*axes[:,1])/scale
                hit=skin.ray_cast(Vector(inv[:3,:3]@world+inv[:3,3]),ray,28)[0]
                if hit is not None:
                    bare[j,i]=(H[:3,:3]@np.array(hit)+H[:3,3]-eye)@axes[:,2]*scale;valid[j,i]=1
        def at(array,x,y):
            a=np.clip((x-X[0])/2,0,len(X)-1.01);b=np.clip((y-Y[0])/2,0,len(Y)-1.01)
            i=a.astype(int);j=b.astype(int);f=a-i;g=b-j
            return (1-f)*((1-g)*array[j,i]+g*array[j+1,i])+f*((1-g)*array[j,i+1]+g*array[j+1,i+1])
        for o in bpy.context.scene.objects:
            if o.name=='Beard | gradual short cheek coat' or o.hide_render or not o.name.startswith('Beard |') or o.type not in ('CURVE','MESH'):continue
            pts,counts=geometry.surface(o);mat=np.asarray(o.matrix_world)
            world=pts[:,:3]@mat[:3,:3].T+mat[:3,3]
            projected=(world-eye)@axes*scale
            x=239+projected[:,0];y=325-projected[:,1];z=projected[:,2]
            ix=np.flatnonzero((x>X[0])&(x<X[-1])&(y>Y[0])&(y<Y[-1]))
            if not len(ix):continue
            x,y,z=x[ix],y[ix],z[ix]
            skin_z=at(bare,x,y);diff=z-skin_z
            upper=np.interp(x,[88,105,125,150,178,198,221],[405,399,374,345,317,284,296])
            width=ease((x-91)/23)*ease((219-x)/22)*ease((y-upper+17)/19)*ease((upper+68-y)/27)
            # The complexion in the positive is a mixing weight for the amount
            # of *actual native skin* showing through. No skin colour is pasted.
            weight=width*at(edge,x,y)*ease((diff+10)/9)*ease((at(valid,x,y)-.97)/.025)
            if regrow:
                # Remove coarse growth completely where it currently forms a
                # hard lip. The interval is backed by a verified skin ray.
                broad=ease((x-93)/16)*ease((216-x)/18)*ease((y-upper+24)/15)*ease((upper+70-y)/33)
                weight=broad*ease((diff+12)/9)*ease((at(valid,x,y)-.97)/.025)
            if not np.any(weight>.002):continue
            inset=weight*np.maximum(0,diff+2.4)
            pts[ix,:3]-=inset[:,None]*np.linalg.solve(mat[:3,:3],axes[:,2])/scale
            if counts is not None:
                density=np.ones(len(pts),'f');density[ix]=np.clip(1-weight*.94,0,1)
                ends=np.r_[0,np.cumsum(counts)]
                for sp,a,b in zip(o.data.splines,ends[:-1],ends[1:]):
                    if density[a:b].min()>.99:continue
                    r=np.empty(b-a,'f');sp.points.foreach_get('radius',r)
                    sp.points.foreach_set('radius',(r*density[a:b]).astype('f'))
            geometry.assign(o,pts,counts);count+=int((weight>.1).sum())
        if regrow:
            for _ in range(11800):
                x=rng.uniform(93,216)
                top=np.interp(x,[88,105,125,150,178,198,221],[405,399,374,345,317,284,296])
                d=rng.uniform(-18,71);y=top+d
                j=int(np.clip(y-260,0,213));i=int(np.clip(x-79,0,151))
                den=growth['density'][j,i]*ease((d+17)/31)
                margin=ease((x-93)/16)*ease((216-x)/18)*ease((74-d)/16)
                if rng.random()>den*margin or at(valid,np.array([x]),np.array([y]))[0]<.999:continue
                t=np.linspace(0,1,10)
                vx,vy=growth['flow'][:,j,i]
                if vy<0:vx,vy=-vx,-vy
                vx=.62*vx+.38*rng.uniform(-.52,.32)
                vy=.62*vy+.38*rng.uniform(.55,1.)
                length=(1.5+13.0*ease((d+8)/64))*rng.uniform(.55,1.45)
                xx=x+t*vx*length+.75*np.sin(t*np.pi)*rng.uniform(-1,1)
                yy=y+t*vy*length
                if float(np.min(at(valid,xx,yy)))<.996:continue
                zz=at(bare,xx,yy)+.09+t*(.8+4.5*ease((d-4)/56))+np.sin(t*np.pi)*rng.uniform(.10,.90)
                ww=eye+((xx-239)[:,None]*axes[:,0]+(325-yy)[:,None]*axes[:,1]+zz[:,None]*axes[:,2])/scale
                pos=ww@inv[:3,:3].T+inv[:3,3]
                sp=coat.splines.new('POLY');sp.points.add(9);sp.points.foreach_set('co',np.column_stack((pos,np.ones(10))).astype('f').ravel())
                rr=rng.uniform(.56,1.04)*(.62+.38*np.sin(np.pi*t))*(1-t**2)
                sp.points.foreach_set('radius',rr.astype('f'));sp.material_index=int(rng.choice(6,p=[.22,.32,.24,.12,.07,.03]));fibres+=1
    return dict(reference_volume=True,neighbors562=True,mouth_window562=True,lower_groom562=True,cheek_edge562=True,affected=count,short_fibres=fibres)
