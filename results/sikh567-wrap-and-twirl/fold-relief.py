"""Use the developed cloth's dyed folds as relief guides on its physical exterior."""
from fit_controls import *
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
p=next(Path('.runtime/factory-native').glob('*267-affine567-dress'))
g=np.load(p/'worn-surface.npz')['grid'].astype(float);rgb=np.array(Image.open(p/'angular-cotton.png').convert('RGB'),float)
H,W=rgb.shape[:2];ys=np.linspace(H-1,0,175);xs=np.arange(320)/320*.8*W;yy,xx=np.meshgrid(ys,xs,indexing='ij')
pig=np.stack([map_coordinates(rgb[:,:,k],[yy,xx],order=1) for k in range(3)],axis=2)
x,y,z=g.transpose(2,0,1);theta=np.arctan2(x,-(y+.08));rad=np.hypot(x,y+.08)
def smooth(v,s):return gaussian_filter(v,s,mode=('nearest','wrap'))
# Smooth at *fixed physical height* around the skull, not down a column
# stretching from high forehead to low nape. This retains the fitted lower
# diagonal and removes contour ripples which cross the underlying dyed folds.
angles=np.linspace(-np.pi,np.pi,480,endpoint=False);levels=np.linspace(-.66,2.12,286)
av,zv=np.meshgrid(angles,levels);pts=np.column_stack([1.15*np.cos(theta.ravel()),1.15*np.sin(theta.ravel()),z.ravel()])
query=np.column_stack([1.15*np.cos(av.ravel()),1.15*np.sin(av.ravel()),zv.ravel()])
dist,idx=cKDTree(pts).query(query,k=6)
w=1/np.maximum(dist,.001)**2
radius=(rad.ravel()[idx]*w).sum(axis=1)/w.sum(axis=1);radius=radius.reshape(zv.shape)
field=smooth(radius,(10.5,5.2))
a=np.pad(field,((0,0),(2,2)),mode='wrap')
rr=map_coordinates(a,[(z-levels[0])/(levels[1]-levels[0]),(theta+np.pi)/(2*np.pi)*480+2],order=1,mode='nearest')
row=np.arange(175)[:,None];py=384-174.82*(z-.06)
def ease(t):t=np.clip(t,0,1);return t*t*(3-2*t)
mix=ease((abs(theta)-.48)/.49)*ease((py-130)/94)*(1-ease((py-462)/35))
# The broad dyed planes establish the groove direction. Raised edges are a
# few millimetres of native scale, below the depth of a separate cloth turn.
L=pig@[.23,.60,.17];r=smooth(L,(1.9,1.4))-smooth(L,(10.5,6.4))
relief=.034*np.tanh(r/8.5)*ease(row/8)
delta=(np.clip(rr-rad,-.120,.105)+relief)*mix
# Preserve the exterior trace as the actual lower seam approaches the cheek.
delta*=.63+.37*ease(row/14)
shift=np.dstack([np.sin(theta)*delta,-np.cos(theta)*delta,0*delta])
np.savez_compressed(D/'bias-relief.npz',shift=shift.astype('f'))
# Remove blue sky fringing from the reflected edge of the portrait, using
# the distribution of the actual rear and side indigo, not a constant fill.
atlas=rgb.copy();M=4*W//5;a=atlas[:,:M];r,g,b=a.transpose(2,0,1)
blue=(b-r>3)&(b-g>1);excess=np.maximum(0,(g-r)-.25*(b-r))
bad=blue&(excess>2.8)&(g>24)
from scipy.ndimage import distance_transform_edt
near=distance_transform_edt(bad,return_distances=False,return_indices=True)
a[bad]=a[near[0][bad],near[1][bad]]
warm=(a[:,:,0]>a[:,:,2]*1.15)&(a[:,:,0]>62)&(a[:,:,1]>34)
a[warm]=a[warm]*[.90,.84,.77]
Image.fromarray(atlas.clip(0,255).round().astype('uint8')).save(D/'bias-indigo.png')
