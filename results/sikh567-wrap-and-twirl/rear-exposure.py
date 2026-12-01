"""Paint the visible nape from its own reference, using physical occlusion."""
from fit_controls import *
from ctypes import CDLL,c_void_p
from scipy.ndimage import maximum_filter,gaussian_filter
p=next(Path('.runtime/factory-native').glob('*268-bias567-dress'));g=np.load(p/'worn-surface.npz')['grid'].astype(float)
v=g.reshape(-1,3);rr,cc=np.mgrid[:174,:320];a=(rr*320+cc).ravel();b=(rr*320+(cc+1)%320).ravel()
tri=np.stack([np.column_stack([a,b,b+320]),np.column_stack([a,b+320,a+320])],axis=1).reshape(-1,3).astype('i')
cam=np.array(json.loads(next(Path('.runtime/factory-native').glob('*268-bias567-rear/frames.json')).read_text())['frames'][0]['camera_matrix'])
q=(v-cam[:3,3])@cam[:3,:3]*174.82;q[:,0]+=384;q[:,1]=384-q[:,1];q=np.ascontiguousarray(q)
z=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i');ptr=lambda a:a.ctypes.data_as(c_void_p)
CDLL('/private/tmp/mf567-fit.dylib').project(ptr(q),ptr(tri),len(tri),0,ptr(z),ptr(ids),768,768)
surf=ids>=0;yy=np.arange(768);ok=surf.sum(axis=1)>4;allbounds=[gaussian_filter1d(np.interp(yy,yy[ok],b[ok]),4.4) for b in [surf.argmax(axis=1),767-surf[:,::-1].argmax(axis=1)]]
sh=np.load(D/'turn-pigments.npz');rear=sh['colour2'];sl,sr=sh['bounds2'];sy0,sy1=sh['span2'];yn=np.flatnonzero(ok)[[0,-1]]
pix=q[:,:2].round().astype(int).clip(0,767)
# A vertex on the hidden side of the wrap never receives the rear source.
gap=np.maximum(0,z[pix[:,1],pix[:,0]]-q[:,2]).reshape(175,320)
def ease(t):t=np.clip(t,0,1);return t*t*(3-2*t)
vis=gaussian_filter(1-ease((gap-2)/9),(1.4,1.6),mode=('nearest','wrap'));coords=q[:,:2].reshape(175,320,2)
weight=vis*ease((coords[:,:,0]-451)/38)*(1-ease((coords[:,:,1]-284)/47))
arr=np.array(Image.open(D/'bias-indigo.png'));H,W=arr.shape[:2];M=4*W//5
def sample(img,x,y):return np.dstack([map_coordinates(img[:,:,j],[y,x],order=1,mode='nearest') for j in range(img.shape[2])])
maps=np.concatenate([coords,weight[:,:,None]],axis=2);maps=np.concatenate([maps,maps[:,:1]],axis=1)
for start in range(0,H,40):
 v,u=np.mgrid[start:min(start+40,H),:M];x,y,w=sample(maps,u/(M-1)*320,(1-v/(H-1))*174).transpose(2,0,1)
 lo,hi=[np.interp(y,yy,b) for b in allbounds];t=np.clip((x-lo)/np.maximum(7,hi-lo),.014,.979)
 sy=sy0+np.clip((y-yn[0])/(yn[1]-yn[0]),.018,.977)*(sy1-sy0)
 sx=np.interp(sy,np.arange(len(sl)),sl)*(1-t)+np.interp(sy,np.arange(len(sr)),sr)*t
 art=sample(rear,sx,sy)*[.87,.82,.78];old=arr[start:start+len(v),:M].astype(float)
 arr[start:start+len(v),:M]=np.round(old+w[:,:,None]*(art-old)).clip(0,255)
# The hanging length and the tucked end are the same material. Use a long strip
# of continuous warp from the hero's broad diagonal turn to avoid sky at its hem.
art=np.array(refs()[1],float);v,u=np.mgrid[:H,:W-M];t=1-v/(H-1);h=u/(W-M-1)
cx=441-167*t;cy=157+196*t
xx=cx+(h-.5)*29;yy=cy+(h-.5)*22
cloth=sample(art,xx,yy)*[.84,.80,.77];arr[:,M:]=np.round(cloth).clip(0,255)
Image.fromarray(arr).save(D/'visible-warp.png')
