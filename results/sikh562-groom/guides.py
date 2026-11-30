"""Find neighboring dark and lit fibre groups at two spatial scales in the side study."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
root=Path('results/sikh562-groom')
pic=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').convert('L')
a=np.asarray(pic,dtype=float)[:654,:488]
def direction(scale):
    dy,dx=np.gradient(gaussian_filter(a,scale))
    xx,xy,yy=[gaussian_filter(m,3*scale) for m in (dx*dx,dx*dy,dy*dy)]
    theta=.5*np.arctan2(2*xy,xx-yy)
    return np.stack((-np.sin(theta),np.cos(theta)))
fine=direction(.8);coarse=direction(2.3)
texture=(gaussian_filter(a,.9)-gaussian_filter(a,3.5))
def sample(field,p):
    return map_coordinates(field,[p[:,1],p[:,0]],order=1,mode='nearest')
def upper(x):
    return np.interp(x,[58,95,110,125,150,178,199,218,240],[419,401,398,374,345,317,282,295,357])
rng=np.random.default_rng(562);paths=[];attrs=[]
for family,count in enumerate([2300,1250,850]):
    seed=np.column_stack((rng.uniform(75,238,count),rng.uniform(294,531,count)))
    seed=seed[seed[:,1]>upper(seed[:,0])]
    n=len(seed);pos=seed.copy();angle=rng.normal(0,.17,n)
    lengths=rng.uniform(*[(3,19),(21,55),(42,106)][family],size=n)
    strength=rng.uniform(.05,.35,n);phase=rng.uniform(0,6.28,n)
    positions=[];prior=np.tile([0.,1.],(n,1))
    for step in range(32):
        positions.append(pos.copy())
        v=np.column_stack([sample(fine[j],pos)*.66+sample(coarse[j],pos)*.34 for j in range(2)])
        v*=np.where((v*prior).sum(1)<0,-1.,1.)[:,None]
        v[:,1]+=.16;v/=np.maximum(.01,np.linalg.norm(v,axis=1))[:,None]
        rot=angle+strength*np.sin(phase+step*.22)
        vx=v[:,0]*np.cos(rot)-v[:,1]*np.sin(rot);vy=v[:,0]*np.sin(rot)+v[:,1]*np.cos(rot)
        direction_now=np.column_stack((vx,vy));prior=.45*prior+.55*direction_now
        prior/=np.maximum(.01,np.linalg.norm(prior,axis=1))[:,None]
        pos+=prior*(lengths/31)[:,None]
    positions=np.stack(positions,axis=1)
    lo,hi=positions.min(axis=1),positions.max(axis=1)
    ok=(lo[:,0]>58)&(hi[:,0]<244)&(hi[:,1]<558)
    L=sample(a,positions[:,9]);contrast=sample(texture,positions[:,14])
    paths.append(positions[ok]);attrs.append(np.column_stack((np.full(n,family),L,contrast,rng.random(n)))[ok])
np.savez_compressed(root/'guides.npz',xy=np.concatenate(paths).astype('f4'),properties=np.concatenate(attrs).astype('f4'))
