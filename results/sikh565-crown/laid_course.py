"""Design the boundaries of a real overlying cloth turn from painted fold paths."""
from sources import *
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import CubicSpline
saved=np.load('.runtime/factory-native/sikh552-rider-face-turban-c243-shell565-dress/crown-shell-readback.npz')
base=saved['radial'].astype(float);origin=np.array([0.,-.08,.57]);rays=base-origin
radii=np.linalg.norm(rays,axis=2);rays/=radii[:,:,None]
form=origin+rays*(radii+np.load(d/'fair-radial.npy'))[:,:,None]
basis=np.array([.848048,-.529919,0]);up=np.array([.008831,.014132,.999861]);eye=np.cross(basis,up)
center=form+np.array([.000445,.1712,-.06])
sx=384+174.82*(center@basis);sy=384-174.82*(center@up)
norm=np.cross(np.roll(form,-1,axis=1)-np.roll(form,1,axis=1),np.gradient(form,axis=0));nn=np.linalg.norm(norm,axis=2)
visible=(norm@eye>nn*.07)&(np.indices(nn.shape)[0]>1)
good=np.flatnonzero(visible.ravel());coords=np.column_stack([sx.ravel()[good],sy.ravel()[good]])
tree=cKDTree(coords)
# The prominent outer lap runs from behind the temple to the front of the
# summit. The two strokes are the upper and lower edge of that single cloth.
strokes=[[(183,430),(177,397),(188,366),(206,337),(232,300),(262,268),(291,237),(320,209),(354,174),(385,145),(421,121),(447,105)],
         [(245,444),(260,422),(285,397),(311,369),(339,340),(370,306),(398,278),(423,251),(447,224),(463,197),(475,166),(480,137),(478,115)]]
vertices=[]
for line in strokes:
 pts=[]
 for x,y in line:
  dist,ix=tree.query([x,y],k=12)
  cand=good[ix[dist<dist[0]+1.4]]
  pick=cand[np.argmax((form.reshape(-1,3)[cand]-origin)@eye)]
  pts.append(rays.reshape(-1,3)[pick])
 vertices.append(np.array(pts))
# Fit the plane of a turn in direction space. An exact constant latitude is
# unnecessary: recover the observed local drape using smooth edge corrections.
group=vertices[0].mean(0);group2=vertices[1].mean(0)
arr=np.vstack([vertices[0]-group,vertices[1]-group2]);_,_,vh=np.linalg.svd(arr)
normal=vh[-1]
if np.dot(normal,group2-group)<0:normal=-normal
u=group-normal*np.dot(normal,group);u/=np.linalg.norm(u);v=np.cross(normal,u)
def circle_angle(p):return np.arctan2(p@v,p@u)
def angular_height(p):return np.arcsin(np.clip(p@normal,-1,1))
angles=[np.unwrap(circle_angle(p)) for p in vertices];heights=[angular_height(p) for p in vertices]
# Continue each traced edge beyond its visible endpoints onto the back of the
# wrapped head; the return sinks below the adjacent cotton at both ends.
phase=np.linspace(min(a.min() for a in angles)-.86,max(a.max() for a in angles)+1.02,241)
bounds=[]
for a,h in zip(angles,heights):
 ix=np.argsort(a);a=a[ix];h=h[ix]
 est=np.interp(phase,a,h)
 extrap=np.clip((a.min()-phase)/.9,0,1)+np.clip((phase-a.max())/.92,0,1)
 est=(1-extrap)*est+extrap*np.median(h)
 bounds.append(gaussian_filter1d(est,3.7))
# Prevent a screen-space cusp at the very top from twisting the two selvages.
a,b=bounds;width=np.maximum(.12,b-a);center=(a+b)/2
a=center-width*.5;b=center+width*.5
across=np.linspace(0,1,31)
lat=a[:,None]+(b-a)[:,None]*across
directions=(u[None,None,:]*np.cos(phase)[:,None,None]+v[None,None,:]*np.sin(phase)[:,None,None])*np.cos(lat)[:,:,None]+normal*np.sin(lat)[:,:,None]
pos=np.linspace(0,1,len(phase));xp=(phase-angles[0].min())/(angles[0].max()-angles[0].min())
np.savez_compressed(d/'laid-course.npz',directions=directions.astype('f'),phase=phase.astype('f'),source_interval=[min(a.min() for a in angles),max(a.max() for a in angles)])
print('radians, painted longitude intervals',[(round(x.min(),2),round(x.max(),2)) for x in angles],'width',width.min(),width.max())
from scipy.ndimage import map_coordinates
ink=np.load(d/'indigo-guide.npz')['donor'].astype(float)
row,col=np.mgrid[:1300,:256];ph=phase[0]+row/1299*(phase[-1]-phase[0])
edge_xy=[]
for ang,stroke in zip(angles,strokes):
 ix=np.argsort(ang);a=ang[ix];s=np.array(stroke)[ix]
 # Hidden return uses a continuation of the same warp threads. Reflect the
 # sample back inside the photographed portion before its grazing endpoints.
 lo,hi=a[1],a[-2];L=hi-lo
 pp=lo+L-np.abs((ph-lo)%(2*L)-L)
 edge_xy.append((np.interp(pp,a,s[:,0]),np.interp(pp,a,s[:,1])))
t=col/255
sx=(1-t)*edge_xy[0][0]+t*edge_xy[1][0];sy=(1-t)*edge_xy[0][1]+t*edge_xy[1][1]
px=np.stack([map_coordinates(ink[:,:,c],[sy,sx],order=1,mode='nearest') for c in range(3)],axis=2)
across=.95+.075*np.exp(-((t-.97)/.056)**2)-.10*np.exp(-((t-.06)/.05)**2)
px*=across[:,:,None]
Image.fromarray(px.clip(0,255).round().astype('uint8')).save(d/'laid-indigo.png')
