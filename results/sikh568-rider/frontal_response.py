"""Measure local contrast and steer the physical textile's dye from two observed renders."""
from pathlib import Path
from ctypes import CDLL,c_void_p
import sys,json
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates,binary_erosion,binary_closing,distance_transform_edt
from PIL import Image
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import refs,blue,main,control
d=Path('results/sikh568-rider')
G=np.load('results/sikh567-wrap-and-twirl/seated-volume.npz')['grid']+np.load(d/'sewn-turns.npz')['delta']+np.load(d/'side-hem.npz')['delta']
def smooth(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def source(n,k):
 f=next(Path('.runtime/factory-native').glob(f'*c{n}-*-{k}/frame.png'))
 return np.asarray(Image.open(f).convert('RGB'),float)
def sample(im,x,y):
 return np.stack([map_coordinates(a,[y,x],order=1,mode='nearest') for a in im.transpose(2,0,1)],axis=2)
revision=int(sys.argv[1]) if len(sys.argv)>1 else 308
if revision==309:G+=np.load(d/'skin-seat.npz')['delta']
k='front';actual=source(revision,k);reference=np.asarray(refs()[0],float)
mask=control()[0] & (np.indices((768,768))[0]<479)
# Observe contiguous indigo including nearly black seam cores; retain ochre.
warm=(reference[:,:,0]>reference[:,:,2]+12)
mask=main(mask&~warm)&~warm
mask=binary_erosion(mask,iterations=2)
iy,ix=distance_transform_edt(~mask,return_distances=False,return_indices=True)
reference=reference[iy,ix]
cam=np.array(json.loads(next(Path('.runtime/factory-native').glob(f'*c{revision}-*-front/frames.json')).read_text())['frames'][0]['camera_matrix'])
q=(G-cam[:3,3])@cam[:3,:3]*174.82
q[:,:,0]+=384;q[:,:,1]=384-q[:,:,1]
r,c=np.mgrid[:174,:320];a=(r*320+c).ravel();b=(r*320+(c+1)%320).ravel()
tri=np.stack([np.column_stack([a,b,b+320]),np.column_stack([a,b+320,a+320])],1).reshape(-1,3).astype('i')
rast=CDLL('/private/tmp/mf567-fit.dylib').project;ptr=lambda a:a.ctypes.data_as(c_void_p)
pts=np.ascontiguousarray(q.reshape(-1,3),'d');z=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i')
rast(ptr(pts),ptr(tri),len(tri),0,ptr(z),ptr(ids),768,768)
x,y,depth=q.transpose(2,0,1);gap=z[y.round().astype(int).clip(0,767),x.round().astype(int).clip(0,767)]-depth
vis=1-smooth((gap-.6)/3)
# The painted cloth is a little darker than the studio render in the deepest
# creases. Estimate a local low-frequency illumination response separately
# from the yarn and preserve both seam cores and fabric highlights.
old=np.asarray(Image.open(d/'registered-meridians.png').convert('RGB'),float)
atlas=old.copy();H,W=old.shape[:2];M=4*W//5;ref=reference
# Map only the visible crown. Screen distance feathers colour at the outer
# rim, so studios with other camera angles still see continuous cloth.
sil=distance_transform_edt(ids>=0)
interior=smooth((sil-1.5)/14)*mask
diff=(ref-actual)
delta=np.clip(diff,-55,55)*interior[:,:,None]
# Detect lingering hue-neutral bright background contamination when looking
# into the top of the actual wrap. It is outside the ochre forehead region.
for start in range(0,H,32):
 yy,xx=np.mgrid[start:min(H,start+32),:M];u=xx*320/(M-1);v=(1-yy/(H-1))*174
 table=np.dstack([x,y,vis]);coords=sample(np.concatenate([table,table[:,:1]],axis=1),u,v)
 sx,sy,w=coords.transpose(2,0,1)
 theta=(u-160)*np.pi/160
 weight=w*smooth((np.cos(theta)+.17)/.38)
 raw=old[start:start+len(yy),:M]
 # All accepted angular crease directions and fine detail reside on one
 # view-independent cloth map. Keep the warm undercloth unchanged.
 indigo=smooth((raw[:,:,2]-raw[:,:,0]+4)/10)
 atlas[start:start+len(yy),:M]=raw+sample(delta,sx,sy)*weight[:,:,None]*indigo[:,:,None]*.92
Image.fromarray(np.rint(atlas).clip(0,255).astype('uint8')).save(d/f'seam-response-{revision}.png')
def metrics(n):
 a=source(n,'front')@np.array([.25,.58,.17]);b=np.asarray(refs()[0],float)@np.array([.25,.58,.17])
 out={}
 for key,(x1,y1,x2,y2) in dict(left=(148,131,353,377),ends=(329,47,555,173)).items():
  selected=(interior[y1:y2,x1:x2]>.92)
  hp=lambda v:(v-gaussian_filter(v,5))[y1:y2,x1:x2][selected]
  aa,bb=hp(a),hp(b)
  out[key]=dict(correlation=round(float(np.corrcoef(aa,bb)[0,1]),3),contrast_ratio=round(float(aa.std()/bb.std()),3))
 return out
(d/'front-seam-measurements.json').write_text(json.dumps({n:metrics(n) for n in sorted({305,307,308,revision})},indent=2))
