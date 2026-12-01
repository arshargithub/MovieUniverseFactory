"""Sample the actual frontal study in the lip region for follicle direction and lock value."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
from boards import refs, np
from scipy.ndimage import gaussian_filter
d=Path('results/sikh567-wrap-and-twirl')
a=np.asarray(refs()[0],dtype=float)[401:486,276:492,:3]
g=(a @ np.array([.299,.587,.114]))/255.
gx=gaussian_filter(g,1.15,order=(0,1));gy=gaussian_filter(g,1.15,order=(1,0))
angle=.5*np.arctan2(2*gaussian_filter(gx*gy,2.),gaussian_filter(gx*gx-gy*gy,2.))+np.pi*.5
np.savez_compressed(d/'lip-follicles.npz',light=g.astype('f'),direction=angle.astype('f'))
