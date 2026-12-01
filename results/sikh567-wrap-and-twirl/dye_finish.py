from pathlib import Path
from PIL import Image
import numpy as np
from scipy.ndimage import label, distance_transform_edt
D=Path('results/sikh567-wrap-and-twirl')
im=Image.open('.runtime/factory-native/sikh552-rider-face-turban-c253-cotton567-dress/worn-indigo.png');a=np.array(im,float)
w=round(a.shape[1]*.8);cloth=a[:,:w];r,g,b=cloth.transpose(2,0,1);other=(r>b+3)&(r>42)
groups,_=label(other);main=np.bincount(groups.ravel())[1:].argmax()+1
aberrant=other & (groups!=main)
good=(b>r+4)&(b>g+1)
i,j=np.nonzero(aberrant)
if len(i):
    iy,ix=distance_transform_edt(~good,return_distances=False,return_indices=True)
    cloth[i,j]=cloth[iy[i,j],ix[i,j]]
cloth[good]=cloth[good]*[.92,.875,.90]
Image.fromarray(a.clip(0,255).round().astype('uint8')).save(D/'finish-dye.png')
print('Corrected warm flecks:',len(i))
