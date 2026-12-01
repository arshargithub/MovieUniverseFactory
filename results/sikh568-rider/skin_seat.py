"""Bind the visible rim to the fixed skull in both the frontal and true-side views."""
from pathlib import Path
import json,sys
from ctypes import CDLL,c_void_p
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,gaussian_filter1d,distance_transform_edt,map_coordinates
from scipy.interpolate import PchipInterpolator
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import refs
d=Path('results/sikh568-rider');p=Path('results/sikh567-wrap-and-twirl')
g0=np.load(p/'seated-volume.npz')['grid'].astype(float)+np.load(d/'sewn-turns.npz')['delta']
v=np.load(d/'side-hem.npz')['delta'];g=g0+v
src=np.load(next(Path('.runtime/factory-native').glob('*c305-*/visible-surfaces.npz')))
skin=src['p4'].astype(float)
f=np.ascontiguousarray(src['f4'],dtype='i')
cam=np.array(json.loads(next(Path('.runtime/factory-native').glob('*c308-*-front/frames.json')).read_text())['frames'][0]['camera_matrix'])
scale=174.82
def proj(g):
 q=(g-cam[:3,3])@cam[:3,:3]*scale;q[...,0]+=384;q[...,1]=384-q[...,1];return q
def world(q):
 r=q.copy();r[...,0]-=384;r[...,1]=384-r[...,1];return (r/scale)@cam[:3,:3].T+cam[:3,3]
raster=CDLL('/private/tmp/mf567-fit.dylib').project;ptr=lambda a:a.ctypes.data_as(c_void_p)
pts=np.ascontiguousarray(proj(skin))
z=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i')
raster(ptr(pts),ptr(f),len(f),0,ptr(z),ptr(ids),768,768)
iy,ix=distance_transform_edt(ids<0,return_distances=False,return_indices=True);z=z[iy,ix]
def smooth(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
# The actual right temple in the side camera is nearer the viewer than the
# forehead. Keep the accepted forward brow through column 194, then return
# to the visible side slope behind the ear. This prevents skin breaking through.
j=np.arange(320);q=proj(g);orig=proj(g0)
w=np.exp(-((j-188)/24)**4)
g+=(g0-g)*w[None,:,None]
q=proj(g);rim=q[0].copy()
# The lower part of each frontal temple tapers into the sideburn. These are
# paired landmarks on the actual rim, not a radial expansion of the entire head.
for idx,points in [
 (np.arange(51,133),np.array([[51,228,443],[62,225,447],[72,226,450],[82,229,451],[92,232,449],[100,235,433],[108,241,401],[116,254,373],[125,268,346],[132,287,317]])),
 (np.arange(178,261),np.array([[178,442,272],[190,476,309],[199,489,345],[208,499,383],[216,504,411],[226,505,426],[236,505,430],[246,505,425],[260,508,422]]))]:
 xnew=PchipInterpolator(points[:,0],points[:,1])(idx);ynew=PchipInterpolator(points[:,0],points[:,2])(idx)
 w=smooth((idx-idx[0])/8)*smooth((idx[-1]-idx)/10)
 rim[idx,0]+=(xnew-rim[idx,0])*w;rim[idx,1]+=(ynew-rim[idx,1])*w
# Avoid sinking the anterior lower right into the skull and cap. Leave the
# surfaces on the hidden rear hemisphere at their own native depth.
row=np.arange(175)[:,None];fall=np.exp(-(row/34)**1.55)
q+=fall[:,:,None]*(rim-q[0])[None,:,:]
frontward=np.maximum(smooth((j-77)/28)*smooth((145-j)/24),smooth((j-171)/14)*smooth((247-j)/22))
x,y,depth=q.transpose(2,0,1)
required=map_coordinates(z,[y,x],order=1,mode='nearest')+3.2
inside=(map_coordinates((ids>=0).astype(float),[y,x],order=1,mode='nearest')>.5)
forward=gaussian_filter(np.minimum(52,np.maximum(0,required-depth))*inside,(2.3,2.4),mode=('nearest','wrap'))
q[:,:,2]+=forward*frontward*fall
gnew=world(q);delta=gnew-(g0+v);delta[-1]=0
np.savez_compressed(d/'skin-seat.npz',delta=delta.astype('f'))
print('maximum change',np.linalg.norm(delta,axis=2).max())
