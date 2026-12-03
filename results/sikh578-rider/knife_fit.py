"""Give the real lower hem an overfold with an upper and lower visible edge."""
from pathlib import Path
import numpy as np
from bias_pleat import smooth
from cloth_support import Support
from fabric_proof import actual_crossings
D=Path('results/sikh578-rider')

def lower_shape():
    from freeze_utils import inputs
    _,_,_,chart=inputs();support=Support(chart)
    seed=np.load(D/'seated-bias-375.npz')['released'].astype(float)
    n,m=seed.shape[:2];target=seed.copy()
    # Measured in a local chest plane. First the outside lip doubles
    # back, then a broad middle ply and a narrower trough fall below it.
    knots=np.array([[.33,-.30,.43],[.18,-.26,.37],[.025,-.21,.30],[-.023,-.15,.24],
                    [.022,-.074,.17],[.19,-.052,.07],[.38,-.065,-.02],
                    [.55,-.19,-.04],[.65,-.22,-.065],[.72,-.13,-.04],
                    [.74,-.060,.01],[.82,-.066,.04],[.95,-.14,.04],[1.12,-.18,-.04],[1.33,-.095,-.14]])
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(knots,axis=0),axis=1))]
    raw=np.column_stack([np.interp(np.linspace(0,d[-1],151),d,knots[:,i]) for i in range(3)])
    for j in range(26,n):
        t=j/(n-1);g=seed[j];zc=np.median(g[:,2]);yc=np.quantile(g[:,1],.56)
        # Once clear of the rounded front of the shoulder, gravity carries
        # the exterior folds down past the band. They do not tuck back under it.
        yc=min(yc,-1.31) if t>.73 else yc
        blend=smooth((t-.36)/.37);x0=-1.70+.14*(1-smooth((t-.41)/.52))
        def shape(size):
            q=raw.copy();q[:,0]=x0+size*q[:,0]
            q[:,2]=zc+(q[:,2]+.015)*(.37+.63*smooth((t-.34)/.60))
            backing=np.minimum(yc+.065,support.ceiling(q))
            q[:,1]=backing+q[:,1]
            return q
        lo,hi=.62,1.45
        for _ in range(16):
            mid=(lo+hi)*.5;q=shape(mid);ds=np.linalg.norm(np.diff(q,axis=0),axis=1)
            if ds.sum()>2.065:hi=mid
            else:lo=mid
        q=shape((lo+hi)*.5);ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
        profile=np.column_stack([np.interp(np.linspace(0,ds[-1],m),ds,q[:,i]) for i in range(3)])
        target[j]=g+blend*(profile-g)
    return seed,target

if __name__=='__main__':
 from freeze_utils import inputs
 from fit_textile import fit
 from movie_factory.adapters.blender.rider_fabric578 import subdivide
 sim,coarse,_,chart=inputs();seed,goal=lower_shape()
 print('target',len(actual_crossings(goal)[0]),flush=True)
 solved=fit(sim,subdivide(coarse,3),chart,placement=lambda *_:goal)
 # Upstream gather and high shoulder were already measured and sewn.
 # Use the new pattern only where the lower longitudinal fold develops.
 f=smooth((np.arange(len(seed))-34)/14)[:,None,None]
 solved=seed+f*(solved-seed)
 vals=actual_crossings(solved)
 print('candidate',len(vals[0]),vals[0][:20],flush=True)
 np.savez_compressed('/private/tmp/mf578-knife-study.npz',released=solved,guide=goal)
