"""Trace connected terminal hairs in the frontal study, including hooked and returning ends."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter as blur, map_coordinates
from mouth import REF,M,B,warp
D=Path(__file__).resolve().parent
im=np.asarray(warp(REF,M,B).convert('RGB'),float)
lum=im@np.array([.28,.55,.17]);ridge=blur(lum,1.9)-blur(lum,.57)
xx=[223,237,252,264,276,293,314,338,358,381,403,425,449,471,488,501,508,518,530]
edge=[502,551,594,616,632,652,669,681,687,691,688,682,669,653,636,609,582,544,504]
def hem(x):return np.interp(x,xx,edge)
def read(a,p):return map_coordinates(a,[p[:,1],p[:,0]],order=1,mode='nearest')
gy,gx=np.gradient(blur(lum,.75));jxx,jxy,jyy=[blur(z,1.8) for z in (gx*gx,gx*gy,gy*gy)]
angle=.5*np.arctan2(2*jxy,jxx-jyy)
rng=np.random.default_rng(200562)
x=rng.uniform(231,520,42000);y=hem(x)+rng.uniform(-16,6,len(x))
p=np.column_stack((x,y));strength=read(ridge,p)
prob=np.clip((strength+.4)/7,0,1)*np.clip((90-read(lum,p))/35,0,1)
p=p[rng.random(len(x))<prob*.26];opening=p.copy();n=len(p);history=[p.copy()]
last=np.tile([0.,-1.],(n,1));speed=rng.uniform(.73,1.24,n)
for j in range(46):
    t=read(angle,p);v=np.stack([-np.sin(t),np.cos(t)],axis=1)
    v*=np.where((v*last).sum(1)<0,-1,1)[:,None]
    v[:,1]-=.13
    # The actual dark centre of a hair is typically half a pixel to either
    # side of the tangent. Keep the trace on it as the hook turns.
    last=.49*last+.51*v;last/=np.maximum(.01,np.linalg.norm(last,axis=1))[:,None]
    pred=p+speed[:,None]*last;cross=np.stack([last[:,1],-last[:,0]],axis=1)
    scores=np.stack([read(ridge,pred+k*cross)-.15*abs(k) for k in [-.65,0,.65]],axis=1)
    p=pred+cross*np.array([-.65,0,.65])[scores.argmax(1),None]
    history.append(p.copy())
path=np.stack(history,axis=1)[:,::-1].copy()
valid=(hem(p[:,0])-p[:,1]>8)&(read(lum,p)<87)&(np.linalg.norm(p-opening,axis=1)>13)
path=path[valid];bright=np.mean([read(lum,path[:,k]) for k in [4,10,16,22,28]],axis=0)
np.savez_compressed(D/'terminal-fibres.npz',paths=path.astype('f'),pigment=bright.astype('f'),columns=np.float32(xx),edge=np.float32(edge))
print(len(path))
