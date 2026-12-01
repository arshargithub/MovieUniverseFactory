"""Fit the visible contour at each height and back-project registered cloth detail from actual studies."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d,map_coordinates,distance_transform_edt
from PIL import Image
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import control,refs,main,blue
d=Path('results/sikh568-rider');p=Path('results/sikh567-wrap-and-twirl')
base=np.load(p/'seated-volume.npz')['grid'].astype(float);grid=base+np.load(d/'registered-turns.npz')['delta']
art=np.load(p/'turn-pigments.npz')
actual=np.array(Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB'))
front,hero=refs();F,L,_,_=control()
scale=768/(3.82*1.15);rows=np.arange(768)
def ease(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def frame(k):
 a=next(Path('.runtime/factory-native').glob('*c301-registeredturns568-'+k+'/frames.json'))
 return np.array(json.loads(a.read_text())['frames'][0]['camera_matrix'])
def project(grid,cam):
 q=(grid-cam[:3,3])@cam[:3,:3]*scale
 return 384+q[:,:,0],384-q[:,:,1]
def sample(img,x,y):
 return np.stack([map_coordinates(img[:,:,c],[y,x],order=1,mode='nearest') for c in range(img.shape[2])],axis=2)
def bounds(m):
 r=np.arange(len(m));good=m.sum(1)>3
 return np.stack([gaussian_filter1d(np.interp(r,r[good],v[good]),1.9) for v in (m.argmax(1),m.shape[1]-1-m[:,::-1].argmax(1))])
def span(px,py):
 ys=np.arange(max(0,int(py.min())+1),min(768,int(py.max())),2)
 lo=[];hi=[]
 for r in ys:
    x=px[np.abs(py-r)<1.9]
    lo.append(x.min() if len(x) else np.nan);hi.append(x.max() if len(x) else np.nan)
 good=np.isfinite(lo)
 return [gaussian_filter1d(np.interp(rows,ys[good],np.array(e)[good]),2.) for e in (lo,hi)]
cams={k:frame(k) for k in ('front','left','right','rear','profile')}
# Bring the projection of the outside surfaces into agreement with both
# authorized masks. The frontal crest height governs the hero registration.
for itr in range(7):
 for k,mask in [('left',L),('front',F)]:
    camera=cams[k];px,py=project(grid,camera);sl,sr=bounds(mask);nl,nr=span(px,py)
    at=lambda f:np.interp(py,rows,f)
    mid=(at(nl)+at(nr))*.5;t=(px-mid)/np.maximum((at(nr)-at(nl))*.5,15)
    change=np.where(t>0,at(sr)-at(nr),at(sl)-at(nl))
    w=ease((abs(t)-.59)/.37)*ease((py-56)/15)*(1-ease((py-302)/128))*ease(np.arange(175)[:,None]/24)
    # For the hero alone, extend influence well into the nape. Freeze the eye-facing inner edge.
    if k=='left':w*=np.where(t<0,1,.57)
    # Correct mostly depth on the oblique so the frontal width does not oscillate.
    axis=camera[:3,0].copy()
    if k=='left':axis[1]*=2.5
    axis[2]=0;axis/=axis@camera[:3,0]
    grid+=axis[None,None,:]*(np.clip(change,-10,10)*w*.47/scale)[:,:,None]
# The forehead hem must remain close to skin. Ease depth in for the few
# frontal rows that form the lip rather than narrowing all lower cloth.
px,py=project(grid,cams['front']);frontness=np.cos(np.arctan2(grid[:,:,0],-(grid[:,:,1]+.08)))
hem=ease((frontness-.6)/.29)*np.exp(-((py-271)/4.9)**2)*ease((px-273)/40)*ease((482-px)/40)
grid[:,:,1]+=.012*hem
# Remove high-frequency wobble around upper courses, then preserve slower relief.
low=gaussian_filter(grid,(3.7,2.8,0),mode=('nearest','wrap','nearest'))
weight=.48*ease((np.arange(175)[:,None]-24)/42)*(1-ease((np.arange(175)[:,None]-161)/13))
grid+=(low-grid)*weight[:,:,None];grid[-1]=base[-1]
# Map side / rear panels by their actual 2D cloth boundaries, including the
# proportion of cloth below the central crossing. Use source-to-native view priority.
truefront=np.array(front,float);truehero=np.array(hero,float)
hero_index=np.load(p/'affine-dye-constraints.npz')['hero'].astype(float)
def recover_interior(im,mask):
 iy,ix=distance_transform_edt(~mask,return_indices=True,return_distances=False)
 return im[iy,ix]
good=blue(hero)&(np.indices((768,768))[0]<504)
hero_index=recover_interior(truehero,good & (truehero[:,:,1]<70)&(truehero[:,:,2]-truehero[:,:,0]<50))
az=np.arctan2(grid[:,:,0],-(grid[:,:,1]+.08));W=3000;H=1200;M=2400
sources=[];index=np.arange(175)[:,None]
for k,i in [('front',0),('left',-1),('rear',2),('profile',1),('other',3)]:
 cam=cams[k if k!='other' else 'profile'].copy()
 if k=='other':
    cam[:3,3][0]*=-1;cam[:3,0]*=-1;cam[0,1]*=-1;cam[0,2]*=-1;cam[0,0]*=-1
 px,py=project(grid,cam)
 angle={'front':0,'left':-32,'rear':180,'profile':90,'other':-90}[k]*np.pi/180
 # The shape longitude has a variable centre near the crest. Optical direction
 # from each projection is more stable there; smooth angular support across UV.
 raw=np.maximum(.00001,np.cos(az-angle))**12
 if k=='front':raw*=1.9
 if k=='left':raw*=.88
 lowx,highx=span(px,py);nx=np.interp(py,rows,lowx);hx=np.interp(py,rows,highx)
 fraction=np.clip((px-nx)/np.maximum(3,hx-nx),.003,.997)
 if k in ('front','left'):
    mask=F if i==0 else L;sl,sr=bounds(mask)
    yy=py if i==0 else py+40*np.clip((300-py)/246,0,1)
    refy=py
    xx=np.interp(refy,rows,sl)+fraction*np.interp(refy,rows,sr-sl)
    # Preserve exact facial landmark correspondence in the central frontal field.
    if i==0:xx=.85*px+.15*xx
    image=art['front'] if i==0 else hero_index
 else:
    sl,sr=art['bounds'+str(i)];sy,ey=art['span'+str(i)]
    high,lowest=py.min(),py.max()
    yy=sy+np.clip((py-high)/max(1,lowest-high),0,1)*(ey-sy)
    xx=np.interp(yy,np.arange(724),sl)+fraction*np.interp(yy,np.arange(724),sr-sl)
    image=art['colour'+str(i)]
 cc=sample(image,xx,yy)
 # For each camera correct broad painted cloth to the studio's dark indigo;
 # keep shadow contrast and the source's fine fold colour in the same field.
 sources.append((image,np.dstack([xx,yy,raw])))
atlas=np.array(Image.open(d/'registered-indigo.png').convert('RGB'))
for j in range(0,H,40):
 yy,xx=np.mgrid[j:min(j+40,H),:M];U=xx/(M-1)*320;V=(1-yy/(H-1))*174
 tot=np.zeros(U.shape);out=np.zeros((*U.shape,3));winner=np.zeros(U.shape);detail=np.zeros_like(out)
 for image,locations in sources:
    m=np.concatenate([locations,locations[:,:1]],axis=1)
    x,y,w=sample(m,U,V).transpose(2,0,1)
    col=sample(image,x,y)
    tot+=w;out+=col*w[:,:,None];choose=w>winner
    detail[choose]=col[choose];winner=np.maximum(winner,w)
 average=out/np.maximum(.0001,tot[:,:,None])
 purity=ease((winner/np.maximum(.0001,tot)-.48)/.46)
 colour=average+(detail-average)*purity[:,:,None]*.70
 old=atlas[j:j+len(yy),:M].astype(float)
 indigo=ease((old[:,:,2]-old[:,:,0]+1)/12)
 # Neutralize the broad texture-space halo only where the positive cloth
 # actually replaces it. Keep the warm undercloth and its attached tail.
 new=colour*[.80,.80,.77]+.4
 blend=indigo*(.90-.09*ease((V-148)/26))
 atlas[j:j+len(yy),:M]=np.rint(np.clip(old+(new-old)*blend[:,:,None],1,252))
Image.fromarray(atlas).save(d/'five-view-indigo.png')
delta=grid-base;np.savez_compressed(d/'five-view-turns.npz',delta=delta.astype('f'))
print(float(abs(delta).max()))
