"""Design a three-dimensional folded course on the clean outward-facing shell."""
from sources import *
from scipy.ndimage import gaussian_filter1d,map_coordinates,gaussian_filter
from scipy.spatial import cKDTree
data=np.load('.runtime/factory-native/sikh552-rider-face-turban-c243-shell565-dress/crown-shell-readback.npz')
points=data['radial'].astype(float);old=data['original'].astype(float)
origin=np.array([0,-.08,.57])
ray=points-origin;ray/=np.linalg.norm(ray,axis=2,keepdims=True)
def ease(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
rr,cc=np.mgrid[:175,:320]
feet=ease(rr/12)
guide=np.load(d/'edges.npz')
axis=np.arange(768)
def edge(img):
 a=np.asarray(img).astype(float);mask=np.linalg.norm(a-a[:,10:11],axis=2)>19
 return gaussian_filter1d(mask.argmax(axis=0).astype(float),1.4),gaussian_filter1d(mask.argmax(axis=1).astype(float),1.4)
rhs=np.zeros_like(rr,dtype=float);lhs=np.zeros_like(rhs);fold=np.zeros_like(rhs);tot=np.zeros_like(rhs)
for k,angle,side in [('left',32,1),('right',36,-1)]:
 co,si=np.cos(np.deg2rad(angle)),np.sin(np.deg2rad(angle))
 basis=np.array([side*co,-si,0]);up=np.array([side*si*.01666,co*.01666,.999861])
 center=points+np.array([.000445,.1712,-.06])
 px=384+174.82*(center@basis);py=384-174.82*(center@up)
 dt=174.82*(ray@basis);dv=-174.82*(ray@up)
 img=view(243,k,'shell565')
 if side<0:img=img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
 top,low=edge(img);edge0=np.interp(px,axis,top);tar=np.interp(px,axis,guide['top_source'])
 grad=np.interp(px,axis,np.gradient(gaussian_filter1d(guide['top_source'],3)))
 wd=ease((px-154)/25)*ease((547-px)/24)*(1-ease((py-edge0-2)/36))
 deriv=dv-grad*dt
 rhs+=wd*deriv*np.clip(tar-edge0,-17,23);lhs+=wd*deriv**2
 edge0=np.interp(py,axis,low);tar=np.interp(py,axis,guide['rear_source'])
 grad=np.interp(py,axis,np.gradient(gaussian_filter1d(guide['rear_source'],2.2)))
 wd=ease((py-260)/38)*ease((480-py)/17)*(1-ease(abs(px-edge0)/37))
 deriv=dt-grad*dv
 rhs+=wd*deriv*np.clip(tar-edge0,-17,23);lhs+=wd*deriv**2
 # Cross-section of a wide fabric run, with a broad rising face, a crisp
 # rolled edge and a setback to the lower run. Distances are in source pixels.
 main=np.interp(py,[80,96,118,152,197,239,277,322,366,407,443,474],
                  [470,454,425,383,331,283,241,207,180,163,169,202])
 second=np.interp(py,[84,103,130,161,202,244,288,334,376,420,454,478],
                    [509,489,475,454,426,390,346,303,264,233,215,215])
 a=(px-main)/np.maximum(25,second-main)
 # Extend the same twist around the opposite temple while maintaining the hand
 # of the crossover at the forehead. Long runs start at the actual painted crest.
 bias=ease((-(side*si*points[:,:,0]+co*(points[:,:,1]+.1))+.16)/.67)
 env=ease((py-75)/23)*ease((485-py)/26)*bias
 lip=np.zeros_like(rhs)
 for pos,amp in [(0,.098),(1,.067),(-.83,.042)]:
  u=a-pos
  lip+=amp*(ease((u+.78)/.73)*(1-ease((u+.015)/.073))) - amp*.45*np.exp(-((u-.075)/.102)**2)
 # Press a shallower facet from ridge to ridge, with the positive lap
 # standing proud enough to catch the key light at the crown and nape.
 lip-=.044*np.maximum(0,np.sin(np.pi*np.clip(a,0,1)))**1.25
 fold+=env*lip;tot+=env
delta=np.clip(rhs/(lhs+200),-.13,.145)+fold/np.maximum(1,tot)
delta*=feet
np.save(d/'radial-laps.npy',delta.astype('f'),allow_pickle=False)
# Pull the original worn map onto the new radial parameterisation. Nearest
# angular neighbours preserve forehead height even where the old 3D surface
# briefly folded back on itself. Wrap U as an angle through the rear seam.
oldray=old-origin;oldray/=np.linalg.norm(oldray,axis=2,keepdims=True)
dist,idx=cKDTree(oldray.reshape(-1,3)).query(ray.reshape(-1,3),k=5)
w=1/(dist+.001)**2;w/=w.sum(axis=1,keepdims=True)
i,j=np.divmod(idx,320);theta=j*np.pi/160
u=(np.arctan2((w*np.sin(theta)).sum(1),(w*np.cos(theta)).sum(1))/(2*np.pi))%1
v=(w*i).sum(1)/174
u=u.reshape(175,320);v=v.reshape(175,320)
paint=np.load(d/'reverse-cotton.npy').astype(float);hh,ww=paint.shape[:2]
y,x=np.mgrid[:hh,:ww]
uv=np.array([(1-y/(hh-1))*174,x/(ww-1)*320])
def mapped(field):
 return map_coordinates(np.column_stack([field,field[:,0]]),uv,order=1,mode='nearest')
angle=np.arctan2(mapped(np.sin(2*np.pi*u)),mapped(np.cos(2*np.pi*u)))
ox=angle/(2*np.pi)%1*(ww-1);oy=(1-mapped(v))*(hh-1)
donor=np.stack([map_coordinates(paint[:,:,c],[oy,ox],order=1,mode='nearest') for c in range(3)],axis=2)
np.save(d/'rebound-cotton.npy',np.clip(np.rint(donor),0,255).astype('uint8'),allow_pickle=False)
