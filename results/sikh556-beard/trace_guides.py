"""Track local hair direction in both views of the approved actor."""
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
from pathlib import Path
D=Path('results/sikh556-beard')
im=np.asarray(Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('L').resize((1600,534)),dtype=float)
gx=gaussian_filter(im,.9,order=(0,1));gy=gaussian_filter(im,.9,order=(1,0))
xx,xy,yy=[gaussian_filter(f,2.4) for f in (gx*gx,gx*gy,gy*gy)]
angle=.5*np.arctan2(2*xy,xx-yy);slope=np.clip(-np.tan(angle),-1.55,1.55)
levels=[140,150,160,170,180,190,200,210,220,228,235,240,244,248,252,255]
bounds=np.array([[52,51,48,47,46,47,48,50,52,57,64,72,77,85,95,105],
              [158,157,158,159,160,160,158,157,155,152,148,143,138,131,119,108],
              [221,219,216,216,212,210,210,209,209,211,213,216,218,222,232,238],
              [294,296,300,302,302,299,295,290,283,279,273,266,259,249,236,238]])
def locations(v,a):
    l,r,f,b=[np.interp(v,levels,col) for col in bounds]
    return (l+r)/2+((r-l)/2+1.8)*np.sin(a),(f+b)/2-((b-f)/2+1.8)*np.cos(a)
rng=np.random.default_rng(556165);N=2250;K=32
az=rng.uniform(-2.66,2.66,N);v=rng.uniform(166,222,N)
length=rng.uniform(12,35,N);hair_end=np.minimum(249,v+length);dv=(hair_end-v)/(K-1)
paths=np.empty((N,K,2));w=np.cos(az)**2
for i in range(K):
    paths[:,i]=np.stack(((v-140)/114,az),axis=1)
    x,y=locations(v,az);f2,s2=locations(v+.1,az);f3,s3=locations(v,az+.005)
    frow,srow=(f2-x)/.1,(s2-y)/.1;fa,sa=(f3-x)/.005,(s3-y)/.005
    fdir=map_coordinates(slope,[2*v,2*x],order=1);sdir=map_coordinates(slope,[2*v,2*y],order=1)
    da=(w*fa*(fdir-frow)+(1-w)*sa*(sdir-srow))/(w*fa*fa+(1-w)*sa*sa+8)
    az=np.clip(az+dv*np.clip(da,-.042,.042),-2.88,2.88);v+=dv
np.savez_compressed(D/'traced-growth.npz',paths=paths.astype('f'))
