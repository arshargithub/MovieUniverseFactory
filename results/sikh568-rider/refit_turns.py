"""Use the registered frontal study for turn termination and measured cloth colour."""
from pathlib import Path
import json,sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter,map_coordinates,gaussian_filter1d
sys.path.insert(0,'results/sikh565-crown')
from boards import refs,view
d=Path('results/sikh568-rider');prior=Path('results/sikh567-wrap-and-twirl')
base=np.load(prior/'seated-volume.npz')['grid'].astype(float)
current=base+np.load(d/'frontal-wrap.npz')['delta']
scale=768/(3.82*1.15)
cam=np.array(json.loads(next(Path('.runtime/factory-native').glob('*c300-frontalcloth568-front/frames.json')).read_text())['frames'][0]['camera_matrix'])
def project(points):
    q=(points-cam[:3,3])@cam[:3,:3]*scale
    return 384+q[:,:,0],384-q[:,:,1]
def ease(x):
    x=np.clip(x,0,1)
    return x*x*(3-2*x)
px,py=project(current)
x,y,z=current.transpose(2,0,1)
az=np.arctan2(x,-(y+.08))
front=ease((np.cos(az)+.29)/.8)
# Retain the crest toward the forehead. Relax upper rear fullness in the
# hero quarter while both extremes of the actual frontal span stay in place.
rear=ease((y+.2)/.94)*ease((z-.85)/.68)
mesh=current.copy();mesh[:,:,1]-=.125*rear;mesh[:,:,2]-=.036*rear
smoothed=gaussian_filter(mesh,(8.,4.4,0),mode=('nearest','wrap','nearest'))
blend=front*ease((np.arange(175)[:,None]-25)/34)*(.82-.43*ease((py-190)/90))
blend*=1-ease((np.arange(175)[:,None]-162)/12)
mesh+=(smoothed-mesh)*blend[:,:,None]
# A frontal wrap has distinct turns. Constrain its outline against the
# registered artwork at each height, rather than matching a single maximum.
ref=np.array(refs()[0],float);r,g,b=ref.transpose(2,0,1)
mask=(b>r+3)&(b>g+1)&(r<125)
mask[:,:120]=False;mask[:,610:]=False
native=view(300,'front','frontalcloth568');render=np.array(native,float)
px,py=project(mesh);mn=[];mx=[]
for line in range(50,340):
    xx=np.flatnonzero(mask[line])
    mn.append(min(xx) if len(xx)>2 else np.nan);mx.append(max(xx) if len(xx)>2 else np.nan)
def sides(seq):
    a=np.array(seq);good=np.isfinite(a);i=np.arange(len(a))
    return gaussian_filter1d(np.interp(i,i[good],a[good]),1.55)
lo,hi=sides(mn),sides(mx)
# Fit a gently interpolated envelope sampled from the actual projected surface.
ys=np.arange(55,338,2);xl=[];xr=[]
for h in ys:
    v=px[np.abs(py-h)<1.8]
    xl.append(v.min() if len(v) else np.nan);xr.append(v.max() if len(v) else np.nan)
def shift(new,old):
    return np.interp(py,np.arange(50,340),new)-np.interp(py,ys,sides(old))
near=1-ease((py-250)/80);near*=ease((py-55)/17)
center=(np.interp(py,np.arange(50,340),lo)+np.interp(py,np.arange(50,340),hi))*.5
frac=(px-center)/np.maximum(20,(np.interp(py,np.arange(50,340),hi)-np.interp(py,np.arange(50,340),lo))*.5)
ds=np.where(frac>0,shift(hi,xr),shift(lo,xl)).clip(-10,10)
mesh[:,:,0]+=ds*ease((abs(frac)-.72)/.25)*near/scale
# Pull the native shading residual into the cloth pigment, preserving the
# local studio key and falling back to prior colour towards the temples.
px,py=project(mesh)
atlas=np.array(Image.open(d/'frontal-indigo.png').convert('RGB'))
h,w,_=atlas.shape;m=4*w//5
source=np.load(prior/'turn-pigments.npz')['front'].astype(float)
# Remove only broad exposure from the error; maintain directional, image-scale folds.
light=lambda img:gaussian_filter(img,(12,12,0))
desired=.86*source+np.clip(light(render)-light(source),-10,13)
error=np.clip(desired-render,-55,45)
uv=np.dstack([px,py,front]);uv=np.concatenate((uv,uv[:,:1]),axis=1)
for j in range(0,h,48):
    yy,xx=np.mgrid[j:min(j+48,h),:m];src=[(1-yy/(h-1))*174,xx/(m-1)*320]
    ix,iy,vis=[map_coordinates(uv[:,:,ch],src,order=1) for ch in range(3)]
    take=lambda img:np.stack([map_coordinates(img[:,:,ch],[iy,ix],order=1,mode='nearest') for ch in range(3)],axis=2)
    raw=atlas[j:j+len(yy),:m].astype(float);paint=take(source)
    col=take(error)
    trust=vis*ease((raw[:,:,2]-raw[:,:,0]-3)/8)*ease((paint[:,:,2]-paint[:,:,0]-3)/9)
    inside=map_coordinates(gaussian_filter(mask.astype(float),1.5),[iy,ix],order=1,mode='nearest')
    trust*=ease((inside-.68)/.26)
    atlas[j:j+len(yy),:m]=np.rint(np.clip(raw+col*trust[:,:,None]*.80,1,250))
Image.fromarray(atlas).save(d/'registered-indigo.png')
delta=mesh-base;delta[-1]=0
np.savez_compressed(d/'registered-turns.npz',delta=delta.astype('f'))
print(float(abs(delta).max()))
