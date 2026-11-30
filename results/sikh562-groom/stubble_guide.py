"""Measure sparse-to-dense growth and direction at the reference cheek boundary."""
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
p='results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg'
a=np.asarray(Image.open(p).convert('RGB'),float)[:654,:488];r=a[:,:,0]
density=np.clip((168-gaussian_filter(r,1.4))/136,0,1)
l=a@np.array([.3,.55,.15]);dy,dx=np.gradient(gaussian_filter(l,.9));xx,xy,yy=[gaussian_filter(v,2.) for v in (dx*dx,dx*dy,dy*dy)]
theta=.5*np.arctan2(2*xy,xx-yy);flow=np.stack((-np.sin(theta),np.cos(theta)))
np.savez_compressed('results/sikh562-groom/stubble-guide.npz',density=density[260:474,79:231].astype('f'),flow=flow[:,260:474,79:231].astype('f'))
