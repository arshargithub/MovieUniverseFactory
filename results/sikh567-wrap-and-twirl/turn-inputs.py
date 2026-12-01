from fit_controls import *
from scipy.ndimage import binary_erosion,distance_transform_edt
from hashlib import sha256
art=np.array(Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB'));out={}
for i in range(4):
 a=art[:,543*i:543*(i+1)];r,g,b=a.astype(float).transpose(2,0,1);mask=main((b>r+3)&(b>g+1)&(r<140))
 m=binary_erosion(mask,iterations=2)&(b>r+2)&(r<140)
 iy,ix=distance_transform_edt(~m,return_distances=False,return_indices=True);out['colour'+str(i)]=a[iy,ix]
 y=np.arange(724);ok=m.sum(axis=1)>4
 bounds=[gaussian_filter1d(np.interp(y,y[ok],v[ok]),5) for v in [m.argmax(axis=1),542-m[:,::-1].argmax(axis=1)]]
 out['bounds'+str(i)]=np.stack(bounds).astype('f');out['span'+str(i)]=np.flatnonzero(ok)[[0,-1]]
out['base']=np.array(Image.open(D/'registered-cotton.png').convert('RGB'));out['front']=np.load(D/'dyes.npz')['front']
np.savez_compressed(D/'turn-pigments.npz',**out)
