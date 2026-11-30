"""Estimate hair coverage in the narrow zone where the reference curls leave the beard."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as blur,gaussian_filter1d
from mouth import REF,M,B,warp
D=Path(__file__).resolve().parent
positive=warp(REF,M,B);side=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').convert('RGB').crop((0,0,488,654))
def ease(v):
    t=np.clip(v,0,1);return t*t*(3-2*t)
def field(view,im,cols,ys):
    p=np.array(im,float);nr,nc=p.shape[:2];xx=np.arange(nc);yy=np.arange(nr)[:,None]
    hem=np.interp(xx,cols,ys);depth=hem[None,:]-yy
    outer=np.clip(np.rint(hem).astype(int),0,nr-20)
    back=np.median(np.stack([p[outer+off,xx] for off in range(6,18)]),axis=0)
    back=gaussian_filter1d(back,3,axis=0)
    inner=np.stack([p[np.clip(outer-off,0,nr-1),xx] for off in range(13,37)])
    fore=gaussian_filter1d(np.quantile(inner,.11,axis=0),5,axis=0)
    di=back-fore
    a=np.clip(((back[None,:,:]-p)*di[None,:,:]).sum(2)/np.maximum(65,(di*di).sum(1)),0,1)
    # Well inside the body, a lighter hair or one side of a wave still has
    # full coverage. Near the ends, measure the exposed warm neck or collar.
    deep=ease((depth-7)/25)
    opacity=(deep+(1-deep)*a)*ease((depth+12)/9)
    active=ease((xx-cols[0])/15)*ease((cols[-1]-xx)/15)
    opacity=1-active[None,:]*(1-opacity)
    # Also store the edge-only transition extent; leave remote anatomy alone.
    band=active[None,:]*ease((yy-(410 if view=='side' else 543))/44)*ease((depth+49)/24)
    Image.fromarray(np.uint8(np.stack([opacity,band,np.zeros_like(opacity)],axis=-1).clip(0,1)*255)).save(D/f'tips-{view}.png')
field('front',positive,[220,238,256,275,295,314,333,358,382,405,426,450,471,490,504,515,531],[510,556,595,627,650,664,681,687,691,688,682,668,653,635,605,550,510])
field('side',side,[18,30,34,42,49,64,80,97,111,127,144,162,180,196,215,238,257],[485,530,556,581,595,607,613,610,603,599,590,575,555,531,501,452,401])
