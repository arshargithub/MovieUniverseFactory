"""Test the folded start against both surfaces at the actual exposed hem."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize,LinearConstraint,Bounds
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import distance_transform_edt
from intercourse_fit import D,eased
from fabric_proof import actual_crossings
src=Path('.runtime/factory-native/sikh552-rider-face-turban-c386-mounted578-dress')
chart=np.load(src/'sewn-ear-pocket.npz')
def fill(k):
    x=chart[k];inds=distance_transform_edt(~np.isfinite(x),return_distances=False,return_indices=True)
    return RegularGridInterpolator((chart['z'],chart['y']),x[tuple(inds)],bounds_error=False,fill_value=None)
skin=fill('skin');crown=fill('crown')
def route(q):
    n=24;m=np.eye(n);D1=np.diff(m,axis=0);D2=np.diff(D1,axis=0)
    K=m+12*D1.T@D1+90*D2.T@D2
    L=[];lim=[]
    for j in range(n-1):
        for t in [0.,.20,.40,.60,.80,1.]:
            ln=q[j]*(1-t)+q[j+1]*t
            pts=np.concatenate([ln[:-1]*(1-u)+ln[1:]*u for u in [0.,.25,.5,.75,1.]])
            x,y,z=pts.T;coord=pts[:,[2,1]]
            inside=(z>=np.interp(y,chart['y'],chart['hem'])-.020)
            jac=m[j]*(1-t)+m[j+1]*t
            if np.any(inside):L.append(jac);lim.append(np.max(crown(coord)[inside]-x[inside])+.024)
            if j<17:L.append(-jac);lim.append(np.max(x-skin(coord))+.018)
    a=np.asarray(L)
    C=np.c_[a,np.ones(len(a))]
    def fun(v):return v[:n]@K@v[:n]+500*v[-1]**2
    def grad(v):return np.r_[2*K@v[:n],1000*v[-1]]
    lo=np.r_[[0.],np.full(n-2,-.45),0.,0.];hi=np.r_[[0.],np.full(n-2,.45),0.,.4]
    s=minimize(fun,np.r_[np.zeros(n),.02],jac=grad,bounds=Bounds(lo,hi),
        constraints=[LinearConstraint(C,lim,np.inf)],method='SLSQP',options={'maxiter':300,'ftol':1.e-10})
    if not s.success:raise ValueError(s.message)
    p=q.copy();p[:n,:,0]+=s.x[:n,None]
    return p,float(s.x[-1])*87.72
if __name__=='__main__':
    r=json.loads((src/'patch-evidence.json').read_text())
    out={}
    for name in ['covered','released']:
        q=np.array(r['native_render_paths'][name],dtype='f')
        for depth in [0,.04,.09,.14,.22]:
            alt=q.copy();j=np.arange(len(q));w=eased(j/4)*eased((21-j)/10)
            alt[:,:,2]-=depth*w[:,None]
            trial,slack=route(alt)
            c=len(actual_crossings(trial)[0]);print(name,depth,'mm unmet',round(slack,2),'crossings',c,flush=True)
            if slack<.5 and not c:break
        out[name]=trial
    np.savez_compressed(D/'underhem-study.npz',**out)
