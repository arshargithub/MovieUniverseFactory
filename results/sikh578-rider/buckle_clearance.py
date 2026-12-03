"""Check yarn triangles against every triangle in the five posed costume surfaces."""
import numpy as np
from scipy.spatial import cKDTree
from source_route import D,S,smooth
from movie_factory.adapters.blender.rider_fabric578 import layout
from fabric_proof import actual_crossings
geo=np.load(S/'mounted-fitting-surfaces.npz')
obstacles=[geo['v'+str(i)][geo['f'+str(i)]].astype('d') for i in range(5)]
def contact(q,b):
    vertices,faces=layout(q)
    tri=np.asarray([(f[0],f[i],f[i+1]) for f in faces for i in range(1,len(f)-1)])
    a=vertices[tri].astype('d')
    a0,a1=a.min(1),a.max(1);b0,b1=b.min(1),b.max(1)
    ac=(a0+a1)/2;ar=np.linalg.norm(a1-ac,axis=1)
    bc=(b0+b1)/2;br=np.linalg.norm(b1-bc,axis=1)
    lists=cKDTree(ac).query_ball_point(bc,br+ar.max())
    bi=np.repeat(np.arange(len(b)),[len(v) for v in lists]);ai=np.concatenate(lists).astype(int)
    keep=((a0[ai]<=b1[bi])&(a1[ai]>=b0[bi])).all(1)
    ai,bi=ai[keep],bi[keep];a,b=a[ai],b[bi]
    ea=np.roll(a,1,axis=1)-a;eb=np.roll(b,1,axis=1)-b
    na=np.cross(ea[:,0],ea[:,1]);nb=np.cross(eb[:,0],eb[:,1])
    axes=np.concatenate([na[:,None],nb[:,None],np.cross(ea,na[:,None]),np.cross(eb,nb[:,None]),np.cross(ea[:,:,None],eb[:,None,:]).reshape(len(ai),9,3)],1)
    va=np.einsum('nvk,nak->nva',a,axes);vb=np.einsum('nvk,nak->nva',b,axes)
    valid=~((va.max(1)<vb.min(1)-1e-12)|(vb.max(1)<va.min(1)-1e-12)).any(1)
    idx=tri[ai[valid]];rows=np.where(idx<187,idx//11,17+(idx-187)//31)
    return np.unique(rows)
def fix(q):
    q=q.copy()
    for s in range(18):
        rows=contact(q,obstacles[3])
        if not len(rows):break
        j=np.arange(len(q));distance=np.min(abs(j[:,None]-rows[None,:]),axis=1)
        q[:,:,1]-=.014*np.exp(-.14*distance**2)[:,None]
    return q
if __name__=='__main__':
    q=np.load(D/'seated-fall.npz')['released'];r=fix(q)
    print('prior',contact(q,obstacles[3]),'after',[list(contact(r,b)) for b in obstacles])
    print('self',len(actual_crossings(r)[0]),flush=True);np.savez_compressed(D/'corrected-bearing.npz',released=r)
