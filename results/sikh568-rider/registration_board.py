"""Same-view overlays of the cloth edge and fold direction, for diagnostic use."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import *
from scipy.ndimage import gaussian_filter,sobel
from PIL import ImageDraw
p=Path('results/sikh568-rider')
slug,n=sys.argv[1],int(sys.argv[2])
f,l=refs();native=view(n,'left',slug)
F,L,_,_=control()
r=np.array(native,float);m=main((np.linalg.norm(r-r[:,5:6],axis=2)>24)&(r[:,:,2]>r[:,:,0]+2)&(r[:,:,0]<135)&(Y<507))
edge=lambda mask:mask^binary_erosion(mask,iterations=2)
from scipy.ndimage import binary_erosion
over=r.copy();over[edge(L)]=[255,191,37];over[edge(m)]=[70,245,215]
crop=(121,40,576,507)
board(p/f'hero-bound-{n}.jpg',[('Reference height reconciled',Image.fromarray(over.astype('uint8'))),('Native hero',native)],crop,400)
