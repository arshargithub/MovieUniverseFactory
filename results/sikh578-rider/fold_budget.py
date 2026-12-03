"""Determine the widthwise feasible interval between actual head and outer turn."""
from pathlib import Path
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.optimize import minimize,Bounds

D=Path(__file__).resolve().parent
def bound_fit(q,chart):
    base=q.astype(float).copy()
    def field(k):
        return RegularGridInterpolator((chart['z'],chart['y']),chart[k],bounds_error=False,fill_value=np.nan)
    skin,crown=field('skin'),field('crown')
    n=len(q);samples=[];portal=[]
    for j in range(51,n):
        for t in ([0.,.25,.5,.75] if j<n-1 else [0.]):
            ln=q[j]*(1.-t)+q[min(j+1,n-1)]*t
            row=np.concatenate([ln[:-1]*(1-u)+ln[1:]*u for u in (0.,.25,.5,.75,1.)])
            x,y,z=row.T;loc=row[:,[2,1]];h=skin(loc);c=crown(loc)
            valid=np.isfinite(h)
            if not valid.any():continue
            jac=np.zeros(n);jac[j]+=1-t;jac[min(j+1,n-1)]+=t
            samples.append((jac,np.max(h[valid]-x[valid])+.014))
            # Reserve the test's actual shell & fabric thickness at both surfaces.
            flag=(y>=-.102-1.55*(z-.49))&np.isfinite(c)
            if flag.any():portal.append((jac,np.min(c[flag]-x[flag])-.022))
    lo=np.array([v[1] for v in samples]);A=np.array([v[0] for v in samples])
    hi=np.array([v[1] for v in portal]);B=np.array([v[0] for v in portal])
    def smooth(v):
        v=np.clip(v,0,1);return v*v*(3.-2*v)
    # A small offset in height remains above the same ear and within reach.
    # Layer clearance, where positive, is carried by the outer cloth only.
    K=np.eye(n)+12*np.diff(np.eye(n),axis=0).T@np.diff(np.eye(n),axis=0)
    def fun(z):
        v=z[:n];return v@K@v+220*z[-1]**2
    def grad(z):
        return np.r_[2*K@z[:n],440*z[-1]]
    from scipy.optimize import LinearConstraint
    M=np.r_[np.c_[A,np.zeros(len(A))],np.c_[-B,np.ones(len(B))]]
    result=minimize(fun,np.zeros(n+1),jac=grad,bounds=Bounds(np.r_[np.zeros(46),np.full(n-46,-.35),0],np.r_[np.zeros(46),np.full(n-46,.35),.18]),constraints=[LinearConstraint(M,np.r_[lo,-hi],np.inf)],method='SLSQP',options={'maxiter':250,'ftol':1e-10})
    if not result.success:raise ValueError(result.message)
    base[:,:,0]+=result.x[:n,None]
    return base.astype('f'),float(result.x[-1])*87.72
if __name__=='__main__':
    from fabric_proof import actual_crossings
    c=np.load(D/'temple-section-381.npz');q=np.load(D/'seam-fold-383.npz')['covered']
    # Higher paths can give more room but run closer to the temple instead
    # of the designated ear. Prefer the smallest change that fits the end.
    for z in (0.,.04,.08,.12):
        p=q.copy();t=np.clip((np.arange(len(q))-63)/12,0,1);p[:,:,2]+=z*(t*t*(3-2*t))[:,None]
        p,relief=bound_fit(p,c)
        print(round(z*87.72,1),'mm rise; exterior relief',round(relief,2),'mm; crossings',len(actual_crossings(p)[0]),flush=True)
        if relief<.6 and not len(actual_crossings(p)[0]):break
    np.savez_compressed(D/'two-sided-fit-384.npz',covered=p,relief_mm=relief)
