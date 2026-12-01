from trace_front import *
from scipy.ndimage import distance_transform_edt
art=np.array(Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB'))[:,1086:1629]
def bound(mask):
    labs,_=label(mask);mask=labs==(np.bincount(labs.ravel())[1:].argmax()+1)
    y,x=np.nonzero(mask);yy=np.arange(y.min()+1,y.max())
    return mask,yy,*[gaussian_filter1d(np.array([fn(np.nonzero(mask[t])[0]) for t in yy],float),2.5) for fn in (min,max)]
r,g,b=art.astype(float).transpose(2,0,1)
mask,sy,l,r=bound((b>r+4)&(b>g+1)&(r<125))
inds=distance_transform_edt(~mask,return_distances=False,return_indices=True)
rear=art[inds[0],inds[1]]
a=np.array(view(255,'rear','edge567'),float)
nmask=(np.linalg.norm(a-a[:,10:11],axis=2)>20);nmask[495:]=False
_,ny,nl,nr=bound(nmask)
np.savez_compressed(D/'rear-dye.npz',art=rear,sy=sy,sl=l,sr=r,ny=ny,nl=nl,nr=nr,base=np.array(Image.open(D/'finish-dye.png').convert('RGB')))
