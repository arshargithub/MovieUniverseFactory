"""Compare actual yarn paths in a common rectangular cut across the two wearing states."""
from source_route import D,S,smooth
from fabric_proof import actual_crossings
from scipy import sparse
from scipy.sparse.linalg import factorized
import numpy as np

def fair_panel(q,smoothing):
    n,m,_=q.shape
    # Fair the long yarns through the gathers. The rim entry, the terminal
    # inside the turban and the central mask remain under local control.
    lo,hi=9,67
    d2=np.diff(np.eye(n),n=2,axis=0)
    keep=np.ones(n);keep[lo:hi]=.25;keep[30:48]=2.5
    H=np.diag(keep)+smoothing*d2.T@d2
    q=q.copy().astype('d')
    work=np.column_stack([np.unwrap(np.arctan2(q[:,:,0],-q[:,:,1]),axis=0),np.hypot(q[:,:,0],q[:,:,1]),q[:,:,2]])
    fixed=np.r_[0:lo,hi:n];rhs=keep[:,None]*work-H[:,fixed]@work[fixed]
    work[lo:hi]=np.linalg.solve(H[lo:hi,lo:hi],rhs[lo:hi])
    angle,radius,z=np.split(work,3,axis=1)
    out=np.stack([radius*np.sin(angle),-radius*np.cos(angle),z],axis=-1)
    out[:lo]=q[:lo];out[hi:]=q[hi:]
    return out

def stats(a):
    ds=np.linalg.norm(np.diff(a,axis=0),axis=2).sum(0)*87.72
    w=np.linalg.norm(np.diff(a,axis=1),axis=2).sum(1)*87.72
    return [round(x,1) for x in [ds.min(),ds.max(),w.min(),w.max()]]
if __name__=='__main__':
    q=np.load(D/'returned-cheek.npz')['covered']
    for s in (2.,12.,50.,150.,450.,1000.):
        v=fair_panel(q,s)
        print(s,stats(v),'self',len(actual_crossings(v)[0]),flush=True)
