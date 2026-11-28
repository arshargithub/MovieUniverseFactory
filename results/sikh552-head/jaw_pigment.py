"""Use the approved painting's dark, wavy jaw growth as a bounded albedo donor."""
from pathlib import Path
from PIL import Image
import numpy as np
from scipy import ndimage as nd
from fit import MASTER,G

out=np.array(Image.open(G/'beard-final.png').convert('RGBA'))
source=np.array(Image.open(MASTER).convert('RGB'),float)
y,x=np.indices(out.shape[:2]);row=y/(len(out)-1);a=(x/(out.shape[1]-1)*2-1)*np.pi
# Sample the uninterrupted dark clumps below the cheek and mouth. Reflect
# the angular projection around the contour so side surfaces stay detailed.
u=527+80*np.sin(a+.56)+10*np.sin(2*a-.34);v=609+148*row+9*np.cos(a+.2)
color=np.stack([nd.map_coordinates(source[:,:,i],(v,u),order=1) for i in range(3)],axis=2)
y0=color.mean(axis=2);coarse=nd.gaussian_filter(y0,(11,23));detail=(y0-coarse)*1.27;mid=nd.gaussian_filter(y0,(2,4))-coarse
pigment=np.clip(24+detail+.60*mid+.20*(coarse-27),7,88);p=np.stack((pigment*1.05,pigment*.96,pigment*.89),axis=2)
w=(.72*np.clip((row-.22)/.18,0,1)*np.clip((np.cos(a)+.8)/.7,0,1))[:,:,None];out[:,:,:3]=((1-w)*out[:,:,:3]+w*p).astype('uint8');Image.fromarray(out).save(G/'portrait-jaw-albedo.png')
