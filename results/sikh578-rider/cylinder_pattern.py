"""Develop the face panel around the measured silhouette before fitting the end gathers."""
import numpy as np
from scipy.ndimage import gaussian_filter1d,maximum_filter1d
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from source_route import D,S,smooth,hits
from fixed_cut_endpoints import G
from fabric_proof import actual_crossings
def cut(q):
    out=q.copy()
    r=G['radius'];a=G['angle'];z=G['z'];allz=(z> -1.74)&(z<.15)
    # Spanning nose, moustache and beard in one ruling produces a
    # continuous mask. The vertical fibres cover the chin below the beard.
    outer=np.max(r[allz],axis=0)
    outer=gaussian_filter1d(maximum_filter1d(outer,5),2)+.045
    mid=q.mean(1);theta=np.unwrap(np.arctan2(mid[:,0],-mid[:,1]))
    for j in range(8,65):
        b=theta[j];rad=np.array([np.sin(b),-np.cos(b)]);tan=np.array([np.cos(b),np.sin(b)])
        src=q[j];v=np.diff(src,axis=0);dx=v[:,:2]@rad;dy=v[:,:2]@tan
        original=np.arctan2(v[:,2],dx)
        original=np.where((dx<0)&(original<0),original+2*np.pi,original)
        mix=smooth((j-8)/21)*smooth((65-j)/22)
        u=np.arange(len(v))/len(v)
        # Slightly bias the broad middle sheet. Angle is the weft tangent
        # in its height/depth plane; moving that tangent conserves material.
        goal=np.pi/2+.14*np.sin(2*np.pi*(2*u+.25*j/77))+.08*np.sin(2*np.pi*(3*u+j/77))
        ang=(1-mix)*original+mix*goal
        dt=dy*(1-mix);depth=np.sqrt(np.maximum(0,np.sum(v*v,axis=1)-dt*dt))
        normal=depth*np.cos(ang);height=depth*np.sin(ang)
        offsets=np.vstack([np.zeros(3),np.cumsum(np.c_[normal,dt,height],axis=0)])
        side=offsets[:,1];side-=side.mean()
        rr=offsets[:,0]-offsets[:,0].min()
        pos=mid[j,:2]+(rr-rr.mean())[:,None]*rad+side[:,None]*tan
        heading=np.arctan2(pos[:,0],-pos[:,1])
        fitted=np.interp(heading,a,outer)
        radius=(1-mix)*np.hypot(*mid[j,:2])+mix*(fitted.mean()+rr.mean())
        pos=(radius+rr-rr.mean())[:,None]*rad+side[:,None]*tan
        top=(1-mix)*src[-1,2]+mix*(.12+.055*np.sin(b)+.035*np.cos(2*b))
        out[j]=np.c_[pos,top+offsets[:,2]-offsets[-1,2]]
    return out
if __name__=='__main__':
    q=np.load(D/'turned-weft-388.npz')['covered']
    r=cut(q)
    print('contacts',len(actual_crossings(r)[0]),'length',np.round(np.linalg.norm(np.diff(r,axis=0),axis=2).sum(0)[::3]*87.72,1),'width',np.round(np.percentile(np.linalg.norm(np.diff(r,axis=1),axis=2).sum(1)*87.72,[0,100]),1))
    np.savez_compressed(D/'developed-face-panel.npz',covered=r)
