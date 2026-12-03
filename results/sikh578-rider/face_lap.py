"""Lay the folds down against the face using a continuous cylindrical transformation."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares
from face_wrap import D,head_field,evaluate,smooth
from fabric_proof import actual_crossings

def wrap():
    p=np.load(D/'seated-bias-375.npz')['covered'].astype('d')
    field,zs=head_field();r=np.linalg.norm(p[:,:,:2],axis=2);h=np.arctan2(p[:,:,0],-p[:,:,1])
    def radius(h,z):
        probe=np.stack([np.sin(h),-np.cos(h),z],axis=2)
        return (1+evaluate(probe.reshape(-1,3),field,zs)[0]).reshape(h.shape)
    excess=r-radius(h,p[:,:,2])
    # A monotone angular window fixes both tucked ends. The folded edges
    # move down and inward while the outer lip retains clearance at the nose.
    f=smooth((h+1.33)/.68)*smooth((1.58-h)/.65)
    z=p[:,:,2];ztop=np.interp(h,[-1.6,-1.,-.6,0.,.6,1,1.5],[-.38,-.26,-.02,.10,.19,.27,.38])
    widths=np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)
    knots=np.linspace(-1.55,1.58,8)
    def pose(par):
        scale=np.interp(h,knots,par[:8])
        lay=np.interp(h,knots,par[8:])
        z2=z+f*((scale-1)*(z-ztop)-lay*(excess-.055))
        r2=radius(h,z2)+excess*(1-f*.63)+f*.028
        return np.stack([r2*np.sin(h),-r2*np.cos(h),z2],axis=2)
    def residual(par):
        q=pose(par);width=np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)
        warp=np.linalg.norm(np.diff(q,axis=0),axis=2)
        original=np.linalg.norm(np.diff(p,axis=0),axis=2)
        return np.r_[8*(width-widths),3*(warp-original).ravel(),np.diff(par[:8]),np.diff(par[8:]),.35*(par[8:]-1)]
    res=least_squares(residual,np.r_[np.full(8,1.2),np.ones(8)],bounds=(np.r_[np.full(8,.9),np.full(8,.60)],np.r_[np.full(8,2.),np.full(8,1.5)]),max_nfev=30)
    q=pose(res.x)
    for part in [1.,.96,.9,.85,.79,.72,.65,.58,.5]:
        v=p+(q-p)*part
        if not len(actual_crossings(v.astype('f'))[0]):break
    print('amount',part,'width mm',np.percentile(np.linalg.norm(np.diff(v,axis=1),axis=2).sum(1)*87.72,[0,1,50,99,100]),'crossings',len(actual_crossings(v.astype('f'))[0]),flush=True)
    return v
if __name__=='__main__':np.save('/private/tmp/mf578-wrap.npy',wrap())
