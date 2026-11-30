"""Separate the source hairs from skin, cloth and background at both jaw edges."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as blur
from mouth import warp,REF,M,B
D=Path(__file__).resolve().parent
def ease(a):
    t=np.clip(a,0,1);return t*t*(3-2*t)
for view,im in [('front',warp(REF,M,B)),('side',Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').crop((0,0,488,654)))]:
    p=np.asarray(im.convert('RGB'),float);lum=p@np.array([.28,.55,.17])
    alpha=ease((98-lum)/38)*ease((43-(p[:,:,0]-p[:,:,2]))/19)
    # In dark skin at the hem preserve only demonstrable individual dark fibres.
    # The shape in each orthogonal study supplies the coarse boundary.
    if view=='front':
        x=np.arange(p.shape[1]);hem=np.interp(x,[220,238,256,275,295,314,333,358,382,405,426,450,471,490,504,515,531],[510,556,595,627,650,664,681,687,691,688,681,668,653,635,605,550,510])
    else:
        x=np.arange(p.shape[1]);hem=np.interp(x,[19,30,34,42,49,64,80,97,111,127,144,162,180,196,215,238,257],[485,530,556,581,595,607,613,610,603,599,590,575,555,531,501,452,401])
    y=np.arange(p.shape[0])[:,None];depth=hem[None,:]-y
    fine=blur(lum,2.0)-lum
    alpha*=ease((depth+1.5)/5)+(1-ease((depth+1.5)/5))*ease((fine-1)/5)*ease((depth+9)/6)
    core=blur(lum*alpha,23)/np.maximum(.001,blur(alpha,23))
    tone=np.clip(32 + 1.16*(lum-core)+.27*(core-32),5,94)
    rgba=np.stack([tone*1.06,tone*.98,tone*.91,alpha*255],axis=-1)
    Image.fromarray(rgba.round().clip(0,255).astype('uint8')).save(D/f'locks-matte-{view}.png')
