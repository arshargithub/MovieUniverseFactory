"""Isolate the alar tissue on the fitted actor before applying the matte correction."""
from pathlib import Path
import numpy as np
folder=Path(__file__).parent
with np.load(folder/'alar-matte.npz',allow_pickle=False) as source:
    region=source['region']
    rgba=source['rgba'].astype(float)/65535
x0,y0,x1,y1=region
y,x=np.mgrid[y0:y1,x0:x1]
def fade(t):
    t=np.clip(t,0,1)
    return t*t*(3-2*t)
outer=fade((x-(179.+.23*(y-368)))/10.5)
tip=fade((226.-x)/8.0)
rgba[:,:,3]*=outer*tip
# The crease below the tip remains part of its form. Lift only the
# exceptionally deep, baked underside colour within the narrow repair.
underside=np.exp(-1.5*(((x-205)/12.)**2+((y-377)/6.)**2))
rgba[:,:,:3]*=1.+.11*underside[:,:,None]
np.savez_compressed(folder/'alar-tissue-mask.npz',region=region,rgba=np.uint16(np.clip(rgba,0,1)*65535+.5))
