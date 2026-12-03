"""Place the shoulder courses by rigid horizontal sections, preserving the layer order."""
import numpy as np
from scipy.interpolate import CubicSpline,RegularGridInterpolator
from scipy.optimize import least_squares
from knife_fit import D
from freeze_utils import inputs
from fabric_proof import actual_crossings

def place():
    _,_,_,chart=inputs();x,z,y=chart
    dress=RegularGridInterpolator((z,x),np.asarray(y,float),bounds_error=False,fill_value=np.nan)
    p=np.load(D/'seated-knife-376.npz')['released'].astype(float)
    levels=np.array([-4.4,-3.75,-3.0,-2.30,-1.75,-1.30,-.98,-.64,-.33])
    h=p[:,:,2]
    B=CubicSpline(levels,np.eye(len(levels)),bc_type='clamped')(h)[:,:,:-2]
    B[h>-.70]=0
    X=p[:,:,0]+.57;Y=p[:,:,1]-np.interp(h,levels,[-1.2,-1.3,-1.25,-.95,-.65,-.36,-.15,.03,.08])
    w0=np.linalg.norm(np.diff(p,axis=0),axis=2);w1=np.linalg.norm(np.diff(p,axis=1),axis=2)
    def pose(k):
        theta=(B@k.reshape(-1,3)).transpose(2,0,1)
        a,dy,dx=theta
        q=p.copy()
        q[:,:,0]+=(np.cos(a)-1)*X-np.sin(a)*Y+dx
        q[:,:,1]+=np.sin(a)*X+(np.cos(a)-1)*Y+dy
        return q
    def gap(q):
        return np.nan_to_num(dress(q[...,[2,0]])-q[...,1],nan=2.)
    def residual(k):
        q=pose(k);g=gap(q);fc=(q[1:,1:]+q[1:,:-1]+q[:-1,1:]+q[:-1,:-1])/4
        valleys=np.stack([g[24:43,i:i+10].min(1) for i in [0,10,21]],1)
        return np.r_[np.minimum(0,g-.022).ravel()*30,np.minimum(0,gap(fc)-.022).ravel()*30,
            (valleys-.023).ravel()*6.,(np.linalg.norm(np.diff(q,axis=0),axis=2)-w0).ravel()*4.,
            (np.linalg.norm(np.diff(q,axis=1),axis=2)-w1).ravel()*5.,(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)-w1.sum(1))*18.,.35*k,.85*np.diff(k.reshape(-1,3),axis=0,n=2).ravel()]
    lim=np.tile([.60,.49,.16],B.shape[2]);res=least_squares(residual,lim*0,bounds=(-lim,lim),max_nfev=50,ftol=2e-6,diff_step=.0001)
    q=pose(res.x)
    for mix in [1.,.96,.90,.84,.76,.66,.55,.44]:
        q=pose(res.x*mix).astype('f')
        if not len(actual_crossings(q)[0]):break
    print('clear portion',mix,'gaps',np.percentile(gap(q)[24:43].min(1)*87.72,[0,50,100]),'width',np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72,[0,100]),'intersections',len(actual_crossings(q)[0]),flush=True)
    return q
if __name__=='__main__':np.save('/private/tmp/mf578-level.npy',place())
