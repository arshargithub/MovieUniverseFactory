"""Keep relief on the diagonal grain in the reference; avoid transverse ribs."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
from PIL import Image
d=Path('results/sikh565-crown')
def ease(x):
 t=x.clip(0,1);return t*t*(3-2*t)
grid=np.load('.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy')
base=grid+sum(np.load(d/f) for f in ('crest.npy','brow-seat.npy','taut.npy'))
a=np.linspace(-np.pi,np.pi,321)[None,:];row=np.arange(175)[:,None]/174
x,y,z=base.transpose(2,0,1);h=z-z[0]
rgb=np.asarray(Image.open(d/'matte.png').convert('RGB'),float)
uv=np.mgrid[:175,:321].astype(float)
uv[0]=(1-uv[0]/174)*(rgb.shape[0]-1);uv[1]=uv[1]/320*(rgb.shape[1]-1)
value=map_coordinates(rgb@np.array([.24,.52,.24]),uv,order=1,mode='nearest')
# In the original the folds make a stepped outline. Actual courses follow the diagonal
# troughs in the atlas. A regular periodic bump across the grain looks like corduroy.
shadow=gaussian_filter(value,(.8,1))-gaussian_filter(value,(3,4))
relief=np.clip(shadow,-14,14)/14*.019
relief*=ease(h/.30)*(1-ease((row-.96)/.04))
# Concentrate the crest in front and lower the overfull shoulders beside it. Taper the
# back section continuously toward the nape but retain the complete temple overlap.
rear=ease((abs(a)-1.7)/.48);high=ease((z-1.05)/.47)
roll=ease((z-.18)/.52)*(1-ease((z-1.35)/.28))
nape=rear*(1-ease((h-.11)/.57))
rad=relief-.046*rear*roll
dz=high*(.026*ease((z-1.59)/.13)-.047*(1-ease((z-1.6)/.12)))+.051*nape
# Pick out the two corners of the gathered top with a cloth-scale break in between.
crease=np.exp(-((x+.07)/.17)**2-((y+.85)/.23)**2)*ease((z-1.55)/.15)
dz-=.028*crease
proposed=np.stack([rad*np.sin(a),-rad*np.cos(a)-.060*nape,dz+high*relief*.45],axis=-1)
proposed[0,82:93]=0;proposed[:,-1]=proposed[:,0]
delta=proposed-np.load(d/'course-edges.npy')
np.save(d/'diagonal-laps.npy',delta.astype('f'),allow_pickle=False)
