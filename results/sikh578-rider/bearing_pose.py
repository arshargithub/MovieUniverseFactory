"""Seat the woven courses with rigid changes of orientation, conserving each weft exactly."""
from pathlib import Path
import numpy as np
from scipy.interpolate import RegularGridInterpolator, CubicSpline
from scipy.optimize import least_squares
from fabric_proof import actual_crossings
from freeze_utils import inputs
D=Path('results/sikh578-rider')

def fit_bearing():
    _,_,_,chart=inputs();x,z,y=chart
    dress=RegularGridInterpolator((z,x),np.asarray(y,float),bounds_error=False,fill_value=np.nan)
    seed=np.load(D/'seated-knife-376.npz')['released'].astype('d')
    n,m,_=seed.shape;stations=np.array([0,13,21,28,36,45,55,68,77])
    basis=CubicSpline(stations,np.eye(len(stations)),bc_type='clamped')(np.arange(n))[:,2:]
    basis[:14]=0
    c=seed.mean(1,keepdims=True);v=seed-c
    def pose(theta):
        a,b,dy,dz,dx=(basis@theta.reshape(-1,5)).T
        ca,sa=np.cos(a)[:,None],np.sin(a)[:,None]
        cb,sb=np.cos(b)[:,None],np.sin(b)[:,None]
        X=ca*v[:,:,0]-sa*v[:,:,1];Y=sa*v[:,:,0]+ca*v[:,:,1];Z=v[:,:,2]
        return c+np.stack((X+dx[:,None],cb*Y-sb*Z+dy[:,None],sb*Y+cb*Z+dz[:,None]),2)
    def gaps(q):
        s=dress(q[...,[2,0]])-q[...,1];return np.nan_to_num(s,nan=2.0)
    def residual(theta):
        q=pose(theta);g=gaps(q);center=(q[1:,1:]+q[:-1,1:]+q[1:,:-1]+q[:-1,:-1])/4
        contact=np.minimum(0,g-.013);face=np.minimum(0,gaps(center)-.013)
        edge=np.linalg.norm(q[1:]-q[:-1],axis=2)
        # At each shoulder course the actual fold valleys carry the cloth.
        contact_plies=np.stack([g[22:46,0:11].min(1),g[22:46,11:22].min(1),g[22:46,22:].min(1)],1)
        smooth=np.diff(theta.reshape(-1,5),n=2,axis=0)
        return np.r_[60*contact.ravel(),50*face.ravel(),(3.6*(contact_plies-.016)).ravel(),
                     (16*(edge-np.linalg.norm(seed[1:]-seed[:-1],axis=2))).ravel(),1.6*smooth.ravel(),
                     .2*theta,(.35*(q[57:].mean(1)-seed[57:].mean(1))).ravel()]
    bounds=np.tile([.55,.45,.47,.28,.18],len(stations)-2)
    sol=least_squares(residual,np.zeros(len(bounds)),bounds=(-bounds,bounds),max_nfev=55,ftol=1e-5,xtol=1e-5,gtol=1e-5)
    q=pose(sol.x)
    # Arc rotations can exchange the order of existing plies. Test the
    # evaluated triangulation at the precision passed into Blender.
    for amount in (1.,.96,.90,.84,.78,.70,.62,.52,.44):
        q=pose(sol.x*amount).astype('f')
        hits=len(actual_crossings(q)[0])
        if hits==0:break
    print('portion',amount,'hits',hits,'shoulder valley gap mm',np.round(gaps(q)[22:46].min(1)*87.72,1),
          'actual width mm',np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72,[0,100]),flush=True)
    return q
if __name__=='__main__':np.save('/private/tmp/mf578-bearing.npy',fit_bearing())
