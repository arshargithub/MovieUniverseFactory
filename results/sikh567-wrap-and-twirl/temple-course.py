"""Fit the turned end in three dimensions from projected frontal and oblique landmarks."""
from fit_controls import *
d=np.load(next(Path('.runtime/factory-native').glob('*261-fitread567-dress/fit-readback.npz')))
g=d['grid'][:,:320]+np.load(D/'registered-shell.npz')['delta']
cams=[np.array(json.loads((Path(f'.runtime/factory-native/sikh552-rider-face-turban-c263-settled567-{k}')/'frames.json').read_text())['frames'][0]['camera_matrix']) for k in ['front','left']]
s=768/(3.82*1.15)
knots=np.array([[31,266,473,233],[39,247,461,210],[47,237,453,202],[55,231,450,201],[64,228,451,208],[72,233,458,214],[80,241,471,229],[88,250,484,245],[93,256,491,257],[98,255,472,264],[105,246,439,270],[113,248,402,280],[120,256,369,304]],float)
A=np.stack([cams[0][:3,0],-cams[0][:3,1],cams[1][:3,0]])
offset=np.array([-cams[0][:3,3]@A[0],-cams[0][:3,3]@A[1],-cams[1][:3,3]@A[2]])
from scipy.interpolate import PchipInterpolator
cols=np.arange(320);idx=np.arange(31,121)
target=np.zeros((320,3));target[idx]=((PchipInterpolator(knots[:,0],knots[:,1:],axis=0)(idx)-384)/s-offset)@np.linalg.inv(A).T
np.savez(D/'temple-course.npz',target=target)
# Sample the interior of the original portrait at matched height along each column.
# This avoids smearing a flat nearest-edge pixel across the turned fabric.
ref=refs()[1];rm=control()[1];cm=view(263,'left','settled567')
rr=np.asarray(cm,float);mask=blue(cm)&(np.linalg.norm(rr-rr[:,10:11],axis=2)>17)
mask[:,0:137]=False;mask[:,570:]=False;mask[494:]=False
def bounds(m):
 x=np.arange(768);top=np.argmax(m,axis=0).astype(float);low=767-np.argmax(m[::-1],axis=0).astype(float)
 good=(m.sum(axis=0)>5)&(x>140)&(x<565)
 return [gaussian_filter1d(np.interp(x,x[good],v[good]),2) for v in [top,low]]
ct,cb=bounds(mask);rt,rb=bounds(rm)
atlas=np.array(Image.open(D/'registered-cotton.png').convert('RGB'))
hero=np.load(D/'dyes.npz')['hero'].astype(float);H,W=atlas.shape[:2];M=4*W//5
g=np.concatenate([g,g[:,:1]],axis=1)
def sample(q,x,y):return np.stack([map_coordinates(q[:,:,j],[y,x],order=1,mode='nearest') for j in range(3)],axis=-1)
def ease(v):t=np.clip(v,0,1);return t*t*(3-2*t)
for i in range(0,H,48):
 v,u=np.mgrid[i:min(i+48,H),:M];x,y,z=sample(g,u/(M-1)*320,(1-v/(H-1))*174).transpose(2,0,1)
 angle=np.abs(np.arctan2(x,-(y+.08)));hx=384+s*(.848048*(-np.abs(x)+.000445)-.529919*(y+.1712))
 hy=384-s*(.999861*(z-.06)+.01666*(y+.1712))
 xc=np.clip(hx,148,554);ix=xc.astype(int)
 t=np.clip((hy-ct[ix])/np.maximum(1,cb[ix]-ct[ix]),.012,.981)
 sy=rt[ix]*(1-t)+rb[ix]*t;sy=np.where(sy<300,300+(sy-300)*(206/246),sy)
 new=sample(hero,xc,sy)
 w=ease((angle-.70)/.45)*(1-ease((angle-2.53)/.39))*ease((hy-119)/116)
 old=atlas[i:i+len(v),:M].astype(float);w*=ease((old[:,:,2]-old[:,:,0]+2)/12)
 atlas[i:i+len(v),:M]=np.round(old+w[:,:,None]*(new*.88+1-old)).clip(0,255)
Image.fromarray(atlas).save(D/'temple-indigo.png')
