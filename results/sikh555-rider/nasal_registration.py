"""Fit the photographed alar detail to the existing lighting of the dressed head."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

def build(study, wearing, out):
    def im(file):
        return np.array(Image.open(file).convert('RGB').resize((768,768),Image.Resampling.LANCZOS),float)/255.
    s=im(study);w=im(wearing)
    ys,xs=np.indices(s.shape[:2]);n=np.hypot((xs-230)/67,(ys-355)/57)
    comp=(n>1.16)&(n<1.48)&(ys<379)&(xs>198)&(xs<332)
    # Match the photographic lighting to unaffected skin around the nose.
    multiplier=np.median((w[comp]+.03)/(s[comp]+.03),axis=0)
    goal=np.clip(s*multiplier,0,1)
    ratio=np.log((goal+.026)/(w+.026))
    colour=gaussian_filter(ratio,(6.0,6.0,0));luma=ratio@np.array([.2126,.7152,.0722])
    low=gaussian_filter(luma,5.)
    # The correction is a diffuse reflectance ratio. Preserve the original
    # renderer response to changing illumination and leave the rest of the
    # actor's skin, brows, moustache and beard entirely unchanged.
    logratio=1.92*(.53*colour+.47*low[:,:,None]+(luma-low)[:,:,None])
    gain=np.exp(np.clip(logratio,-1.85,1.68))
    x0,x1,y0,y1=147,332,278,425
    # Store as a normalized linear map. The Blender shader restores its range.
    packed=np.uint16(np.clip(gain[y0:y1,x0:x1]/6,0,1)*65535+.5)
    np.savez_compressed(out,gain=packed,region=np.array([x0,y0,x1,y1],np.int32))

if __name__=='__main__':
    build('.runtime/art-direction/sikh552-head/guides/fit-oblique.png',
          '.runtime/factory-native/sikh552-rider-face-turban-c116-visibleboundary-source-oblique-bare/frame.png',
          Path('results/sikh555-rider/registered-alar-diffuse.npz'))
