"""Fold the visible tail down the jacket on one continuous measured front surface."""
import json
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import gaussian_filter, distance_transform_edt, minimum_filter
from dressed_sections import np, D, smooth,brentq
from buckle_clearance import S, contact,obstacles
from common_width_dressing import bank
from fabric_proof import actual_crossings
data=json.loads((S/'contact-chart.json').read_text())
depth=np.asarray(data['y'],float);missing=~np.isfinite(depth);index=distance_transform_edt(missing,return_distances=False,return_indices=True);depth=depth[tuple(index)]
# Bridge a narrow buckle instead of following its hollow interior.
depth=gaussian_filter(minimum_filter(depth,(3,3)),1)
surface=RegularGridInterpolator((data['z'],data['x']),depth,bounds_error=False,fill_value=None)

def vertical(seed):
    q=seed.copy();uu=np.linspace(0,1,151);v=np.linspace(0,1,31)
    for j in range(18,len(q)):
        t=(j-18)/59
        span=np.interp(t,[0,.21,.42,.78,1],[.64,.70,.87,1.16,1.24])
        center=np.interp(t,[0,.33,.60,1],[-1.06,-1.31,-1.40,-1.38])
        z0=-1.00-2.93*t
        z=z0+.11*(1-uu)-.26*smooth((t-.55)/.45)*np.exp(-((uu-.68)/.155)**2)+.12*smooth((t-.55)/.45)*np.cos(2.4*np.pi*uu)
        phase=4.2*np.pi*uu+.29*np.sin(3*t)+.37
        def sect(amp):
            x=center+span*(uu-.5)+amp*(np.sin(phase)+.2*np.sin(phase*2+.45))
            y=surface(np.c_[z,x])-.045-.25*uu
            p=np.c_[x,y,z]
            length=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
            return np.stack([np.interp(v*length[-1],length,d) for d in p.T],axis=1)
        def error(a):return np.linalg.norm(np.diff(sect(a),axis=0),axis=1).sum()-2.055
        amp=brentq(error,0,.62) if error(0)<0 else .02
        end=sect(amp)
        # Keep the material selvages in their actual order at the seam.
        if seed[-1,0,0]>seed[-1,-1,0]:end=end[::-1]
        weight=smooth((j-18)/17)
        q[j]+=weight*(end-q[j])
    return q

if __name__=='__main__':
    base=np.load(D/'bent-corner-supported-fall.npz')['released']
    q=vertical(base);p,off=bank(q);print('hits',len(actual_crossings(p)[0]),[len(contact(p,o)) for o in obstacles])
    np.savez_compressed(D/'vertical-pleated-tail.npz',released=p.astype('f'))
