"""Fit the released panel in material coordinates with a sparse stretch/contact solve."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import least_squares
from cloth_support import Support


def fit(raw,base,chart, *, placement=None):
    n,m,_=raw.shape
    idx=np.arange(n*m).reshape(n,m)
    j,i=np.indices((n,m));t=j/(n-1);u=i/(m-1)
    warp=4.17/(n-1);weft=2.05/(m-1)
    def smooth(a):
        a=np.clip(a,0,1);return a*a*(3-2*a)
    seam=smooth((t-.19)/.22)
    goal=base*(1-seam[:,:,None])+raw*seam[:,:,None]
    flap=(1-smooth((u-.025)/.275))*smooth((t-.35)/.65)
    goal[:,:,0]+=.27*flap;goal[:,:,1]-=.22*flap;goal[:,:,2]+=.34*flap
    support=Support(chart)
    if placement is not None:
        goal=placement(base,raw,support)
    # Smoothly bridge the hard fittings. Displace broad plies before
    # solving; the optimization can then redistribute the available cloth.
    demand=np.maximum(0,goal[:,:,1]-support.ceiling(goal));demand[:16]=0
    envelope=demand.copy()
    for r,c in zip(*np.where(demand>.005)):
        envelope=np.maximum(envelope,demand[r,c]-.67*np.hypot((j-r)*warp,(i-c)*weft))
    goal[:,:,1]-=envelope
    # Hold the original sewn fan. It is intentionally authored at its
    # original tessellation and excluded from any new shoulder sculpt.
    locked=16;free=np.arange(3*n*m).reshape(n*m,3)[locked*m:].ravel()
    points=base.copy().reshape(-1,3)
    targets=goal.reshape(-1,3)
    if placement is not None:
        points[locked*m:]=targets[locked*m:]
    def pairs(a,b,x,w,mode):
        a=a.ravel();b=b.ravel()
        return a,b,np.broadcast_to(x,a.shape),np.broadcast_to(w,a.shape),np.broadcast_to(mode,a.shape)
    ls=[pairs(idx[:-1],idx[1:],warp,17,'eq'),pairs(idx[:,:-1],idx[:,1:],weft,24,'eq'),
        pairs(idx[16:,:-1],idx[16:,1:],weft*1.044,54,'max'),pairs(idx[16:,:-1],idx[16:,1:],weft*.956,54,'min'),
        pairs(idx[16:-2],idx[18:],warp*1.90,7,'min'),
        pairs(idx[16:,:-2],idx[16:,2:],weft*1.20,2.4,'min')]
    # Bound extreme shear without ironing out the existing textile folds.
    for a,b in [(idx[17:-1,:-1],idx[18:,1:]),(idx[17:-1,1:],idx[18:,:-1])]:
        diag=np.hypot(warp,weft)
        ls+=[pairs(a,b,diag*.81,4,'min'),pairs(a,b,diag*1.15,4,'max')]
    a,b,l,w,mode=[np.concatenate(q) for q in zip(*ls)]
    contact_samples=idx[16:].ravel()
    anchor=np.full((n,m,3),(.37,.25,.32));anchor[-2:]*=2.8;anchor[:,:,2]+=.22*flap;anchor=anchor.reshape(-1,3)
    if placement is not None:
        anchor=anchor*2.8
    nj=len(points)
    def solve_for(goal,iterations):
        def ev(x,deriv):
            points.ravel()[free]=x
            delta=points[b]-points[a];d=np.linalg.norm(delta,axis=1);err=(d-l)*w
            live=np.where(mode=='min',d<l,np.where(mode=='max',d>l,True))
            err[~live]=0
            y=points[contact_samples];deficit=np.maximum(0,y[:,1]-support.ceiling(y))
            contact=deficit*28
            if not deriv:
                return np.r_[err,((points-goal)*anchor).ravel(),contact]
            E=len(a);order=np.arange(E)
            g=delta*(w*live/np.maximum(d,1e-9))[:,None]
            ix=(np.arange(3)[None,:]+3*a[:,None]).ravel();ix2=(np.arange(3)[None,:]+3*b[:,None]).ravel()
            rows=np.repeat(order,3)
            r2=E+np.arange(nj*3);r3=E+nj*3+np.arange(len(y))
            # Local tangent of the measured collision skin.
            dy=np.ones(y.shape);dy[:,0]=0;dy[:,2]=0
            for dim in (0,2):
                q=np.zeros(3);q[dim]=.00025
                dy[:,dim]=np.clip(-(support.ceiling(y+q)-support.ceiling(y-q))/.0005,-3,3)
            dy*=((deficit>0)*28)[:,None]
            rr=np.r_[rows,rows,r2,np.repeat(r3,3)]
            cc=np.r_[ix,ix2,np.arange(3*nj),(3*contact_samples[:,None]+np.arange(3)).ravel()]
            vv=np.r_[-g.ravel(),g.ravel(),anchor.ravel(),dy.ravel()]
            return coo_matrix((vv,(rr,cc)),shape=(E+3*nj+len(y),3*nj)).tocsr()[:,free]
        sol=least_squares(lambda x:ev(x,False),points.ravel()[free].copy(),jac=lambda x:ev(x,True),method='trf',max_nfev=iterations,ftol=2e-5,gtol=1e-4,xtol=1e-5,tr_options={'maxiter':65})
        points.ravel()[free]=sol.x
    solve_for(targets,43)
    return points.reshape(n,m,3)
