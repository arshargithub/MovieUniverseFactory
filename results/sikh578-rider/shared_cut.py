"""Fit both posed cotton surfaces to the same rectangular metric and retain measured failures."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import minimize
from scipy.ndimage import gaussian_filter1d
from fabric_proof import actual_crossings
from buckle_clearance import D, contact,obstacles
from common_width_dressing import bank
from returned_hem_corner import corner

def resample(q):
    q=q.copy()
    for j in range(17,len(q)):
        arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q[j],axis=0),axis=1))]
        q[j]=np.stack([np.interp(np.linspace(0,arc[-1],len(arc)),arc,v) for v in q[j].T],axis=1)
    return q

def fit(src,wrapped,amplitude=.16):
    n,m=src.shape[:2];ids=np.arange(n*m).reshape(n,m)
    edges=[];flatlen=[];weights=[]
    def constraint(a,b,length,w):
        edges.append(np.c_[a.ravel(),b.ravel()]);flatlen.extend([length]*a.size);weights.extend([w]*a.size)
    # Keep straight-grain yarn length; the diagonal keeps the weave from
    # simply shearing to make two incompatible surfaces appear to agree.
    warp=4.95/(n-1);weft=2.055/(m-1)
    constraint(ids[:-1],ids[1:],warp,1.5);constraint(ids[:,:-1],ids[:,1:],weft,2.0)
    for a,b in [(ids[:-1,:-1],ids[1:,1:]),(ids[1:,:-1],ids[:-1,1:])]:constraint(a,b,np.hypot(warp,weft),.21)
    edges=np.concatenate(edges);a,b=edges.T;ell=np.array(flatlen);weight=np.array(weights)
    jj,ii=np.indices((n,m));pin=(jj<17)|((jj>=72)&(ii>=23) if wrapped else False)
    movable=np.flatnonzero(~pin.ravel());rest=src.reshape(-1,3);gain=.040
    def function(v):
        p=rest.copy();p[movable]+=v.reshape(-1,3)
        delta=p[a]-p[b];length=np.linalg.norm(delta,axis=1);err=length-ell
        f=.5*np.sum(weight*err*err)+.5*gain*(v@v)
        force=weight[:,None]*err[:,None]*delta/np.maximum(1e-9,length[:,None])
        g=np.stack([np.bincount(a,weights=w,minlength=len(p))-np.bincount(b,weights=w,minlength=len(p)) for w in force.T],axis=1)
        return f,g[movable].ravel()+gain*v
    v=np.zeros(3*len(movable))
    sol=minimize(function,v,method='L-BFGS-B',jac=True,bounds=[(-amplitude,amplitude)]*len(v),options={'maxiter':145,'ftol':1e-9,'gtol':1e-6,'maxcor':5})
    q=rest.copy();q[movable]+=sol.x.reshape(-1,3)
    return q.reshape(src.shape)

if __name__=='__main__':
    ev=json.loads(next(Path('.runtime/factory-native').glob('*c399-mounted578-dress/patch-evidence.json')).read_text())
    for mode in ('released','covered'):
        base=np.array(ev['native_render_paths'][mode])
        start=corner(base,95,66,.42) if mode=='released' else base.copy()
        relaxed=fit(start,mode=='covered')
        for w in (1,.8,.6,.4,.2):
            q=base+w*(relaxed-base)
            if mode=='released':q,off=bank(q)
            cross=len(actual_crossings(q)[0]);width=np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72
            print(mode,w,cross,np.round(np.percentile(width,[0,50,100])),flush=True)
            if not cross:
                np.savez_compressed(D/('shared-cut-'+mode+'.npz'),**{mode:q.astype('f')});break
