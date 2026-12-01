"""Extend the lower rear slope to the reference without increasing frontal width."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d,map_coordinates,distance_transform_edt
from PIL import Image
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import control,refs
d=Path('results/sikh568-rider');p=Path('results/sikh567-wrap-and-twirl')
base=np.load(p/'seated-volume.npz')['grid'].astype(float);grid=base+np.load(d/'five-view-turns.npz')['delta']
cams={}
for k in ('left','front','rear','right','profile'):
 cams[k]=np.array(json.loads(next(Path('.runtime/factory-native').glob('*c301-registeredturns568-'+k+'/frames.json')).read_text())['frames'][0]['camera_matrix'])
def proj(g,k):
 c=cams[k];q=(g-c[:3,3])@c[:3,:3]*174.82;return 384+q[:,:,0],384-q[:,:,1]
def ease(t):t=np.clip(t,0,1);return t*t*(3-2*t)
Y=np.arange(768);f,l,_,_=control();good=l.sum(1)>4
lx=gaussian_filter1d(np.interp(Y,Y[good],l.argmax(1)[good]),3.)
# At the portrait rear edge each real projected row has a true outside
# support. Extend that support rearward. Near the pointed lower hem also
# admit a small vertical drop as approaching the earlobe changes the angle.
for it in range(11):
 x,y=proj(grid,'left')
 ys=np.arange(285,491,2);low=[]
 for h in ys:
    a=x[(abs(y-h)<2.2)]
    low.append(a.min() if len(a) else np.nan)
 good=np.isfinite(low)
 native=np.interp(y,ys[good],gaussian_filter1d(np.array(low)[good],2))
 target=np.interp(y,Y,lx)
 w=ease((y-292)/63)*ease((505-y)/35)*(1-ease((x-native-8)/54))
 # Both visible layers share the shift. Front-facing forehead is excluded.
 dy=np.clip(native-target,-12,26)*w*.62/174.82
 grid[:,:,1]+=dy*.96
 grid[:,:,0]-=dy*.56
 grid[:,:,2]-=.16*dy*ease((y-416)/34)
# Settle the displaced sections in a smooth tangent field; the original
# first row of the tied panel follows this solve in the native handler.
old=base+np.load(d/'five-view-turns.npz')['delta']
off=gaussian_filter(grid-old,(2.4,3.7,0),mode=('nearest','wrap','nearest'))
length=np.linalg.norm(off,axis=2,keepdims=True)
# Limit the change to a quarter of a native head unit; share it between side and depth.
cap=.27
off*=np.minimum(1,cap/np.maximum(1.e-8,length))
grid=old+off
# Add pigment by projecting the observed residual in each actual camera,
# respecting depth-selected ownership; retain a substantial rear central opening.
art=np.load(p/'turn-pigments.npz');front=np.asarray(refs()[0],float);source_hero=np.asarray(refs()[1],float)
src_mask=control()[1]
def sample(img,x,y):
 return np.stack([map_coordinates(img[:,:,k],[y,x],order=1,mode='nearest') for k in range(img.shape[2])],axis=2)
def bounds(mask):
 v=np.arange(len(mask));good=mask.sum(1)>4
 return [gaussian_filter1d(np.interp(v,v[good],s[good]),1.3) for s in [mask.argmax(1),mask.shape[1]-1-mask[:,::-1].argmax(1)]]
a=grid[:,:,0];b=grid[:,:,1];az=np.arctan2(a,-(b+.08))
targets=[]
for k,i,angle in [('front',0,0),('left',-1,-32),('rear',2,180),('profile',1,88)]:
 oldx,oldy=proj(old,k);px,py=proj(grid,k)
 render=np.asarray(Image.open(next(Path('.runtime/factory-native').glob('*c302-wovenarc568-'+k+'/frame.png'))).convert('RGB'),float)
 if i in (0,-1):
    source=art['front'] if i==0 else np.load(p/'affine-dye-constraints.npz')['hero']
    xx,yy=(px,py) if i==0 else (px,py+40*np.clip((300-py)/246,0,1))
    # Erase background colours close to the sloping front of the crest.
    ok=(source[:,:,0]<125)&(source[:,:,2]>source[:,:,0]+3)&(source[:,:,1]<84)&(source[:,:,2]-source[:,:,0]<62)
    iy,ix=distance_transform_edt(~ok,return_indices=True,return_distances=False)
    src=source[iy,ix]
 else:
    span=art['span'+str(i)];sl,sr=art['bounds'+str(i)]
    ys=np.arange(int(py.min())+1,int(py.max()),2);nl=[];nr=[]
    for h in ys:
        vs=px[abs(py-h)<2.]
        nl.append(vs.min() if len(vs) else np.nan);nr.append(vs.max() if len(vs) else np.nan)
    ok=np.isfinite(nl);arr=np.array(nl)[ok];ar=np.array(nr)[ok]
    frac=np.clip((px-np.interp(py,ys[ok],arr))/np.maximum(4,np.interp(py,ys[ok],ar-arr)),.004,.996)
    # A rear view sees the collar and the nape. Use the bottom of the pigment
    # in the native image, not the projected bottom of far, occluded vertices.
    visible=render[:,:,2]>render[:,:,0]+5
    visible&=(render[:,:,0]<95)&(np.indices(visible.shape)[0]<567)&(abs(np.indices(visible.shape)[1]-384)<221)
    if i==2:
        # Restrict to the wrapped upper cloth, excluding the hanging panel.
        center=visible[:,340:430].mean(1)>.65
        levels=np.where(center & (Y<530))[0]
        bottom=levels.max() if len(levels) else py.max()
    else:bottom=py.max()
    t=np.clip((py-py.min())/max(1,bottom-py.min()),0,1)
    yy=span[0]+t*(span[1]-span[0]);xx=np.interp(yy,np.arange(len(sl)),sl)+frac*np.interp(yy,np.arange(len(sl)),sr-sl)
    src=art['colour'+str(i)]
 # Account for smooth studio illumination and correct the disagreement in the
 # scale of the folds. Target detail is calculated at actual texture resolution.
 pos=np.dstack([xx,yy,oldx,oldy]);w=np.maximum(0,np.cos(az-np.deg2rad(angle)))**18
 if k=='front':w*=2.4
 if k=='rear':w*=3
 targets.append((src,render,np.concatenate([pos,w[:,:,None]],axis=2),k))
atlas=np.array(Image.open(d/'five-view-indigo.png').convert('RGB'));H,W,_=atlas.shape;M=4*W//5
for j in range(0,H,36):
 yy,xx=np.mgrid[j:min(j+36,H),:M];U=xx/(M-1)*320;V=(1-yy/(H-1))*174
 tot=np.zeros(U.shape);corr=np.zeros((*U.shape,3))
 for src,render,pos,k in targets:
    m=np.concatenate([pos,pos[:,:1]],axis=1)
    sx,sy,ox,oy,w=sample(m,U,V).transpose(2,0,1)
    paint=sample(src,sx,sy);was=sample(render,ox,oy)
    # Require actual indigo evidence on both sides. Do not feed gray backdrop
    # or skin into the dye at the silhouetted edge.
    seen=ease((was[:,:,2]-was[:,:,0]-3)/12)*ease((115-was[:,:,0])/20)
    change=np.clip(paint*[.99,.99,.98]-was,-50,42)
    w*=seen
    corr+=w[:,:,None]*change;tot+=w
 raw=atlas[j:j+len(yy),:M].astype(float)
 gate=ease((raw[:,:,2]-raw[:,:,0]-2)/9)
 atlas[j:j+len(yy),:M]=np.round(np.clip(raw+gate[:,:,None]*.79*corr/np.maximum(.78,tot[:,:,None]),1,252))
delta=grid-base;delta[-1]=0
np.savez_compressed(d/'slope-turns.npz',delta=delta.astype('f'))
Image.fromarray(atlas).save(d/'slope-indigo.png')
print('Maximum native displacement',float(abs(delta).max()),'panel root',float(abs(delta[0,82:93]).max()))
