"""Separate the long lock shapes from transverse bands in the native drape."""
import numpy as np


def ease(x):
    t = np.clip(x, 0., 1.)
    return t*t*(3.-2.*t)


def blur(field, axis, sigma):
    n = int(3*sigma)+1
    padded = np.pad(field, [(n,n) if i == axis else (0,0) for i in range(2)],
                    mode='wrap' if axis == 1 else 'edge')
    kernel = np.exp(-.5*(np.arange(-n,n+1)/sigma)**2)
    return np.apply_along_axis(lambda row: np.convolve(row,kernel/kernel.sum(),'valid'),axis,padded)


def apply(bpy, head, root, h, geo):
    group = bpy.data.node_groups['Hair locks | rest-space source variation']
    for tex in group.nodes:
        if tex.type != 'TEX_IMAGE':
            continue
        side = 'side' if 'side' in tex.image.name else 'front'
        digest = {'front':'2cf454485039b7a4e0413d7b22369a25d5d3107bbd98d001ed7331a5438b66f5',
                  'side':'2b7aaf7fa34dbbfe5cd77360fe4fd993b47a47e3ef85b0e88bd11f30dde38141'}[side]
        p=root/f'results/sikh562-groom/locks-{side}.png'
        h.checked(p,digest)
        im=bpy.data.images.load(str(p),check_existing=False)
        im.colorspace_settings.name='Non-Color';im.pack();tex.image=im
    H=np.asarray(head.matrix_world)
    owners=[];samples=[];mats=set()
    for ob in bpy.context.scene.objects:
        if ob.hide_render or not ob.name.startswith('Beard |') or ob.type not in ('CURVE','MESH'):
            continue
        pts,counts=geo.surface(ob)
        T=np.linalg.solve(H,np.asarray(ob.matrix_world))
        world=pts[:,:3]@T[:3,:3].T+T[:3,3]
        owners.append((ob,pts,counts,T,world))
        samples.append(world[::max(1,len(world)//100000)])
        mats.update(m for m in ob.data.materials if m and m.use_nodes)
    for m in mats:
        for bs in m.node_tree.nodes:
            if bs.type=='BSDF_PRINCIPLED':
                bs.inputs['Specular IOR Level'].default_value=.095
                bs.inputs['Roughness'].default_value=.76
    cloud=np.vstack(samples)
    Z0,Z1=-2.15,-.3
    NZ,NA=108,120
    def polar(v):
        # Use a single quiet centreline interior to the entire groom.
        x,y,z=v.T
        theta=np.arctan2(x,-(y+.51))
        return np.hypot(x,y+.51),(z-Z0)*(NZ-1)/(Z1-Z0),(theta+np.pi)*NA/(2*np.pi)
    rad,zi,ai=polar(cloud)
    good=(zi>=0)&(zi<NZ-1)
    idx=np.round(zi[good]).astype(int)*NA+np.round(ai[good]).astype(int)%NA
    rr=rad[good];order=np.lexsort((rr,idx));keys,first,nums=np.unique(idx[order],return_index=True,return_counts=True)
    surf=np.zeros(NZ*NA);weights=np.zeros_like(surf)
    surf[keys]=rr[order[first+np.rint((nums-1)*.964).astype(int)]]
    weights[keys]=np.minimum(nums/8,1)
    weights=weights.reshape(NZ,NA);surf=surf.reshape(NZ,NA)
    def smooth(z,a):
        return blur(blur(surf*weights,0,z),1,a)/np.maximum(1e-6,blur(blur(weights,0,z),1,a))
    close=smooth(1.2,1.2)
    long=smooth(5.9,1.6)
    correction=np.clip(long-close,-.083,.083)
    affected=0
    for ob,pts,counts,T,v in owners:
        r,zi,ai=polar(v);z=v[:,2];x,y=v[:,:2].T
        row=np.clip(zi,0,NZ-1.001);col=ai%NA
        j=row.astype(int);i=col.astype(int);f=row-j;g=col-i
        def sample(a):
            return ((1-f)*((1-g)*a[j,i]+g*a[j,(i+1)%NA])+f*((1-g)*a[j+1,i]+g*a[j+1,(i+1)%NA]))
        w=ease((-.48-z)/.24)*ease((z+1.87)/.24)*ease((r-sample(close)+.26)/.24)
        shift=sample(correction)*w*.95
        dirxy=np.column_stack((x,y+.51))/np.maximum(.001,r[:,None])
        delta=np.column_stack((dirxy*shift[:,None],np.zeros_like(shift)))
        pts[:,:3]+=delta@np.linalg.inv(T[:3,:3]).T
        geo.assign(ob,pts,counts);affected+=int(np.count_nonzero(abs(shift)>.005))
    return {'native_coat_relief562':affected,'sampled_surface_bins':int(len(keys)),
            'radial_adjustment_limits':[float(correction.min()),float(correction.max())]}
