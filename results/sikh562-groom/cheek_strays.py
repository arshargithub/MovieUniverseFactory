"""Sample free hairs on the outside of each cheek in the face-registered front study."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d, map_coordinates, median_filter
from mouth import warp, REF, M, B
D=Path(__file__).resolve().parent
rng=np.random.default_rng(210562)
img=np.array(warp(REF,M,B).convert('RGB'),float)
lum=img@np.array([.27,.55,.18])
ys=np.arange(409,621)
def smooth(a):
    return gaussian_filter1d(median_filter(a,size=9),4)
bounds=[]
for sign in [-1,1]:
    xpos=np.arange(213,310) if sign==-1 else np.arange(464,530)
    edge=[]
    for y in ys:
        a=lum[y-2:y+3,xpos].mean(0)<78
        xx=xpos[np.convolve(a,np.ones(5)/5,'same')>.65]
        edge.append((xx.min() if sign==-1 else xx.max()) if len(xx) else (242 if sign==-1 else 509))
    bounds.append(smooth(np.array(edge).astype(float)))
field=np.load(D/'lower-flow.npz')['front']
paths=[];cols=[];sides=[]
for side,sign in enumerate([-1,1]):
    border=bounds[side]
    for j in range(1060):
        y=rng.uniform(462,612);x=np.interp(y,ys,border)+sign*rng.uniform(-13,7)
        if lum[round(y),round(x)]>rng.uniform(39,105):continue
        height=rng.uniform(15,44);t=np.linspace(0,1,23);phase=rng.uniform(-2,2)
        dest_y=y+height*(t-1)
        # Start on the dense side of the photographed edge, then follow the
        # neighbouring flow. The free end can cross the silhouette in both directions.
        d=height/22
        xx=x;line=[]
        for k in reversed(range(len(t))):
            line.append(xx)
            bx=np.interp(dest_y[k],ys,border)-sign*6
            probe=xx-sign*max(0,sign*(xx-bx))
            slope=map_coordinates(field,[[dest_y[k]],[probe]],order=1,mode='nearest')[0]
            xx-=d*(slope*.72+sign*.34+ .18*np.cos(phase+5*t[k]))
        xp=np.asarray(line[::-1])
        xp+=sign*rng.uniform(1,5)*np.sin(phase+t*5)*np.sin(np.pi*t)
        paths.append(np.stack([xp,dest_y],axis=-1));cols.append(lum[round(y),round(x)]);sides.append(sign)
np.savez_compressed(D/'cheek-free-ends.npz',path=np.asarray(paths,'f'),tone=np.asarray(cols,'f'),sign=np.asarray(sides,'f'))
