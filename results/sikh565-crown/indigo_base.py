from pathlib import Path
import numpy as np
from PIL import Image
d=Path('results/sikh565-crown')
base=np.load(d/'matte-pixels.npy').astype(float)
clean=np.asarray(Image.open('results/sikh564-crown/front-and-side.png').convert('RGB'),float)
r,g,b=clean.transpose(2,0,1)
def ease(x):
 t=np.clip(x,0,1);return t*t*(3-2*t)
indigo=ease((b-r+3)/15)
high=ease((r-37)/52)
clean*=1-(indigo*(.09+.40*high))[:,:,None]*np.array([1.,.91,.72])
a=np.linspace(-np.pi,np.pi,base.shape[1])[None,:]
w=np.maximum(ease((a-.16)/.38),ease((-a-1.60)/.53))*indigo
# Keep the already qualified forehead colour/area.
base+=w[:,:,None]*(clean-base)
np.save(d/'reverse-cotton.npy',base.clip(0,255).round().astype('uint8'),allow_pickle=False)
