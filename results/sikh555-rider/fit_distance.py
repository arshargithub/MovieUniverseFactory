"""Evaluate the measured panel on the saved native fitting form before dispatch."""
import numpy as np
from scipy.spatial import cKDTree

def panel_triangles(p):
    idx=np.arange(p.shape[0]*p.shape[1]).reshape(p.shape[:2])
    a,b,c,d=idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]
    return p.reshape(-1,3)[np.r_[np.stack([a,b,c],-1).reshape(-1,3),np.stack([a,c,d],-1).reshape(-1,3)]]

def form_hits(panel,fitting):
    A=panel_triangles(panel)
    B=np.asarray(fitting['vertices'])[np.array([(f[0],f[i],f[i+1]) for f in fitting['faces'] for i in range(1,len(f)-1)])]
    a=A.mean(1);b=B.mean(1)
    ar=np.linalg.norm(A-a[:,None,:],axis=2).max(1);br=np.linalg.norm(B-b[:,None,:],axis=2).max(1)
    ids=cKDTree(b).query_ball_point(a,ar+br.max());aa=np.repeat(np.arange(len(ids)),[len(v) for v in ids]);bb=np.concatenate(ids).astype(int)
    valid=np.linalg.norm(a[aa]-b[bb],axis=1)<=ar[aa]+br[bb]
    aa,bb=aa[valid],bb[valid];v,w=A[aa],B[bb]
    e=np.roll(v,1,axis=1)-v;f=np.roll(w,1,axis=1)-w
    axes=np.concatenate([np.cross(e[:,0],e[:,1])[:,None],np.cross(f[:,0],f[:,1])[:,None],np.cross(e[:,:,None],f[:,None,:]).reshape(-1,9,3)],1)
    va=np.einsum('nvk,nak->nva',v,axes);vb=np.einsum('nvk,nak->nva',w,axes)
    hits=~((va.max(1)<vb.min(1)-1e-10)|(vb.max(1)<va.min(1)-1e-10)).any(1)
    return np.unique((aa[hits]%770)//10)
