import numpy as np
from scipy.spatial import cKDTree

def crossings(p):
    v=p.reshape(-1,3);ids=np.arange(len(v)).reshape(p.shape[:2])
    a,b,c,d=ids[:-1,:-1],ids[1:,:-1],ids[1:,1:],ids[:-1,1:]
    tri=np.concatenate([np.stack([a,b,c],-1).reshape(-1,3),np.stack([a,c,d],-1).reshape(-1,3)])
    pts=v[tri];mid=pts.mean(1);radius=np.linalg.norm(pts-mid[:,None,:],axis=2).max(1)
    aa,bb=cKDTree(mid).query_pairs(2*max(radius),output_type='ndarray').T
    ok=(np.linalg.norm(mid[aa]-mid[bb],axis=1)<=radius[aa]+radius[bb])&~(tri[aa,:,None]==tri[bb,None,:]).any((1,2))
    aa,bb=aa[ok],bb[ok];A,B=pts[aa],pts[bb];ea=np.roll(A,1,axis=1)-A;eb=np.roll(B,1,axis=1)-B
    axes=np.concatenate([np.cross(ea[:,0],ea[:,1])[:,None],np.cross(eb[:,0],eb[:,1])[:,None],np.cross(ea[:,:,None],eb[:,None,:]).reshape(len(aa),9,3)],1)
    va=np.einsum('nvk,nak->nva',A,axes);vb=np.einsum('nvk,nak->nva',B,axes)
    overlap=~((va.max(1)<vb.min(1)-1e-10)|(vb.max(1)<va.min(1)-1e-10)).any(1)
    return (aa[overlap]%770)//10,(bb[overlap]%770)//10
if __name__=='__main__':
    from pathlib import Path
    import json,sys
    for f in sys.argv[1:]:
        p=np.array(json.loads(Path(f).read_text())['cloth_controls']['Uncovered']).reshape(78,11,3)
        a,b=crossings(p);print(len(a),np.unique(np.r_[a,b],return_counts=True))
