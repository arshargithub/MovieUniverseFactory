"""Correct the two real silhouettes simultaneously. Assign dye using visibility-tested camera rays."""
from pathlib import Path
import json,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,gaussian_filter1d,map_coordinates,distance_transform_edt
from ctypes import CDLL,c_void_p
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import control,refs,main,blue
d=Path('results/sikh568-rider');p=Path('results/sikh567-wrap-and-twirl')
data=np.load(p/'turn-pigments.npz');G=np.load(p/'seated-volume.npz')['grid'].astype(float)
prev=G+np.load(d/'slope-turns.npz')['delta'];grid=prev.copy()
cam={}; photo={}
for k in ['front','left','right','profile','rear']:
 folder=next(Path('.runtime/factory-native').glob('*c303-napeslope568-'+k))
 cam[k]=np.array(json.loads((folder/'frames.json').read_text())['frames'][0]['camera_matrix'])
 photo[k]=np.asarray(Image.open(folder/'frame.png').convert('RGB'),float)
def ease(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
def screen(g,c):
 q=(g-c[:3,3])@c[:3,:3]*(768/(3.82*1.15));return np.dstack([384+q[:,:,0],384-q[:,:,1],q[:,:,2]])
rows=np.arange(768);f,l,_,_=control();Z=np.arange(175)[:,None]
def bounds(mask):
 good=mask.sum(1)>4;r=np.arange(len(mask))
 return [gaussian_filter1d(np.interp(r,r[good],v[good]),2.6) for v in [mask.argmax(1),mask.shape[1]-1-mask[:,::-1].argmax(1)]]
def native_mask(k):
 c=photo[k];r,g,b=c.transpose(2,0,1);yy,xx=np.indices(r.shape)
 distance=np.linalg.norm(c-c[:,8:9],axis=2)
 mask=(distance>25)&(xx>100)&(xx<648)&(yy<505)
 if k=='front':mask&=(yy<455)
 return mask
shifts=[]
for k,mask in [('front',f),('left',l)]:
 px,py,_=screen(grid,cam[k]).transpose(2,0,1)
 sl,sr=bounds(mask);nl,nr=bounds(native_mask(k))
 pick=lambda s:np.interp(py,rows,s)
 ratio=(px-.5*pick(nl+nr))/np.maximum(8,.5*pick(nr-nl))
 dl=pick(gaussian_filter1d(sl-nl,6)).clip(-16,16)
 dr=pick(gaussian_filter1d(sr-nr,6)).clip(-14,14)
 w=ease((abs(ratio)-.55)/.40)*ease((py-55)/22)*ease((468-py)/30)
 if k=='left':w*=np.where(ratio<0,1.,.04)
 delta=np.where(ratio<0,dl,dr)*w
 shifts.append(gaussian_filter(delta,(1.8,2.5),mode=('nearest','wrap')))
mat=np.array([cam[k][:2,0] for k in ('front','left')])
xy=np.dstack(shifts)@np.linalg.inv(mat.T)/174.82
grid[:,:,:2]+=xy
# Give the ochre hem a flatter exit into the forehead. The crown/face colour
# boundary is untouched. This displacement fades before the tuck and temple.
px,py,_=screen(grid,cam['front']).transpose(2,0,1)
az=np.arctan2(grid[:,:,0],-(grid[:,:,1]+.08))
w=ease((np.cos(az)-.68)/.23)*ease((px-278)/40)*ease((474-px)/35)*np.exp(-((py-264)/9)**2)
grid[:,:,1]+=.008*w
# The outer turn sits beneath the local ridges at the forehead. Lower
# amplitude relief removes folded-over normals while the cotton retains depth.
soft=gaussian_filter(grid,(2.3,3,0),mode=('nearest','wrap','nearest'))
w=ease((Z-35)/42)*(1-ease((Z-158)/16))*.65
grid+=(soft-grid)*w[:,:,None];grid[-1]=G[-1]
r,c=np.mgrid[:174,:320];a=(r*320+c).ravel();b=(r*320+(c+1)%320).ravel()
tri=np.stack([np.column_stack([a,b,b+320]),np.column_stack([a,b+320,a+320])],1).reshape(-1,3).astype('i')
raster=CDLL('/private/tmp/mf567-fit.dylib').project;ptr=lambda a:a.ctypes.data_as(c_void_p)
def visibility(q):
 z=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i');points=np.ascontiguousarray(q.reshape(-1,3))
 raster(ptr(points),ptr(tri),len(tri),0,ptr(z),ptr(ids),768,768)
 x,y,depth=q.transpose(2,0,1);gap=z[y.round().astype(int).clip(0,767),x.round().astype(int).clip(0,767)]-depth
 v=gaussian_filter(1-ease((gap-1.7)/4),(1,1),mode=('nearest','wrap'))
 return ids>=0,v
def sample(img,x,y):
 return np.stack([map_coordinates(img[:,:,k],[y,x],order=1,mode='nearest') for k in range(img.shape[2])],axis=2)
geo_angle=np.arctan2(grid[:,:,0],-(grid[:,:,1]+.08))
# Use broad angular supports at the very top, where projected meridians converge.
cam['other']=cam['profile'].copy();cam['other'][:3,3][0]*=-1;cam['other'][:3,0]*=-1;cam['other'][0,1]*=-1;cam['other'][0,2]*=-1;cam['other'][0,0]*=-1
src=[]
for k,i,deg in [('front',0,0),('left',-1,-32),('profile',1,88),('rear',2,180),('other',3,-88)]:
 q=screen(grid,cam[k]);x,y,_=q.transpose(2,0,1);m,vis=visibility(q)
 sl,sr=bounds(m)
 t=np.clip((x-np.interp(y,rows,sl))/np.maximum(5,np.interp(y,rows,sr-sl)),.009,.991)
 if k in ('front','left'):
    image=data['front'].astype(float) if k=='front' else np.array(refs()[1],float)
    valid=blue(image)&(image[:,:,1]<75)&(image[:,:,2]-image[:,:,0]<49)
    if k=='left':valid &= np.indices(valid.shape)[0]<505
    # Restrict to the connected crown before extending the edge pixels.
    valid=main(valid)&valid
    iy,ix=distance_transform_edt(~valid,return_indices=True,return_distances=False)
    image=image[iy,ix]
    tt=bounds(f if k=='front' else l)
    sx=np.interp(y,rows,tt[0])+t*np.interp(y,rows,tt[1]-tt[0])
    sy=y if k=='front' else y+40*np.clip((300-y)/246,0,1)
 else:
    image=data['colour'+str(i)]
    low,high=data['span'+str(i)];sxlo,sxhi=data['bounds'+str(i)]
    # Match height to the true back nape, suppressing far-side points behind the neck.
    upper=np.where(m.sum(1)>5)[0][0];lower=np.where(m[:,320:437].sum(1)>54)[0][-1] if k=='rear' else np.where(m.sum(1)>5)[0][-1]
    sy=low+np.clip((y-upper)/max(6,lower-upper),.003,.997)*(high-low)
    sx=np.interp(sy,np.arange(len(sxlo)),sxlo)+t*np.interp(sy,np.arange(len(sxlo)),sxhi-sxlo)
 exposure=ease((np.cos(geo_angle-np.deg2rad(deg))-.15)/.83)**4*vis
 if k=='front':exposure*=2.7
 if k=='rear':exposure*=6.
 # Match coloured warp to actual observable local lighting. Limit compensation,
 # and estimate illumination low-pass so it cannot bake creases into the cloth twice.
 if k in photo:
    oldq=screen(prev,cam[k]);ox,oy,_=oldq.transpose(2,0,1)
    previous_colour=np.asarray(Image.open(d/'slope-indigo.png'),float)
    h,w=previous_colour.shape[:2]
    vv,uu=np.meshgrid(np.linspace(h-1,0,175),np.arange(320)/320*.8*w,indexing='ij')
    previous_uv=sample(previous_colour,uu,vv)
    lit=sample(photo[k],ox,oy)
    ok=vis*ease((lit[:,:,2]-lit[:,:,0]-3)/11)*ease((previous_uv[:,:,2]-previous_uv[:,:,0]-2)/10)
    ratio=(lit+4)/(previous_uv+4)
    def filt(v):return gaussian_filter(v,(5,4),mode=('nearest','wrap'))
    denom=np.maximum(.07,filt(ok))
    response=np.stack([np.clip(filt(ratio[:,:,i].clip(.6,3)*ok)/denom,.82,1.95) for i in range(3)],2)
 else:response=np.full((*x.shape,3),1.25)
 src.append((image,np.dstack([sx,sy,exposure,response])))
old=np.array(Image.open(d/'slope-indigo.png').convert('RGB'))
H,W,_=old.shape;M=4*W//5;atlas=old.copy()
for j in range(0,H,38):
 v,u=np.mgrid[j:min(H,j+38),:M];U=u/(M-1)*320;V=(1-v/(H-1))*174;tot=np.zeros(U.shape);mix=np.zeros((*U.shape,3))
 for image,uv in src:
    table=np.concatenate([uv,uv[:,:1]],axis=1);q=sample(table,U,V)
    tint=sample(image,q[:,:,0],q[:,:,1]);w=q[:,:,2]
    mix+=w[:,:,None]*(tint*.99/q[:,:,3:]);tot+=w
 raw=old[j:j+len(v),:M].astype(float);new=mix/np.maximum(.001,tot[:,:,None])
 gate=ease((raw[:,:,2]-raw[:,:,0]+.5)/9)*ease(tot/.13)
 atlas[j:j+len(v),:M]=np.round(np.clip(raw+(new-raw)*gate[:,:,None],1,250))
# Stay in native material space. The camera is never used to choose a
# shader at playback; every shot uses the same physical surface and texture.
Image.fromarray(atlas).save(d/'sewn-indigo.png')
# Remove ringing across the sectional fit before giving the *actual* weave
# shallow directional relief. The surface coarseness at the back previously
# superimposed a second set of folds on the correctly registered pigment.
fair=gaussian_filter(grid,(6.,4.3,0),mode=('nearest','wrap','nearest'))
strength=ease((Z-3)/23)*(1-ease((Z-159)/15))*(.80+.17*ease((-np.cos(geo_angle)+.2)/1.1))
grid+=(fair-grid)*strength[:,:,None]
vv,uu=np.meshgrid(np.linspace(H-1,0,175),np.arange(320)/320*.8*W,indexing='ij')
colour=sample(atlas.astype(float),uu,vv)
lum=colour@[.25,.59,.16]
ridge=gaussian_filter(lum,(1.6,1.35),mode=('nearest','wrap'))-gaussian_filter(lum,(5.5,4.3),mode=('nearest','wrap'))
norm=np.cross(np.roll(grid,-1,axis=1)-np.roll(grid,1,axis=1),np.gradient(grid,axis=0))
norm/=np.maximum(np.linalg.norm(norm,axis=2,keepdims=True),1.e-8)
norm*=np.where(np.sum(norm*(grid-[0,-.08,.65]),axis=2)>0,1.,-1.)[:,:,None]
relief=.009*np.tanh(ridge/6.5)*ease((colour[:,:,2]-colour[:,:,0])/9)*ease((Z-6)/23)*(1-ease((Z-153)/19))
grid+=norm*relief[:,:,None];grid[-1]=G[-1]
delta=grid-G;np.savez_compressed(d/'sewn-turns.npz',delta=delta.astype('f'))
print('maximum displacement',float(abs(delta).max()))
