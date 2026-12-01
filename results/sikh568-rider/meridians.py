"""Transfer the observed camera/target colour residual onto the fixed UV. Keep the matte cloth response."""
from pathlib import Path
import sys,json
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, gaussian_filter1d, distance_transform_edt, map_coordinates, binary_erosion
from ctypes import CDLL,c_void_p
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import refs, main, blue, control
d=Path('results/sikh568-rider')
p=Path('results/sikh567-wrap-and-twirl')
G=np.load(p/'seated-volume.npz')['grid']+np.load(d/'sewn-turns.npz')['delta']
old=np.array(Image.open(d/'sewn-indigo.png').convert('RGB'),float)
ref=np.array(Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB'),float)
front,hero=map(lambda im:np.asarray(im,float),refs())
refmask=control()
xx=np.arange(768)
def smooth(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def nearest(im,m):
 iy,ix=distance_transform_edt(~m,return_distances=False,return_indices=True)
 return im[iy,ix]
def sample(im,x,y):
 return np.stack([map_coordinates(ch,[y,x],order=1,mode='nearest') for ch in im.transpose(2,0,1)],axis=2)
def edges(m):
 ok=m.sum(1)>3
 def edge(a):return gaussian_filter1d(np.interp(np.arange(len(ok)),np.flatnonzero(ok),a[ok]),2)
 return edge(m.argmax(1)),edge(m.shape[1]-1-m[:,::-1].argmax(1))
def screen(g,c):
 q=(g-c[:3,3])@c[:3,:3]*(768/(3.82*1.15))
 return np.dstack([384+q[:,:,0],384-q[:,:,1],q[:,:,2]])
r,c=np.mgrid[:174,:320]
a=(r*320+c).ravel();b=(r*320+(c+1)%320).ravel()
tri=np.stack([np.column_stack([a,b,b+320]),np.column_stack([a,b+320,a+320])],1).reshape(-1,3).astype('i')
raster=CDLL('/private/tmp/mf567-fit.dylib').project
ptr=lambda a:a.ctypes.data_as(c_void_p)
angle=np.broadcast_to((np.arange(320)-160)*np.pi/160,G.shape[:2])
atlas=old.copy();H,W=old.shape[:2];M=4*W//5;fields=[]
for k,deg,i in [('front',0,0),('rear',180,2),('profile',88,1),('left',-45,-1)]:
 folder=next(Path('.runtime/factory-native').glob('*c305-lapcontrol568-'+k))
 cam=np.array(json.loads((folder/'frames.json').read_text())['frames'][0]['camera_matrix'])
 photo=np.asarray(Image.open(folder/'frame.png').convert('RGB'),float)
 q=screen(G,cam)
 pts=np.ascontiguousarray(q.reshape(-1,3),dtype='d');z=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i')
 raster(ptr(pts),ptr(tri),len(tri),0,ptr(z),ptr(ids),768,768)
 m=ids>=0
 x,y,depth=q.transpose(2,0,1)
 gap=z[y.round().astype(int).clip(0,767),x.round().astype(int).clip(0,767)]-depth
 vis=1-smooth((gap-1.3)/4)
 im=front if k=='front' else hero if k=='left' else ref[:,543*i:543*(i+1)]
 valid=blue(im)&(im[:,:,1]<85)
 if k in ('front','left'):valid&=np.indices(valid.shape)[0]<505
 valid=main(valid)&valid
 im=nearest(im,binary_erosion(valid,iterations=1))
 if k=='front':sx=x;sy=y
 elif k=='left':sx=x;sy=y+40*smooth((300-y)/246)
 else:
    # Use the edges of each scanline to register the visible side/rear. Where
    # different cloth sections are visible at the same height, preserve their interval.
    nl,nr=edges(m);sl,sr=edges(valid);ys=np.where(valid.sum(1)>5)[0];yn=np.where(m.sum(1)>5)[0]
    yn_end=np.where(m[:,320:437].sum(1)>54)[0][-1] if k=='rear' else yn[-1]
    sy=ys[0]+np.clip((y-yn[0])/(yn_end-yn[0]),0,1)*(ys[-1]-ys[0])
    t=np.clip((x-np.interp(y,xx,nl))/np.maximum(6,np.interp(y,xx,nr-nl)),0,1)
    sx=np.interp(sy,np.arange(len(sl)),sl)+t*np.interp(sy,np.arange(len(sl)),sr-sl)
 # Use each view mostly on its facing meridians. At the actual front and
 # back preserve a single dominant reference so two differently tied folds
 # cannot average together in the same patch.
 cosine=np.cos(angle-np.deg2rad(deg))
 weight=smooth((cosine-.12)/.86)**3*vis
 weight*=10 if k=='front' else 8 if k=='rear' else 1
 actual=nearest(photo, binary_erosion(m&blue(photo)&(photo[:,:,1]<99)))
 fields.append((im,actual,np.dstack([sx,sy,x,y,weight])))
for j in range(0,H,32):
 yy,uu=np.mgrid[j:min(H,j+32),:M];U=uu*320/(M-1);V=(1-yy/(H-1))*174
 tot=np.zeros_like(V);delta=np.zeros((*V.shape,3))
 for source,render,table in fields:
    coords=sample(np.concatenate([table,table[:,:1]],axis=1),U,V)
    sx,sy,x,y,w=coords.transpose(2,0,1)
    diff=sample(source,sx,sy)-sample(render,x,y)
    delta+=np.clip(diff,-42,42)*w[:,:,None];tot+=w
 raw=old[j:j+len(yy),:M];gate=smooth((raw[:,:,2]-raw[:,:,0]+1)/9)*smooth(tot/.25)
 atlas[j:j+len(yy),:M]=raw+.77*delta/np.maximum(.01,tot[:,:,None])*gate[:,:,None]
# All cloth at the crown is indigo. Neutral texels on its UV cap previously
# inherited pale background from the source. Extend the nearest sound yarn
# colour through those texels, preserving local relief and warm lower band.
top=atlas[:int(.22*H),:M]
indigo=(top[:,:,2]>top[:,:,0]+9)&(top[:,:,0]<52)
top[:]=nearest(top,indigo)
Image.fromarray(np.rint(atlas).clip(1,255).astype('uint8')).save(d/'registered-meridians.png')
