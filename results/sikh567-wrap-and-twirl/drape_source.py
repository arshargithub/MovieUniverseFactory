from trace_front import *
ys=[478,494,510,530,550,582,620,650,681,701,721,737]
left=[241,239,226,211,198,175,160,162,138,124,127,132]
right=[268,268,269,270,267,249,223,215,209,201,181,156]
v,u=np.mgrid[0:900,0:320];y=478+(737-478)*v/899
l=np.interp(y,ys,left);r=np.interp(y,ys,right)
xx=l+(r-l)*(.06+.88*u/319)
a=np.array(refs()[1],float);out=np.dstack([map_coordinates(a[:,:,j],[y,xx],order=1) for j in range(3)])
clean=(out[:,:,2]>out[:,:,0]+1)&(out[:,:,0]<130)
from scipy.ndimage import distance_transform_edt
nearest=distance_transform_edt(~clean,return_distances=False,return_indices=True)
out=out[nearest[0],nearest[1]]
folder=Path('.runtime/factory-native/sikh552-rider-face-turban-c256-back567-dress')
atlas=np.array(Image.open(folder/'rear-and-front-indigo.png'))
im=Image.fromarray(out.astype('uint8')).resize((atlas.shape[1]//5,atlas.shape[0]),Image.Resampling.LANCZOS)
atlas[:,atlas.shape[1]*4//5:]=np.asarray(im)[::-1]
Image.fromarray(atlas).save(D/'hanging-cotton.png')
