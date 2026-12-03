"""Shape a hanging breadth of cotton in the plane normal to its direction of fall."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.ndimage import gaussian_filter1d
from fabric_proof import actual_crossings
from cloth_support import Support
from source_route import S,D,smooth

def pattern(source):
    n,m=source.shape[:2]
    p=source.copy()
    center=gaussian_filter1d(p.mean(1),3,axis=0,mode='nearest')
    xwidth=np.ptp(p[:,:,0],axis=1)
    j=np.arange(n)
    # Gathered cloth around the neck opens over the sloping shoulder.
    # Turn the parallel folds with the shoulder, then let the leftmost
    # leaves ride higher while the inner selvage falls toward the chest.
    section=np.linspace(0,1,401)
    u=np.linspace(0,1,m)
    for k in range(17,n):
        t=k/(n-1)
        weight=smooth((k-17)/21)
        width=(1-smooth((k-17)/16))*xwidth[k]+smooth((k-17)/16)*(1.10+.10*smooth((k-41)/23))
        slope=np.gradient(center,axis=0)[k,1:]
        normal=np.array([slope[1],-slope[0]])/np.linalg.norm(slope)
        side=(section-.5)*width
        # Four distinct hangs. One outer fold is broader and rolls inward;
        # their ridges grow and wander without being phase locked.
        crests=np.zeros_like(section)
        for a,h,w,tilt in ((.085,.82,.047,.03),(.31,1.,.078,-.065),(.57,.70,.058,.075),(.83,.90,.092,-.02)):
            pos=a+tilt*(t-.65)+.014*np.sin(8*t+a*8)
            crests+=h*np.exp(-((section-pos)/w)**2)
        stagger=smooth((k-34)/40)*(.33*np.cos(2*np.pi*section+.1)+.12*np.sin(4*np.pi*section)-.25*section)
        def cut(depth):
            coords=np.c_[side,crests*depth*normal[0],crests*depth*normal[1]+stagger]
            lengths=np.r_[0,np.cumsum(np.linalg.norm(np.diff(coords,axis=0),axis=1))]
            return np.stack([np.interp(lengths[-1]*u,lengths,v) for v in coords.T],axis=-1)
        depth=brentq(lambda x:np.linalg.norm(np.diff(cut(x),axis=0),axis=1).sum()-2.055,0,1)
        row=cut(depth)
        row[:,0]+=center[k,0]-.04
        row[:,1:]+=center[k,1:]-.030*normal
        p[k]=p[k]*(1-weight)+row*weight
    return p
if __name__=='__main__':
    base=np.load(D/'turned-weft-388.npz')['released']
    q=pattern(base)
    chart=json.loads((S/'contact-chart.json').read_text());floor=Support([chart['x'],chart['z'],chart['y']])
    # Transitively envelope the projected strength, so a buckle cannot
    # pull one ply out as a hard horizontal ridge.
    floor.project(q)
    from freeze_utils import inputs
    from fit_textile import fit
    _,_,_,chart=inputs()
    fitted=fit(base,base,chart,placement=lambda *_:q)
    for n,v in [('new',q),('settled',fitted)]:
        hits=actual_crossings(v);print(n,len(hits[0]),np.percentile(np.linalg.norm(np.diff(v,axis=1),axis=2).sum(1)*87.72,[0,1,50,99,100]),flush=True)
    np.savez_compressed(D/'vertical-fall-study.npz',released=fitted,construction=q)
