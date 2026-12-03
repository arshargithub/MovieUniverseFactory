"""Fit radial clearance at cell interiors, with smooth corrections along the warp."""
import numpy as np
from scipy.optimize import minimize,LinearConstraint
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import maximum_filter1d,gaussian_filter1d

def clear(q,chart):
    skin=RegularGridInterpolator((chart['z'],chart['y']),chart['skin'],bounds_error=False,fill_value=np.nan)
    rr=np.arange(46,78);lower=np.zeros(len(rr))
    for i,j in enumerate(rr[:-1]):
        for t in [0.,.25,.5,.75,1.]:
            line=q[j]*(1.-t)+q[j+1]*t
            for u in [0.,.25,.5,.75,1.]:
                pts=line[:-1]*(1-u)+line[1:]*u
                h=skin(pts[:,[2,1]])
                good=np.isfinite(h)
                if good.any():
                    delta=max(0,np.max(h[good]-pts[good,0])+.039)
                    lower[i:i+2]=np.maximum(lower[i:i+2],delta)
    steps=np.arange(len(rr));D=np.diff(np.eye(len(rr)),axis=0);DD=np.diff(D,axis=0)
    A=np.eye(len(rr))+6.*D.T@D+75.*DD.T@DD
    solved=minimize(lambda x: x@A@x,lower,jac=lambda x:2*A@x,
        bounds=[(k,.45) for k in lower],method='SLSQP',options={'ftol':1.e-10,'maxiter':200})
    if not solved.success:raise ValueError(solved.message)
    new=q.copy();new[rr,:,0]+=solved.x[:,None]
    return new
