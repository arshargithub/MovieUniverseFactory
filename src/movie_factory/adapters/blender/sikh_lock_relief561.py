"""Change only the already visible C182 fibres, keeping their roots and undercoat."""
import json

import numpy as np

def ease(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)

def reshape(bpy,root,h,geometry):
    rec=root/'.runtime/factory-native/sikh552-rider-face-turban-c176-chinroots559-profile/frames.json'
    h.checked(rec,'819d19ab6e432e9d7a09b071f89c879aaf0435f9314f2b33a78fe73635b85446')
    cam=np.asarray(json.loads(rec.read_text())['frames'][0]['camera_matrix'])
    obj=bpy.data.objects['Beard | skin through jaw lock']
    pts,counts=geometry.surface(obj)
    assert len(set(counts))==1 and len(counts)==1250
    m=np.array(obj.matrix_world)
    scale=768/(3.82*1.15)
    basis=cam[:3,:3]
    v=((pts[:,:3]@m[:3,:3].T+m[:3,3]-cam[:3,3])@basis*scale).reshape(len(counts),counts[0],3)
    x=v[:,:,0]+239;y=325-v[:,:,1];z=v[:,:,2]
    # Estimate the outside surface of the already visible group. Fit a smooth
    # lengthwise depth envelope instead of making every fibre copy each ridge.
    rows=np.arange(340,521,3)
    values=[]
    for r in rows:
        local=z[abs(y-r)<4]
        values.append(np.quantile(local,.88) if len(local) else np.nan)
    valid=np.isfinite(values)
    outer=np.interp(rows,rows[valid],np.asarray(values)[valid])
    upper=np.max(np.lib.stride_tricks.sliding_window_view(np.pad(outer,7,mode='edge'),15),axis=1)
    support=np.convolve(np.pad(upper,5,mode='edge'),np.hanning(11)/np.hanning(11).sum(),'valid')
    envelope=np.interp(y,rows,support)
    # Nearby roots feed a few overlapping families with different roll, depth
    # and finish. Preserve every root in world space and avoid a bare cutout.
    rng=np.random.default_rng(5615)
    t=np.linspace(0,1,counts[0])[None,:]
    branch=np.digitize(x[:,0]+rng.normal(0,2,len(counts)),[150,158,166,174])
    phi=np.asarray([-.8,.35,1.65,3.,4.4])[branch,None]
    lateral=np.asarray([-5,-3,1,5,8])[branch,None]
    emergence=ease(t/.35)*ease((y-347)/28)
    roll=(y-384)/16+phi
    v[:,:,0]+=emergence*(2.0*np.sin(roll)+lateral*ease((y-407)/45)+2.3*np.sin(roll*1.75)*t)
    lift=np.clip(envelope-z,-2,16)
    v[:,:,2]+=emergence*(.87*lift+2.5+4.2*np.cos(roll)+1.8*np.sin(t*8+phi))
    xyz=(v.reshape(-1,3)/scale)@basis.T+cam[:3,3]
    pts[:,:3]=(xyz-m[:3,3])@np.linalg.inv(m[:3,:3]).T
    geometry.assign(obj,pts,counts)
    for sp,b in zip(obj.data.splines,branch):
        radii=np.empty(len(sp.points),'f');sp.points.foreach_get('radius',radii)
        # Keep individual fine fibres visible within a group, with soft tips.
        sp.points.foreach_set('radius',radii*rng.uniform(.66,.98))
        sp.material_index=int(rng.choice(4,p=[.17,.34,.34,.15]))
    return dict(reference_volume=True,jaw_lock561=True,near_cheek560=True,fibres=len(counts),median_new_relief_px=float(np.median((emergence*lift)[emergence>.5])))
