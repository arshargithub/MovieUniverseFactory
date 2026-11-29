from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt
from PIL import Image
D=Path('results/sikh556-beard')
for name in ('front','profile'):
    p=np.asarray(Image.open(D/(name+'-volume.png'))).copy();color=p[:,:,:3].astype(float)
    l=color@np.array([.23,.64,.13]);warm=color[:,:,0]-color[:,:,2]
    valid=(p[:,:,3]>178)&(l<67)&(warm<27)
    _,indices=distance_transform_edt(~valid,return_indices=True)
    replace=(l>66)|(warm>25)|(p[:,:,3]<70)
    c=np.where(replace[:,:,None],color[tuple(indices)],color)
    v=c@np.array([.23,.64,.13]);v=6+.73*v
    p[:,:,:3]=np.uint8(v[:,:,None]*np.array([1.035,.99,.95]))
    Image.fromarray(p).save(D/(name+'-edge-pigment.png'))
