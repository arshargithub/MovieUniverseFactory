from fit_controls import *
from scipy.ndimage import distance_transform_edt,binary_erosion
from temple_curves import profiles
src,tar=profiles(view(266,'front','radial567'),False),profiles(refs()[0],True)
base=refs()[0];frame=view(266,'front','radial567')
r=np.array(base,float);a=np.array(frame,float)
ref=main(blue(base)&(X>126)&(X<580)&(Y<454));native=main((np.linalg.norm(a-a[:,10:11],axis=2)>23)&(Y<454))
def limits(im):
 lo=im.argmax(axis=1);hi=767-im[:,::-1].argmax(axis=1);yy=np.arange(768);ok=(im.sum(axis=1)>10)
 return [gaussian_filter1d(np.interp(yy,yy[ok],v[ok]),5) for v in (lo,hi)]
lo,hi=limits(native);rl,rh=limits(ref);ys=np.arange(768)
for j,old,new in [(0,lo,rl),(1,hi,rh)]:
 a,b=src[j],tar[j];ix=1 if j==0 else 2;m=ys>310
 old[m]=np.interp(ys[m],a[:,0],a[:,ix]);new[m]=np.interp(ys[m],b[:,0],b[:,ix])
guide=control()[1]
yy,xx=np.mgrid[:768,:768];adj=np.where(yy<300,300+(yy-300)*(246/206),yy)
mask=map_coordinates(guide.astype(float),[adj,xx],order=0)>0
art=np.array(refs()[1].convert('RGB'));mask=binary_erosion(mask,iterations=3)&blue(refs()[1])
# Reflect a thin border inward; the far exterior is never an authorised source.
dist,idx=distance_transform_edt(~mask,return_indices=True);yc,xc=idx
x2=np.clip(2*xc-xx,0,767);y2=np.clip(2*yc-yy,0,767)
safe=mask[y2,x2];artist=art[np.where(safe,y2,yc),np.where(safe,x2,xc)]
np.savez_compressed(D/'affine-dye-constraints.npz',lo=lo,hi=hi,dl=rl-lo,dr=rh-hi,hero=artist,distance=dist.astype('f'))
