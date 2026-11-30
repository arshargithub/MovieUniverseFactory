"""Sample only upper-lip hair inside two traced wings from the approved frontal study."""
from pathlib import Path
import sys,numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter,map_coordinates
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import REF,M,B,warp
ref=np.asarray(warp(REF,M,B),float)
xx=np.array([291,298,304,312,322,335,347,360,371,379,385,390,398,410,424,437,448,459,468,475,480,484])
top=[459,461,457,444,433,426,423,418,415,416,420,418,415,418,425,432,440,452,458,458,453,452]
bottom=[464,470,474,480,478,472,465,460,454,448,440,445,453,458,464,471,478,480,472,465,457,453]
x=np.arange(289,487);y=np.arange(411,489)
def interp(vals):return PchipInterpolator(xx,vals)(np.clip(x,xx[0],xx[-1]))
hi,lo=interp(top),interp(bottom);cx,cy=np.meshgrid(x,y)
dist=np.minimum(cy-hi[None,:],lo[None,:]-cy)
def smooth(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
pix=ref[cy,cx];alpha=smooth((dist+1.4)/3)*smooth((x-290)/8)[None,:]*smooth((485-x)/8)[None,:]
alpha*=smooth((139-pix[:,:,0])/62)
# Neutral, dark pigment values. The new three-dimensional surfaces receive the
# native portrait illumination; no skin or photographic lighting is composited.
lum=pix@np.array([.28,.56,.16]);pigment=np.clip(.008+(lum-14)*.00125,.005,.108)
dy,dx=np.gradient(gaussian_filter(lum,.95));xx2,xy,yy=[gaussian_filter(v,2.2) for v in [dx*dx,dx*dy,dy*dy]]
theta=.5*np.arctan2(2*xy,xx2-yy);flow=np.array([-np.sin(theta),np.cos(theta)])
np.savez_compressed('results/sikh562-groom/wing-guide.npz',alpha=alpha.astype('f'),pigment=pigment.astype('f'),flow=flow.astype('f'),top=hi.astype('f'),bottom=lo.astype('f'))
