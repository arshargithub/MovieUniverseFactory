"""Compare the measured lip surface on both orthographic cameras with the side profile."""
from fit_controls import *
from ctypes import CDLL,c_void_p
s=768/(3.82*1.15)
def cam(k):return np.array(json.loads(next(Path('.runtime/factory-native').glob('*c277-twirlgrain567-'+k+'/frames.json')).read_text())['frames'][0]['camera_matrix'])
f,p=cam('front'),cam('profile')
def project(x,c):
 q=(x-c[:3,3])@c[:3,:3]*s
 return np.ascontiguousarray(np.stack([384+q[...,0],384-q[...,1],q[...,2]],axis=-1))
def world(x,y,z):
 return f[:3,3]+np.stack((x-384,384-y,z),axis=-1)@f[:3,:3].T/s
fit=np.load(next(Path('.runtime/factory-native').glob('*261-fitread567-dress/fit-readback.npz')))
native=project(fit['skin'],f);tri=np.ascontiguousarray(fit['faces'].astype('i'));depth=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i')
ptr=lambda a:a.ctypes.data_as(c_void_p)
CDLL('/private/tmp/mf567-fit.dylib').project(ptr(native),ptr(tri),len(tri),0,ptr(depth),ptr(ids),768,768)
path=np.load(D/'reference-curls.npz')['right'].copy();x,y=path.T
z=depth[y.astype(int),x.astype(int)]
print('Right-ward lip surface in the side camera:',project(world(x,y,z),p)[:,:2].round(1).tolist())
# Source profile coordinates translated using nostril base and lip, without stretching the image.
source_pts=np.array([[56,407],[63,410],[73,413],[84,421],[97,429],[111,438],[125,441],[133,436],[136,427],[132,421]],float)
# Anchor target nose base x~208 and mouth centre y~454 vs x69, y445 in side art.
print('Desired source side path', (source_pts+[139,15]).round(1).tolist())
np.savez_compressed(D/'profile-curl-surface.npz',depth=depth[396:482,266:501],camera=p,source_xy=source_pts,front=f)
