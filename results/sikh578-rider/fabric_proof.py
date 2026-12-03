import numpy as np
from scipy.spatial import cKDTree
from movie_factory.adapters.blender.rider_fabric578 import layout

def actual_crossings(p):
    v,faces=layout(p)
    tri=np.array([tuple((f[0],f[i],f[i+1])) for f in faces for i in range(1,len(f)-1)])
    pts=v[tri].astype(float);mid=pts.mean(1);radius=np.linalg.norm(pts-mid[:,None,:],axis=2).max(1)
    aa,bb=cKDTree(mid).query_pairs(2*max(radius),output_type='ndarray').T
    ok=(np.linalg.norm(mid[aa]-mid[bb],axis=1)<=radius[aa]+radius[bb])&~(tri[aa,:,None]==tri[bb,None,:]).any((1,2))
    aa,bb=aa[ok],bb[ok];A,B=pts[aa],pts[bb];ea=np.roll(A,1,axis=1)-A;eb=np.roll(B,1,axis=1)-B
    na=np.cross(ea[:,0],ea[:,1]);nb=np.cross(eb[:,0],eb[:,1])
    # Edge normals in the triangle plane distinguish disjoint coplanar leaves.
    axes=np.concatenate([na[:,None],nb[:,None],np.cross(ea,na[:,None]),np.cross(eb,nb[:,None]),np.cross(ea[:,:,None],eb[:,None,:]).reshape(len(aa),9,3)],1)
    axes/=np.maximum(np.linalg.norm(axes,axis=2,keepdims=True),1.e-30)
    va=np.einsum('nvk,nak->nva',A,axes);vb=np.einsum('nvk,nak->nva',B,axes)
    overlap=~((va.max(1)<vb.min(1)-1e-10)|(vb.max(1)<va.min(1)-1e-10)).any(1)
    return aa[overlap],bb[overlap]
