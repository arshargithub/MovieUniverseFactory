"""Reconstruct smooth crown sections and bake the actual views onto the resulting surface."""
from fit_controls import *
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter, distance_transform_edt,binary_erosion
from ctypes import CDLL,c_void_p
s=174.82
base=np.load(next(Path('.runtime/factory-native').glob('*268-bias567-dress/worn-surface.npz')))['grid'].astype(float)
F,L,_,_=control();source=np.load(D/'turn-pigments.npz');seam=np.array(Image.open(D/'visible-warp.png').convert('RGB'))
def ease(v):v=np.clip(v,0,1);return v*v*(3-2*v)
def read(m):
 def at(y):
    p=np.flatnonzero(m[y]);return [p.min(),p.max()]
 return np.array([at(int(np.clip(j,56,377))) for j in heights])
heights=np.array([54.,62,79,108,146,195,244,292,339,380])
f=read(F);q=read(L);C,S=.848048,.529919
# Sparse control stations represent the form. An antialiased paint notch is not
# a new layer of fabric. The cross-section tends smoothly to a pinched forward point.
cx=(f[:,0]+f[:,1])/2-384;cy=(C*cx-((q[:,0]+q[:,1])/2-384))/S-.1712*s
rx=(f[:,1]-f[:,0])/2;ry=np.array([0,50,96,133,163,180,192,191,176,148],float)
cx[0]=-9;cy[0]=-149;rx[0]=.25;ry[0]=.5
# No local reversal of the crest centre into the empty top. Larger height
# sections ease toward the nape; cap centre lies toward the forehead.
cx=np.array([-9,-12,-14,-17,-21,-24,-28,-30,-30,-26.])
cy=np.array([-148,-116,-89,-67,-52,-34,-25,-19,-9,0.])
shear=np.array([.13,.14,.15,.13,.10,.055,.025,0,-.04,-.06])
def interp(arr,X):return PchipInterpolator(np.sqrt(heights-54),arr)(np.sqrt(np.maximum(0,np.clip(X,54,380)-54)))
start=51;ys=384-s*(base[start,:,2]-.06);rxx=interp(rx,ys);ryy=interp(ry,ys);cx0=interp(cx,ys);cy0=interp(cy,ys);rho=interp(shear,ys)
sn=(s*base[start,:,0]-cx0)/rxx;co=(rho*sn-(s*base[start,:,1]-cy0)/ryy)/np.sqrt(1-rho**2)
az=np.unwrap(np.arctan2(sn,co));az=gaussian_filter1d(np.r_[az[-25:]-2*np.pi,az,az[:25]+2*np.pi],4)[25:-25]
t=np.clip((np.arange(175)-start)/(174-start),0,1)[:,None];py=54.2+(ys-54.2)*(1-t)**1.32
ax=interp(cx,py);ay=interp(cy,py);rr=interp(rx,py);rk=interp(ry,py);rh=interp(shear,py)
new=np.dstack([(ax+rr*np.sin(az))/s,(ay+rk*(rh*np.sin(az)-np.sqrt(1-rh**2)*np.cos(az)))/s,.06+(384-py)/s])
w=ease(t/.48);grid=base+w[:,:,None]*(new-base)
# Preserve the positive vertical slope at the shoulder of every section.
# Only the lateral fit needs a blend.
grid[start:,:,2]=new[start:,:,2]
# Derive the UV colour from each camera only where its rays actually see the cloth.
angles=[0,-32,-90,90,180];native=[];img=[];mask=[];weights=[];coord=[]
u,v=np.mgrid[:174,:320];a=(u*320+v).ravel();b=(u*320+(v+1)%320).ravel()
tri=np.stack([np.column_stack([a,b,b+320]),np.column_stack([a,b+320,a+320])],axis=1).reshape(-1,3).astype('i')
proj=CDLL('/private/tmp/mf567-fit.dylib').project;ptr=lambda a:a.ctypes.data_as(c_void_p)
g=grid;x,y,z=g.transpose(2,0,1);azimuth=np.arctan2(x,-(y+.08))
original,hero=refs();hero_rgb=np.array(hero,float);positive=np.load(D/'affine-dye-constraints.npz')['hero'].astype(float)
# Keep painted sky out even when its hue overlaps indigo. The brightest cobalt
# samples near the silhouette are backdrop, not warp.
bad=(positive[:,:,1]>52)|(positive[:,:,2]-positive[:,:,0]>46)
yi,xi=distance_transform_edt(bad,return_distances=False,return_indices=True);positive[bad]=positive[yi[bad],xi[bad]]
for deg,idx in zip(angles,[0,-1,3,1,2]):
    a=np.deg2rad(deg);co,si=np.cos(a),np.sin(a)
    px=384+s*(co*(x+.000445)+si*(y+.1712))
    py=384-s*(.999861*(z-.06)+.01666*(-si*(x+.000445)+co*(y+.1712)))
    depth=s*(si*x-co*y+.01666*z);q=np.ascontiguousarray(np.stack((px,py,depth),axis=2).reshape(-1,3))
    zbuf=np.full((768,768),-1e6,'f');ids=np.full((768,768),-1,'i');proj(ptr(q),ptr(tri),len(tri),0,ptr(zbuf),ptr(ids),768,768)
    yi=np.rint(py).clip(0,767).astype(int);xi=np.rint(px).clip(0,767).astype(int);gap=np.maximum(0,zbuf[yi,xi]-depth)
    visible=gaussian_filter(1-ease((gap-2)/7),(1.15,1.15),mode=('nearest','wrap'))
    if idx==-1:
        xx=px;yy=py+40*np.clip((300-py)/246,0,1);art=positive
    elif idx==0:xx=px;yy=py;art=source['front']
    else:
        art=source['colour'+str(idx)];sl,sr=source['bounds'+str(idx)];y0,y1=source['span'+str(idx)]
        silhouette=ids>=0;good=np.flatnonzero(silhouette.sum(1)>6);low,high=np.percentile(px,[.02,99.98])
        xx=sl[y0:y1].min()+(px-low)/(high-low)*(sr[y0:y1].max()-sl[y0:y1].min())
        yy=y0+np.clip((py-good[0])/(good[-1]-good[0]),.004,.995)*(y1-y0)
        if idx==2:
            c=np.arange(768);left=gaussian_filter1d(np.interp(c,good,silhouette.argmax(1)[good]),5);right=gaussian_filter1d(np.interp(c,good,767-silhouette[:,::-1].argmax(1)[good]),5)
            t1=np.clip((px-left[yi])/np.maximum(4,right[yi]-left[yi]),.018,.982);ll=np.interp(yy,np.arange(len(sl)),sl);rr=np.interp(yy,np.arange(len(sr)),sr);xx=ll+(rr-ll)*t1
    w0=np.maximum(0,np.cos(azimuth-a))**7
    if idx==-1:w0*=1.45
    if idx==0:w0*=1.45
    # On surfaces facing away from the lens, never borrow its silhouette colour.
    weights.append(w0*visible);coord.append(np.stack([xx,yy],axis=2));img.append(art)
