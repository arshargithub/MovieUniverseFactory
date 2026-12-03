"""Carry each material edge through the intermediate cheek fan in a consistent direction."""
from bias_return import *
from scipy.ndimage import gaussian_filter1d
from source_route import hits

def face(q,sigma,weight,offset):
    target=place(q);out=q.copy()
    jx=np.arange(len(q))
    # Bind the quiet top border on a continuous line from ear to ear.
    # An angular section may compact vertically at the ear without the
    # long bottom edge doubling back in the direction of travel.
    center=q.mean(1);bearing=np.unwrap(np.arctan2(center[:,0],-center[:,1]))
    reference=target[39];base=q[39]
    d=np.diff(reference,axis=0);rad=center[39,:2]/np.linalg.norm(center[39,:2])
    tr=np.arctan2(d[:,2],d[:,:2]@rad)
    fold=np.unwrap(tr)
    fold=fold+2*np.pi*round((1.55-fold.mean())/(2*np.pi))
    t=smooth((jx-14)/16)*smooth((62-jx)/16)
    for j in range(14,63):
        line=q[j];c=center[j];rad=c[:2]/np.linalg.norm(c[:2]);tang=np.array([-rad[1],rad[0]])
        d=np.diff(line,axis=0);dr=d[:,:2]@rad;along=d[:,:2]@tang
        ang=np.arctan2(d[:,2],dr);ang=np.where((dr<0)&(ang<0),ang+2*np.pi,ang)
        # Average the original zigzags into a single bias return. This
        # homotopy passes through the vertically unfurled section.
        theta=(1-t[j])*ang+t[j]*fold
        theta=theta+sigma*np.sin(np.linspace(0,2*np.pi,30)+j*.055)*t[j]*(1-t[j])
        along=along*(1-weight*t[j])
        side=np.sqrt(np.maximum(0,np.sum(d*d,axis=1)-along*along))
        delta=np.c_[(side*np.cos(theta))[:,None]*rad+along[:,None]*tang,side*np.sin(theta)]
        arr=np.vstack([np.zeros(3),np.cumsum(delta,axis=0)])
        arr[:,:2]+=c[:2]-arr[:,:2].mean(0)
        arr[:,2]+=line[-1,2]-arr[-1,2]+offset*t[j]*(1-t[j])
        gap=evaluate(arr,field,zs)[0].max();arr[:,:2]+=max(0,gap+.024)*rad
        out[j]=arr
    return out
if __name__=='__main__':
    q=np.load(D/'turned-weft-388.npz')['covered']
    for s in [0.,.28,-.28,.6,-.55]:
        r=face(q,s,.95,.44)
        cross=len(actual_crossings(r)[0]);print(s,cross,np.round(np.linalg.norm(np.diff(r,axis=0),axis=2).sum(0)[::5]*87.72,1),flush=True)
        if not cross:np.savez_compressed(D/'returned-cheek.npz',covered=r);break
