"""Dye the wearable wrap from the four real panels, weighted by facing direction.

All sampling remains strictly inside indigo cotton. Row registration uses
smoothed outer extents and a continuous affine interpolation near a tip.
"""
from fit_controls import *
from scipy.ndimage import distance_transform_edt,gaussian_filter
g0=np.load(next(Path('.runtime/factory-native').glob('*261-fitread567-dress/fit-readback.npz')))['grid'][:,:320]
g=g0+np.load(D/'registered-shell.npz')['delta'];col=np.arange(320)
def ease(v):t=np.clip(v,0,1);return t*t*(3-2*t)
change=(np.load(D/'temple-course.npz')['target']-g[0])*(ease((col-30)/9)*(1-ease((col-113)/8)))[:,None]
g+=(1-ease(np.arange(175)/66))[:,None,None]*change[None]
g=np.concatenate([g,g[:,:1]],axis=1)
art=np.array(Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB'),float)
atlas=np.array(Image.open(D/'registered-cotton.png').convert('RGB'));H,W=atlas.shape[:2];M=4*W//5
def sample(q,x,y):return np.stack([map_coordinates(q[:,:,j],[y,x],order=1,mode='nearest') for j in range(3)],axis=-1)
def extents(mask):
 ys=np.arange(len(mask));ok=mask.sum(axis=1)>3
 l=np.argmax(mask,axis=1);r=mask.shape[1]-1-np.argmax(mask[:,::-1],axis=1)
 return (np.flatnonzero(ok)[[0,-1]],*[gaussian_filter1d(np.interp(ys,ys[ok],v[ok]),5) for v in [l,r]])
controls=[]
for idx,ang in [(0,0),(1,np.pi/2),(2,np.pi),(3,-np.pi/2)]:
 im=art[:,543*idx:543*(idx+1)]
 red,green,blue_=im.transpose(2,0,1);mask=main((blue_>red+3)&(blue_>green+1)&(red<138))
 # Shrink the sampling domain by two texels to rule out sky, skin, beard and anti-aliased edge.
 from scipy.ndimage import binary_erosion
 inside=binary_erosion(mask,iterations=2)&(blue_>red+2)&(red<140)
 lookup=distance_transform_edt(~inside,return_distances=False,return_indices=True);im=im[lookup[0],lookup[1]]
 bounds=extents(mask)
 x=384+174.82*(np.cos(ang)*g[:,:,0]+np.sin(ang)*(g[:,:,1]+.1712))
 y=384-174.82*(g[:,:,2]-.06)
 # Compute dense row spans of the real crown. Normalising the row applies
 # the authentic winding to the native head without sampling outside the cloth.
 rows=np.arange(768);xmin=np.full(768,np.nan);xmax=xmin.copy()
 for yy in range(max(0,int(y.min())),min(768,int(y.max()+1))):
    pts=x[abs(y-yy)<2.8]
    if len(pts)>8:xmin[yy],xmax[yy]=np.quantile(pts,[.005,.995])
 ok=np.isfinite(xmin);nz=np.flatnonzero(ok);ny=[nz[0],nz[-1]]
 if idx==0:ny=[55,452]
 native=[gaussian_filter1d(np.interp(rows,rows[ok],v[ok]),7) for v in [xmin,xmax]]
 controls.append((ang,idx,im,bounds,ny,native))
for start in range(0,H,44):
 v,u=np.mgrid[start:min(start+44,H),:M];x,y,z=sample(g,u/(M-1)*320,(1-v/(H-1))*174).transpose(2,0,1)
 angle=np.arctan2(x,-(y+.08));hy=384-174.82*(z-.06);total=np.zeros_like(hy);pig=np.zeros(hy.shape+(3,))
 for ang,idx,im,(sy,l,r),ny,(nl,nr) in controls:
    hx=384+174.82*(np.cos(ang)*x+np.sin(ang)*(y+.1712))
    t=np.clip((hy-ny[0])/(ny[1]-ny[0]),.009,.987);yy=sy[0]+t*(sy[1]-sy[0])
    row=np.clip(hy.astype(int),0,767);t=np.clip((hx-nl[row])/np.maximum(15,nr[row]-nl[row]),.011,.989)
    xx=np.interp(yy,np.arange(len(l)),l)*(1-t)+np.interp(yy,np.arange(len(r)),r)*t
    tint=sample(im,xx,yy)
    if idx==0:
        # At the front the exact registered art survives, including the diagonal
        # crossing. The smoothed row mapping supplies only the side wings.
        registered=np.load(D/'dyes.npz')['front'] if start==0 else front
        front=registered
        tint=sample(registered,384+174.82*(x+.000445),384-174.82*(.999861*(z-.06)+.01666*(y+.1712)))
    w=np.maximum(0,np.cos(angle-ang))**4
    total+=w;pig+=w[:,:,None]*tint
 old=atlas[start:start+len(v),:M].astype(float);indigo=ease((old[:,:,2]-old[:,:,0]+3)/12)
 out=pig/np.maximum(.001,total[:,:,None]);out=(out+[.5,0,.5])*[.84,.80,.76]
 atlas[start:start+len(v),:M]=np.round(old+(out-old)*indigo[:,:,None]).clip(0,255)
Image.fromarray(atlas).save(D/'four-panel-cotton.png')
