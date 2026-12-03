"""Tension a broad face covering around actual facial radii, retaining the two tied ends."""
import sys
import numpy as np
from face_wrap import D,head_field,evaluate,smooth
from fabric_proof import actual_crossings

def covering():
    p=np.load(D/'seated-bias-375.npz')['covered'].astype(float);n,m=p.shape[:2]
    old_r=np.linalg.norm(p[:,:,:2],axis=2);old_h=np.arctan2(p[:,:,0],-p[:,:,1])
    u=np.linspace(0,1,m);t=np.arange(n)/(n-1)
    # Ease each end into the new broad lap; keep the original buried free
    # edge and the actual underside of the gathered crown exactly.
    f=smooth((np.arange(n)-15)/17)*smooth((76-np.arange(n))/18)
    field,zs=head_field()
    def rad(h,z):
        v=np.column_stack((np.sin(h),-np.cos(h),z))
        return evaluate(v,field,zs)[0]+1
    q=p.copy()
    for j in range(16,76):
        b=f[j];old=p[j];old_z=old[:,2];heading=old_h[j];r=old_r[j]
        old_width=np.linalg.norm(np.diff(old,axis=0),axis=1).sum()
        h=(1-b)*heading+b*(np.mean(heading)+(.033+.012*np.sin(5*t[j]))*(u-.5))
        top=np.quantile(old_z,.99)
        new_slope=u-1+.021*np.sin(2*np.pi*u+3*t[j])*u*(1-u)
        # Preserve changing depth at the side of the real nose. Bridge
        # depressions and retain a soft diagonal ridge from cheek to temple.
        d=r-rad(heading,old_z)
        wave=.047+.115*(.5+.5*np.cos(4.3*np.pi*u+.82*np.sin(np.pi*t[j])+.34*u*u))**1.45
        depth=(1-b)*d+b*wave
        def row(span):
            z=(1-b)*old_z+b*(top+span*new_slope)
            R=rad(h,z)+depth
            return np.column_stack((R*np.sin(h),-R*np.cos(h),z))
        lo,hi=.12,2.35
        for _ in range(18):
            mid=.5*(lo+hi);w=np.linalg.norm(np.diff(row(mid),axis=0),axis=1).sum()
            if w>old_width:hi=mid
            else:lo=mid
        q[j]=row(.5*(lo+hi))
    return q

if __name__=='__main__':
    p=covering();hits=actual_crossings(p)
    print('width',np.percentile(np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)*87.72,[0,1,50,99,100]),'hits',len(hits[0]),np.unique((hits[0]-360)//60+17,return_counts=True),'warp',np.percentile(np.linalg.norm(np.diff(p[17:],axis=0),axis=2)/(4.17/77),[0,1,99,100]),'lowest',p[:,:,2].min())
    np.save('/private/tmp/mf578-broad-face.npy',p)
