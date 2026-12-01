"""Fit horizontal crown sections to the registered crest and temple outlines."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates
out=Path('results/sikh565-crown')
grid=np.load('.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy')
x,y,z=grid.transpose(2,0,1)
def smooth(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)
s=768/(3.82*1.15)
a=np.linspace(-np.pi,np.pi,321)[None,:]
height=z-.24*smooth((z-.63)/1.325)
screen=384-s*(height-.06)
# x extent at each screen ordinate. The original portrait governs the fore-aft rake.
levels=[94,100,112,130,155,185,220,252,278,320,410,540]
front=np.array([[382,386],[348,418],[308,447],[274,473],[235,500],[209,522],[187,541],[177,553],[173,558],[176,554],[210,539],[246,512]])
portrait=np.array([[451,455],[366,482],[325,503],[291,517],[244,535],[211,545],[183,552],[161,555],[155,556],[147,542],[165,516],[205,480]])
def section(bounds):
    return [PchipInterpolator(levels,t)(screen.clip(levels[0],levels[-1])) for t in (bounds.mean(1),np.diff(bounds).ravel()/2)]
fc,fw=section(front); pc,pw=section(portrait)
cosine=np.cos(np.deg2rad(32));sine=-np.sin(np.deg2rad(32))
cx=(fc-384)/s-.000445
cy=-.1712+((pc-384)/s-cosine*(cx+.000445))/sine
rx=fw/s
ry=np.sqrt(np.maximum((.06*sine)**2,(pw/s)**2-(cosine*rx)**2))/abs(sine)
# Do not let uncertainty in the frontal extrapolation stretch the fore-aft section.
ry=np.minimum(ry,1.28);ry=np.minimum(ry,.017+rx*2.1)
new=np.stack([cx+rx*np.sin(a),cy-ry*np.cos(a),height],axis=2)
weight=smooth((z-.28)/.53)*smooth((z-z[0])/.24)
delta=(new-grid)*weight[:,:,None]
delta[:,-1]=delta[:,0]
np.save(out/'crest.npy',delta.astype('f'),allow_pickle=False)
im=np.array(Image.open('results/sikh564-crown/front-and-side.png').convert('RGBA'))
h,w=im.shape[:2];v,u=np.mgrid[:h,:w];f=smooth((.20-abs(u/(w-1)-.5))/.09)*smooth((v/h-.68)/.17)
row=v-(h-1-v)*.17*f
tex=np.stack([map_coordinates(channel,[row,u],order=1,mode='nearest') for channel in im.transpose(2,0,1)],axis=-1).astype(float)
r,g,b=tex[:,:,:3].transpose(2,0,1)
warm=smooth((r-b*1.12-5)/22)*f
tex[:,:,:3]*=1-warm[:,:,None]*np.array([.16,.23,.30])
Image.fromarray(tex.round().astype('uint8')).save(out/'cotton.png')