H,W=seam.shape[:2];M=4*W//5
def sample(q,x,y):return np.stack([map_coordinates(q[:,:,j],[y,x],order=1,mode='nearest') for j in range(q.shape[2])],axis=-1)
maps=np.stack([np.dstack([co,wt]) for co,wt in zip(coord,weights)]);maps=np.concatenate([maps,maps[:,:,:1]],axis=2)
atlas=seam.copy()
for i in range(0,H,32):
 v,u=np.mgrid[i:min(H,i+32),:M];inc=1-ease((v/(H-1)-.49)/.28)
 color=np.zeros(v.shape+(3,));total=np.zeros_like(v,float)
 for j,art in enumerate(img):
    xx,yy,w=sample(maps[j],u/(M-1)*320,(1-v/(H-1))*174).transpose(2,0,1)
    rgb=sample(art,xx,yy);color+=w[:,:,None]*rgb;total+=w
 old=atlas[i:i+len(v),:M].astype(float);color=color/np.maximum(.001,total[:,:,None])*[.86,.81,.78]+.8
 trust=ease(total/.20)*inc
 warm=(old[:,:,0]>old[:,:,2]+8)&(old[:,:,0]>60);trust[warm]=0
 atlas[i:i+len(v),:M]=np.round(old+(color-old)*trust[:,:,None]).clip(0,255)
Image.fromarray(atlas).save(D/'seated-indigo.png')
# Add relief from the low-frequency physical warp of this very same surface.
vv,uu=np.meshgrid(np.linspace(H-1,0,175),np.arange(320)/320*.8*W,indexing='ij')
lum=map_coordinates(atlas.astype(float)@[.23,.59,.18],[vv,uu],order=1)
signal=gaussian_filter(lum,(2,1.5),mode=('nearest','wrap'))-gaussian_filter(lum,(8,5),mode=('nearest','wrap'))
ng=np.cross(np.roll(grid,-1,axis=1)-np.roll(grid,1,axis=1),np.gradient(grid,axis=0));ng/=np.maximum(1e-8,np.linalg.norm(ng,axis=2,keepdims=True));ng*=np.where(np.sum(ng*(grid-[0,-.08,.60]),axis=2)>0,1,-1)[:,:,None]
amount=.031*np.tanh(signal/6.0)*ease((np.arange(175)[:,None]-48)/36)*(1-ease((np.arange(175)[:,None]-164)/10))
grid+=ng*amount[:,:,None];np.savez_compressed(D/'seated-volume.npz',grid=grid.astype('f'))
