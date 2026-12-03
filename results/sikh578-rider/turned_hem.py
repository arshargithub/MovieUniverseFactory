"""Trace the short front leaf and the deeper, continuous back layer of the reference hem."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.ndimage import gaussian_filter1d
from source_route import D,smooth
from bearing_on_coat import ray_gaps
from fabric_proof import actual_crossings

def leaf():
    base=np.load(D/'corrected-bearing.npz')['released'].astype(float)
    p=base.copy()
    u=np.linspace(0,1,31);fine=np.linspace(0,1,601)
    stations=[0,.18,.29,.35,.46,.57,.69,.80,.90,1.]
    x=PchipInterpolator(stations,[-.08,-.39,-.52,-.54,-.38,-.18,.08,.27,.42,.59])(fine)
    ridges=PchipInterpolator(stations,[-.11,-.16,-.14,-.075,-.01,-.085,-.015,-.105,-.025,-.065])(fine)
    bottom=PchipInterpolator(stations,[.38,.33,.29,.26,.13,.06,.00,.13,.08,-.03])(fine)
    for j in range(19,78):
        a=smooth((j-19)/31)
        low=smooth((j-32)/42)
        width=.84+.20*low
        def profile(s):
            # Front selvage comes back over the underlying breadth. A soft rolled
            # corner joins the two surfaces. Their hems fall at different heights.
            xx=x*width
            yy=ridges*s
            zz=bottom*low + .05*low*np.sin(fine*9+.2)
            q=np.stack((xx,yy,zz),1)
            ar=np.r_[0.,np.linalg.norm(np.diff(q,axis=0),axis=1).cumsum()]
            return np.stack([np.interp(u*ar[-1],ar,axis) for axis in q.T],1)
        row=profile(brentq(lambda v:np.linalg.norm(np.diff(profile(v),axis=0),axis=1).sum()-2.055,.01,6.))
        row-=row.mean(0)
        row+=base[j].mean(0)
        # The photograph opens gradually below the shoulder and has a
        # nearly level, layered hem; the older form ended in a single point.
        row[:,2]-=.32*low
        p[j]=(1-a)*p[j]+a*row
    # Re-seat the new fold by measuring the actual clothing triangles.
    gap,dirs=ray_gaps(p)
    j=np.arange(len(p));offset=np.maximum(0,gap-.022)*smooth((j-19)/9)
    offset=np.min(offset[:,None]+.031*abs(j[:,None]-j),axis=0)
    p[:,:,1:]+=offset[:,None,None]*dirs[:,None]
    return p.astype('f')

if __name__=='__main__':
    out=leaf();hits=actual_crossings(out)[0]
    print(len(hits),'crossings',np.round(np.percentile(np.linalg.norm(np.diff(out,axis=1),axis=2).sum(1)*87.72,[0,10,50,100]),1),'weft mm',np.round(np.linalg.norm(np.diff(out,axis=0),axis=2).sum(0)[::5]*87.72,1),'warp mm')
    np.savez_compressed(D/'turned-lower-selvage.npz',released=out)
