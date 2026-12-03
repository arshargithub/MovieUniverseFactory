"""Replace stacked facial pleats with a broad cheek panel and one returned hem."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from source_route import D,smooth
from fabric_proof import actual_crossings
from open_cheek import evaluate,head_field
field,zs=head_field()
def place(q):
    out=q.copy()
    # Coordinates run from the lower selvage to the upper margin. Reversing
    # height twice gives an overlapping hem with separate material layers.
    rz=np.array([[0,.0],[.04,.12],[.10,.32],[.13,.47],[.103,.51],[.073,.47],
        [.040,.34],[.018,.30],[-.01,.33],[-.03,.53],[-.03,.78],[.012,1.00],[.045,1.12]])
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(rz,axis=0),axis=1))]
    trace=PchipInterpolator(d,rz,axis=0)(np.linspace(0,d[-1],31))
    u=(np.arange(30)+.5)/30.
    for j in range(16,61):
        r=q[j].astype(float);center=r.mean(0);rad=center[:2]/np.linalg.norm(center[:2]);tang=np.array([-rad[1],rad[0]])
        d0=np.diff(r,axis=0);dx=d0[:,:2]@rad;along=d0[:,:2]@tang
        a=np.arctan2(d0[:,2],dx);a=np.where((dx<0)&(a<0),a+2*np.pi,a)
        shape=trace.copy()
        shape[:,0]+=.04*np.sin(np.linspace(0,2*np.pi,31)+j*.095)
        section=np.diff(shape,axis=0);theta=np.unwrap(np.arctan2(section[:,1],section[:,0]))
        # Shortest local rotation relative to old fold. The two ear fans
        # remain fixed; middle courses carry the new fold all the way across.
        t=smooth((j-16)/12)*smooth((61-j)/13)
        ang=a+t*np.arctan2(np.sin(theta-a),np.cos(theta-a))
        length=np.hypot(dx,d0[:,2]);v=np.c_[(length*np.cos(ang))[:,None]*rad+along[:,None]*tang,length*np.sin(ang)]
        s=np.vstack([np.zeros(3),np.cumsum(v,axis=0)])
        s[:,:2]+=center[:2]-s[:,:2].mean(0);s[:,2]+=r[-1,2]-s[-1,2]
        gap=evaluate(s,field,zs)[0].max()
        s[:,:2]+=max(0,gap+.03)*rad
        out[j]=s
    return out
if __name__=='__main__':
    p=np.load(D/'turned-weft-388.npz')['covered'];r=place(p)
    print('crossings',len(actual_crossings(r)[0]),'whole yarns mm',np.round(np.linalg.norm(np.diff(r,axis=0),axis=2).sum(0)[::3]*87.72,1),'mid height',np.ptp(r[39,:,2])*87.72)
    np.savez_compressed(D/'bias-return-study.npz',covered=r)
