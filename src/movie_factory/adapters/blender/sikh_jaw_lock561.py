"""Rework one continuous near-cheek lock, registered to the oblique and profile studies."""
import json

import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def smooth(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2*t)


def build(bpy, head, root, checks, geometry, *, study_flow=False, inset=None):
    camera_record = root / '.runtime/factory-native/sikh552-rider-face-turban-c176-chinroots559-profile/frames.json'
    checks.checked(camera_record,'819d19ab6e432e9d7a09b071f89c879aaf0435f9314f2b33a78fe73635b85446')
    cam = np.array(json.loads(camera_record.read_text())['frames'][0]['camera_matrix'])
    basis, origin = cam[:3,:3], cam[:3,3]
    scale = 768/(3.82*1.15)
    ys = [344,358,374,389,402,413,425,438,449,463,477,490,505,516]
    xs = [164,160,154,152,157,168,176,174,163,151,149,157,152,142]
    def spine(y):
        # A cubic interpolant keeps the direction continuous as the hair rolls.
        j=np.clip(np.searchsorted(ys,y)-1,0,len(ys)-2)
        yy,xx=np.array(ys),np.array(xs)
        k=(y-yy[j])/(yy[j+1]-yy[j]); m=np.gradient(xx,yy)
        return xx[j]*(1-smooth(k))+xx[j+1]*smooth(k)+(yy[j+1]-yy[j])*k*(1-k)*((1-k)*m[j]-k*m[j+1])
    layers=[]
    samples=[]
    for obj in bpy.context.scene.objects:
        if obj.hide_render or obj.type not in ('MESH','CURVE') or not obj.name.startswith('Beard |'):
            continue
        pts, counts = geometry.surface(obj)
        matrix=np.array(obj.matrix_world)
        pos=pts[:,:3]@matrix[:3,:3].T+matrix[:3,3]
        projected=(pos-origin)@basis*scale
        x=239+projected[:,0]; y=325-projected[:,1]; z=projected[:,2]
        touch=(x>110)&(x<209)&(y>325)&(y<536)
        if not np.any(touch):
            continue
        samples.append(np.column_stack((x[touch],y[touch],z[touch])))
        layers.append((obj,pts,counts,matrix,np.flatnonzero(touch),x[touch],y[touch],z[touch]))
    points=np.concatenate(samples)
    # Reconstruct the *visible* existing coat in this small area, in 3D depth.
    Y=np.arange(327,534,3); X=np.arange(110,210,3)
    depth=np.full((len(Y),len(X)),np.nan)
    for j,y in enumerate(Y):
        band=points[abs(points[:,1]-y)<4]
        for i,x in enumerate(X):
            vals=band[abs(band[:,0]-x)<4,2]
            if len(vals):depth[j,i]=np.quantile(vals,.97)
    inv=head.matrix_world.inverted_safe()
    ray=(inv.to_3x3() @ Vector(-basis[:,2])).normalized()
    skin=BVHTree.FromObject(head,bpy.context.evaluated_depsgraph_get())
    bare=np.zeros_like(depth)
    for j,y in enumerate(Y):
        for i,x in enumerate(X):
            world=origin+((x-239)*basis[:,0]+(325-y)*basis[:,1])/scale
            hit=skin.ray_cast(inv@Vector(world),ray,25)[0]
            bare[j,i]=((np.array(head.matrix_world@hit)-origin)@basis[:,2])*scale if hit is not None else np.nan
    for j,row in enumerate(bare):
        ok=np.isfinite(row)
        if np.any(ok):row[:]=np.interp(X,X[ok],row[ok])
        elif j:row[:]=bare[j-1]
    depth=np.where(np.isfinite(depth),np.maximum(depth,bare),bare)
    for _ in range(3):
        surround=np.pad(depth,1,mode='edge')
        depth=(4*depth+surround[1:-1,:-2]+surround[1:-1,2:]+surround[:-2,1:-1]+surround[2:,1:-1])/8
    def at(grid,x,y):
        a=np.clip((x-X[0])/3,0,len(X)-1.001);b=np.clip((y-Y[0])/3,0,len(Y)-1.001)
        i=a.astype(int);j=b.astype(int);u=a-i;v=b-j
        return (1-v)*((1-u)*grid[j,i]+u*grid[j,i+1])+v*((1-u)*grid[j+1,i]+u*grid[j+1,i+1])
    moved=0
    for obj,pts,counts,matrix,idx,x,y,z in layers:
        dx=x-spine(np.clip(y,ys[0],ys[-1]))
        w=np.exp(-.5*(dx/12)**2)*smooth((y-352)/26)*smooth((516-y)/22)*smooth((z-at(depth,x,y)+13)/12)
        if inset is not None:
            # Remove opacity from the underlying solids as well as hair volume.
            # The transition is attached to native geometry, independent of camera.
            feather=smooth((25-abs(dx))/13)*smooth((y-345)/28)*smooth((512-y)/30)
            near=smooth((z-at(depth,x,y)+68)/24)
            inset.part_existing(bpy,obj,.98*feather*near,idx,counts)
        sel=w>.02
        if np.any(sel):
            delta=np.linalg.solve(matrix[:3,:3],basis[:,2])/scale
            recess=(5.0+7.0*np.exp(-.5*((y[sel]-399)/16)**2)) if study_flow else 4.5
            pts[idx[sel],:3]-=np.asarray(recess*w[sel])[:,None]*delta
            geometry.assign(obj,pts,counts);moved+=int(sel.sum())
    groom=bpy.data.curves.new('Jaw lock | mixed lengths and overlap','CURVE')
    groom.dimensions='3D';groom.bevel_depth=.0029;groom.bevel_resolution=0
    obj=bpy.data.objects.new('Beard | skin through jaw lock',groom)
    bpy.context.scene.collection.objects.link(obj);obj.parent=head
    for mat in bpy.data.objects['Beard | independent tapered ends'].data.materials:groom.materials.append(mat)
    rng=np.random.default_rng(561)
    if study_flow:
        field_file=root/'results/sikh561-jaw-lock/growth.npy'
        checks.checked(field_file,'6ac0a13e027acf6c15e6bff203b988bf55bbe86e4f004a41c1dba223b6335501')
        field=np.load(field_file,allow_pickle=False)
        # Fibre pigments, not an image projected on the face. A small fraction
        # of lit outer fibres breaks the dark body of a lock at portrait scale.
        for i,value in enumerate((.012,.021,.037,.056)):
            mat=groom.materials[i].copy()
            mat.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(value,value*.78,value*.63,1)
            groom.materials[i]=mat
        def sample(channel,x,y):
            return field[channel,np.clip(np.rint(y).astype(int)-319,0,212),np.clip(np.rint(x).astype(int)-99,0,124)]
    for _ in range(3400 if inset else (1250 if study_flow else 910)):
        # Staggered follicles and free ends give the group its form. No common
        # start plane and no single pointed end shared by all the filaments.
        start=rng.triangular(340,372,450)
        length=rng.uniform(10,32) if rng.random()<.52 else rng.uniform(28,111)
        end=min(514+rng.uniform(-6,5),start+length)
        t=np.linspace(0,1,25);y=start+(end-start)*t
        lateral=rng.normal(0,5.1); phase=rng.uniform(0,6.28)
        x=spine(y)+lateral*(1-.35*t)+rng.uniform(1.4,4.5)*np.sin((y-344)/rng.uniform(8,18)+phase)
        x+=rng.normal(0,3)*t*t
        if study_flow:
            # Follow the study's local hair direction from staggered skin roots.
            # Adjacent fibres can join, part and rejoin. A weak positional
            # constraint keeps them inside the selected cheek region.
            drift=rng.uniform(-.19,.19)
            spread=rng.normal(0,8)
            x[0]=spine(y[0])+spread
            for i in range(1,len(t)):
                dx=.80*sample(0,x[i-1],y[i-1])+drift+.20*np.cos(phase+y[i-1]/9)
                dx+=.026*(spine(y[i])+spread-x[i-1])
                x[i]=x[i-1]+(y[i]-y[i-1])*dx
            x+=rng.uniform(0,2.8)*np.sin(phase+t*rng.uniform(9,19))*t
        coat=at(depth,x,y);skin_z=at(bare,x,y)
        # Each surface hair is born at the skin. The older roots beneath the
        # coat are occluded until the longer hair crosses its neighbour.
        emerge=smooth((y-351)/35)*smooth(t/.24)
        z=skin_z+emerge*(coat-skin_z)+.3+emerge*(1.7+1.8*np.sin(np.pi*t)+rng.uniform(-.8,.8))
        if study_flow:
            # Offset the outside of a group and its interleaved tips at
            # different depths. This remains visible away from the guide camera.
            z+=emerge*(1.5+3.5*sample(1,x,y)+2*np.sin(y/10+phase)*t)
        if inset is not None:
            width=x-spine(y)
            # Rounded body and two distinct trailing groups, with growing
            # depth separation as they fall clear of the skin.
            shell=np.sqrt(np.maximum(0,1-(width/19)**2))
            volume=rng.uniform(.45,1.)*shell
            z+=emerge*(-8+volume*15+4.5*np.sin((y-412)/17+width/8))
            ends=smooth((y-424)/39)
            x+=ends*(4.3*np.sin(width/6+phase*.24)+2.1*np.sin((y-437)/6+phase))
            z+=ends*(3*np.cos(width/7+phase*.3)+2*np.sin(t*7+phase))
        pos=origin+((x-239)[:,None]*basis[:,0]+(325-y)[:,None]*basis[:,1]+z[:,None]*basis[:,2])/scale
        transform=np.array(inv);local=pos@transform[:3,:3].T+transform[:3,3]
        sp=groom.splines.new('POLY');sp.points.add(len(t)-1)
        sp.material_index=int(rng.choice(len(groom.materials),p=[.18,.34,.32,.16]))
        sp.points.foreach_set('co',np.column_stack((local,np.ones(len(t)))).astype('f').ravel())
        sp.points.foreach_set('radius',(rng.uniform(.60,1.15)*(.42+.58*smooth(t/.10))*(1-t**1.7)).astype('f'))
    return dict(reference_volume=True,jaw_lock561=True,near_cheek560=True,rooted_fibres=len(groom.splines),undercoat_points_parted=moved)
