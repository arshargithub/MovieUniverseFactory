"""Rotate woven yarns through the transition into the returned shoulder leaf."""
from layered_selvage import fit, D, np, smooth, actual_crossings
from scipy.spatial.transform import Rotation
def gather(base,target):
    p=target.copy()
    for j in range(20,55):
        v=np.diff(target[j],axis=0);d=np.linalg.norm(v,axis=1)
        length=np.linalg.norm(np.diff(base[j],axis=0),axis=1)
        # Preserve widths at the approach to the bend. Lay the upper edge
        # in a level course while the cross-section turns back on itself.
        v=v/np.maximum(1e-9,d[:,None])*length[:,None]
        c=np.vstack([np.zeros(3),np.cumsum(v,axis=0)])
        p[j]=target[j].mean(0)+c-c.mean(0)
    return p
if __name__=='__main__':
    base=np.load(D/'corrected-bearing.npz')['released']
    q=gather(base,fit(base)); print('self',len(actual_crossings(q)[0]))
    from movie_factory.adapters.blender.rider_fabric578 import layout
    v,ff=layout(q);tri=np.array([tuple((f[0],f[i],f[i+1])) for f in ff for i in range(1,len(f)-1)])
    aa,bb=actual_crossings(q)
    print('crossing rows',np.unique((tri[aa].min(1)-187)//31+17),'cols',np.unique((tri[aa].min(1)-187)%31))
    np.savez_compressed(D/'turned-leaf-study.npz',released=q)
