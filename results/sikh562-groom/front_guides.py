"""Trace overlapping hair groups through the approved registered frontal study."""
from pathlib import Path
import sys
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import REF,M,B,warp,REF_Y,REF_L,REF_R
ref=np.array(warp(REF,M,B).convert('L'),float)
def tensor(s):
    dy,dx=np.gradient(gaussian_filter(ref,s)); xx,xy,yy=[gaussian_filter(z,2.4*s) for z in [dx*dx,dx*dy,dy*dy]]
    theta=.5*np.arctan2(2*xy,xx-yy)
    v=np.stack((-np.sin(theta),np.cos(theta)),axis=0)
    return v
def get(f,p):return map_coordinates(f,[p[:,1],p[:,0]],order=1,mode='nearest')
def width(y):return np.interp(y,REF_Y,REF_L),np.interp(y,REF_Y,REF_R)
def hem(x):return np.interp(x, np.r_[REF_L[:-1],369,396,REF_R[-2::-1]],np.r_[REF_Y[:-1],687,687,REF_Y[-2::-1]])
rng=np.random.default_rng(562188)
orientation=tensor(1.5);fine=tensor(.68);paths=[];props=[]
for k,(count,low,high) in enumerate([(1000,11,37),(1700,32,70),(1150,55,114)]):
    p=np.column_stack((rng.uniform(231,507,count),rng.uniform(480,662,count)))
    lo,hi=width(p[:,1]); p=p[(p[:,0]>lo)&(p[:,0]<hi)]
    n=len(p);tang=np.tile([0.,1.],(n,1));length=rng.uniform(low,high,n)
    amp=rng.uniform(.08,.35,n);phase=rng.uniform(0,6.28,n);freq=rng.uniform(4,9,n)
    steps=[]
    for j in range(32):
        steps.append(p.copy())
        v=np.stack([get(orientation[a],p) for a in range(2)],axis=1)
        f=np.stack([get(fine[a],p) for a in range(2)],axis=1)
        f*=np.where((v*f).sum(1)<0,-1,1)[:,None];v=.8*v+.2*f
        v*=np.where((v*tang).sum(1)<0,-1,1)[:,None]
        v[:,1]+=.29
        theta=amp*np.sin(phase+freq*j/31)
        v=np.stack([v[:,0]*np.cos(theta)-v[:,1]*np.sin(theta),v[:,0]*np.sin(theta)+v[:,1]*np.cos(theta)],axis=1)
        tang=.51*tang+.49*v;tang/=np.maximum(.01,np.linalg.norm(tang,axis=1))[:,None]
        p=p+tang*(length/31)[:,None]
    pts=np.stack(steps,axis=1);x,y=pts[:,:,0],pts[:,:,1]
    lo,hi=width(y);within=(y<hem(x)+rng.uniform(-4,6,(n,1)))&(x>lo-2)&(x<hi+2)
    counts=np.where(within.all(1),32,np.argmax(~within,axis=1));ok=counts>13
    bright=get(gaussian_filter(ref,1.15),pts[:,8]);shading=get(ref-gaussian_filter(ref,5),pts[:,8])
    paths.append(pts[ok]);props.append(np.column_stack((np.full(n,k),counts,bright,shading))[ok])
np.savez_compressed('results/sikh562-groom/lower-guides.npz',xy=np.concatenate(paths).astype('f4'),props=np.concatenate(props).astype('f4'))
