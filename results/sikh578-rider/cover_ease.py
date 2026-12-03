"""Fan the 18 cm strip across the jaw before gathering it at the opposite ear."""
import numpy as np
from intercourse_fit import eased

def open_panel(q):
    out=q.astype(float).copy()
    for j in range(12,65):
        r=q[j].astype(float);c=r.mean(0);d=np.diff(r,axis=0)
        n=c[:2]/np.linalg.norm(c[:2]);t=np.array([-n[1],n[0]])
        radius=d[:,:2]@n;along=d[:,:2]@t
        a=np.arctan2(d[:,2],radius)
        a=np.where((radius<0)&(a<0),a+2*np.pi,a)
        open_amount=eased((j-12)/20.)*eased((65-j)/19.)
        u=(np.arange(len(d))+.5)/len(d)
        # Keep shallow bias creases low on the cheek; the top, visible margin
        # follows the established eyeline and the extra breadth falls on the jaw.
        open_amount*=.67+.14*np.sin(2*np.pi*u+.5)
        theta=a+(np.pi/2-a)*open_amount
        across=np.hypot(d[:,2],radius)
        ds=np.column_stack([(np.cos(theta)*across)[:,None]*n+along[:,None]*t,np.sin(theta)*across])
        profile=np.vstack([np.zeros(3),np.cumsum(ds,axis=0)])
        profile[:,:2]+=c[:2]-profile[:,:2].mean(0)+.095*np.mean(open_amount)*n
        profile[:,2]+=r[-1,2]-profile[-1,2]
        out[j]=profile
    return out.astype('f')
