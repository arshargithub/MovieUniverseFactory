"""Measure the spacing and orientation of small visible locks in the source study."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

p=Path('results/sikh561-jaw-lock')
src=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').convert('L')
image=np.array(src,dtype=float)[:654,:488]
dy,dx=np.gradient(gaussian_filter(image,1.25))
a,b,c=[gaussian_filter(g,3.6) for g in (dx*dx,dx*dy,dy*dy)]
angle=.5*np.arctan2(2*b,a-c)
# Horizontal drift per vertical pixel along the hair, with uncertainty blended
# into the general downward direction when little directional structure exists.
drift=np.clip(-np.sin(angle)*np.sign(np.cos(angle))/np.maximum(.28,abs(np.cos(angle))),-1.1,1.1)
coherence=np.hypot(a-c,2*b)/(a+c+1)
relief=np.clip((image-gaussian_filter(image,6))/15,-1,1)
f=np.stack([drift*coherence,gaussian_filter(relief,1.6)])
np.save(p/'growth.npy',f[:,319:532,99:224].astype('f4'),allow_pickle=False)
