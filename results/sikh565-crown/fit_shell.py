"""Fit a smooth radial control field to both visible contours of the seated native crown."""
from sources import d,view
import numpy as np
from scipy.ndimage import gaussian_filter,gaussian_filter1d
from scipy.spatial import cKDTree
from PIL import Image
import json
base=np.load('.runtime/factory-native/sikh552-rider-face-turban-c243-shell565-dress/crown-shell-readback.npz')['radial'].astype(float)
org=np.array([0.,-.08,.57]);rad=base-org
length=np.linalg.norm(rad,axis=2);ray=rad/length[:,:,None]
rows,cols=np.mgrid[:175,:320]
def ease(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
foot=ease(rows/20)
# The controls live on the unit sphere, so the shape remains smooth across
# the UV seam and at the pole. They change only radial depth.
controls=ray[np.array([15,45,75,104,130,152,167])[:,None],np.arange(0,320,24)[None,:]].reshape(-1,3)
controls=np.vstack([controls,[0,0,1]])
pts=ray.reshape(-1,3)
w=np.exp((pts@controls.T-1)/.042)
w/=w.sum(1,keepdims=True);w*=foot.ravel()[:,None]
guide=np.load(d/'edges.npz')
sample_x=np.arange(179.,533.,10.)
sample_y=np.arange(294.,470.,10.)
views=[]
for label,deg,sign in [('left',32,1),('right',36,-1),('front',0,1)]:
 co,si=np.cos(np.deg2rad(deg)),np.sin(np.deg2rad(deg))
 basis=np.array([sign*co,-si,0]);up=np.array([sign*si*.01666,co*.01666,.999861])
 img=view(243,label,'shell565')
 if sign<0:img=img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 rgb=np.asarray(img,float);mask=np.linalg.norm(rgb-rgb[:,10:11],axis=2)>18
 ttop=gaussian_filter1d(mask.argmax(0).astype(float),2)
 trear=gaussian_filter1d(mask.argmax(1).astype(float),2)
 right=767-gaussian_filter1d(mask[:,::-1].argmax(1).astype(float),2)
 views.append((label,basis,up,ttop,trear,right))
# Restore a small number of directional creases across the otherwise smooth
# shell. Keep them broad near the grazing edge and feather them over the crest.
offset=np.zeros_like(length);total=np.zeros_like(length)
for name,basis,up,tt,lr,rgt in views[:2]:
 center=base+np.array([.000445,.1712,-.06])
 px=384+174.82*(center@basis);py=384-174.82*(center@up)
 a=np.interp(py,[81,96,130,166,206,250,296,341,390,437,467],[470,454,414,368,321,272,226,192,168,169,195])
 b=np.interp(py,[84,103,130,161,202,244,288,334,376,420,454,478],[509,489,475,454,426,390,346,303,264,233,215,215])
 u=(px-a)/np.maximum(31,b-a)
 eye=np.cross(basis,up)
 if name=='right':eye*=-1
 exposed=ease(((ray@eye)+.03)/.77)
 lip=np.zeros_like(offset)
 for pos,amp in [(0,.059),(1,.046),(-.83,.026)]:
  t=u-pos;lip+=amp*(ease((t+.76)/.68)*(1-ease((t+.02)/.13))-.39*np.exp(-((t-.12)/.11)**2))
 env=exposed*ease((py-75)/27)*ease((484-py)/30)
 offset+=env*lip;total+=env
offset=gaussian_filter(offset/np.maximum(total,1),(.95,1.5),mode=('nearest','wrap'))*foot
# Linearise the measured silhouette at freshly chosen supporting vertices each
# iteration. A baseline raster bias removes the partial-pixel vertex/raster offset.
def screen(form,basis,up):
 f=form.reshape(-1,3)+np.array([.000445,.1712,-.06])
 return 384+174.82*f@basis,384-174.82*f@up
checks=[]
for name,basis,up,top0,back0,rt in views:
 xs,ys=screen(base,basis,up)
 if name=='front':
  for y in np.arange(168.,363.,12.):
   for sign,edge in [(1,back0),(-1,rt)]:
    target=np.interp(y,np.arange(768),edge)+sign*4*np.exp(-((y-231)/65)**2)
    checks.append((name,basis,up,'x',y,target,np.interp(y,np.arange(768),edge),sign,.55))
 else:
  for x in sample_x:
   target=np.interp(x,np.arange(768),guide['top_source'])
   checks.append((name,basis,up,'y',x,target,np.interp(x,np.arange(768),top0),1,1 if name=='left' else .66))
  for y in sample_y:
   target=np.interp(y,np.arange(768),guide['rear_source'])
   checks.append((name,basis,up,'x',y,target,np.interp(y,np.arange(768),back0),1,1 if name=='left' else .62))
def edge_vertex(coords,axis,v,sign):
 x,y=coords
 pos,out=(x,y) if axis=='y' else (y,x)
 score=sign*out+2.6*abs(pos-v)
 return int(np.argmin(score))
def project(form):
 return {v[0]:screen(form,v[1],v[2]) for v in views}
initial=project(base);initial_values=[]
for name,basis,up,axis,v,dst,start,sgn,weight in checks:
 xy=initial[name];idx=edge_vertex(xy,axis,v,sgn)
 initial_values.append(xy[axis=='y'][idx])
coef=np.zeros(len(controls));regularizer=19
for iteration in range(9):
 form=org+ray*(length+offset+(w@coef).reshape(175,320))[:,:,None]
 renders=project(form);A=[];B=[]
 for i,(name,basis,up,axis,v,dst,start,sgn,weight) in enumerate(checks):
  xy=renders[name];idx=edge_vertex(xy,axis,v,sgn)
  target=dst-start+initial_values[i]
  val=xy[axis=='y'][idx];dv=np.dot(pts[idx],-up if axis=='y' else basis)*174.82
  A.append(weight*dv*w[idx]);B.append(weight*(target-val))
 A=np.array(A);B=np.array(B)
 c=np.linalg.solve(A.T@A+np.eye(len(coef))*regularizer**2,A.T@B-.46*regularizer**2*coef)
 coef=np.clip(coef+.65*c,-.18,.19)
disp=offset+(w@coef).reshape(175,320)
np.save(d/'fair-radial.npy',disp.astype('f'),allow_pickle=False)
print('Radial depth interval',round(disp.min(),3),round(disp.max(),3),'median neighbour slope',float(np.median(abs(np.diff(disp,axis=0)))))
