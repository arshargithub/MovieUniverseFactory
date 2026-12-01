"""Recover the frontal winding from the original fabric study in crown UV space."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh552-head')
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates
from turnaround_surface import D, views

dest=Path('results/sikh564-crown')
old=np.array(Image.open(D/'cloth-final.png').convert('RGBA'))
height,width=old.shape[:2]
row,col=np.indices((height,width))
angle=np.pi*(2*col/(width-1)-1)
grid=np.load(D/'cloth-smooth.npy')
def sample(im,coords):
    return map_coordinates(im,coords,order=1,mode='nearest')
x,y,z=[sample(grid[:,:,i],[(1-row/(height-1))*174,col/(width-1)*320]) for i in range(3)]
yaw,cx,cy,scale,rgb,dist,*_=views('cloth')[0]
px=cx+scale*(x*np.cos(yaw)+y*np.sin(yaw))
py=cy-scale*z
def ease(t):
    t=t.clip(0,1)
    return t*t*(3-2*t)
# Where the upper-right laps are fully visible in the source, use that
# single coherent winding. Fade into established side and reverse windings.
weight=ease((1.48-abs(angle))/.32)*ease((sample(dist,[py,px])+2)/8)
fixed=old.copy()
for k in range(3):
    component=sample(rgb[:,:,k],[py,px])
    fixed[:,:,k]=np.rint(component*weight+old[:,:,k]*(1-weight))
Image.fromarray(fixed).save(dest/'frontal-cotton.png')
