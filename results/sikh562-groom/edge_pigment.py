"""Remove the photographed collar and skin colours from partially visible hair pixels."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt, gaussian_filter as blur
D=Path(__file__).resolve().parent
def ease(x):
    t=np.clip(x,0,1);return t*t*(3-2*t)
for view in ['front','side']:
    im=np.asarray(Image.open(D/f'locks-matte-{view}.png').convert('RGBA'),float)
    tone=im[:,:,1];alpha=im[:,:,3]/255
    valid=(alpha>.97)&(tone<79)
    _,near=distance_transform_edt(~valid,return_indices=True)
    interior=tone[near[0],near[1]]
    # Optical thickness falls at the edge of a dark curl. Maintain the
    # underlying hair pigment there rather than sampling the illuminated neck.
    local=blur(interior,2.3)
    result=(.56*local+.44*np.minimum(interior,local+12))*(1-ease((alpha-.72)/.25))+tone*ease((alpha-.72)/.25)
    result=np.minimum(result,blur(interior,4)*2+17)
    im[:,:,:3]=np.stack([result*1.045,result,result*.92],axis=2)
    Image.fromarray(np.clip(im,0,255).astype('uint8')).save(D/f'clean-pigment-{view}.png')
