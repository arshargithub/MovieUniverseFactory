from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,gaussian_filter
out=Path('results/sikh565-crown')
def smooth(x):
    t=np.clip(x,0,1)
    return t*t*(3-2*t)
g=np.load('.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy')
d=np.load(out/'crest.npy')
z=g[:,:,2];angle=np.linspace(-np.pi,np.pi,321)[None,:]
# Restore the reference's flush brow instead of flaring the overlying turban out into the light.
w=smooth((np.cos(angle)-.05)/.73)*(1-smooth((z-.99)/.63))
correction=np.zeros_like(d)
correction[:,:,0]=-d[:,:,0]*w*.90
correction[:,:,1]=-d[:,:,1]*w*.94
correction[:,:,2]=-d[:,:,2]*w*.85
np.save(out/'brow-seat.npy',correction,allow_pickle=False)
im=np.asarray(Image.open('results/sikh564-crown/front-and-side.png').convert('RGBA'),float)
h,width=im.shape[:2];v,u=np.mgrid[:h,:width]
f=smooth((.20-abs(u/(width-1)-.5))/.09)*smooth((v/h-.68)/.17)
row=v-(h-1-v)*.085*f
tex=np.stack([map_coordinates(channel,[row,u],order=1,mode='nearest') for channel in im.transpose(2,0,1)],axis=-1)
r,green,b=tex[:,:,:3].transpose(2,0,1)
warm=smooth((r-b*1.13-5)/22)*f
for k,ch in enumerate((.98,.99,1.035)):
    field=tex[:,:,k]
    field+=warm*(.22*(gaussian_filter(field,2.0)-field)+(ch-1)*field)
# Remove the bright, gray source-matte fringe baked into the apex atlas.
edge=smooth((.14-v/h)/.105)*smooth((tex[:,:,:3].mean(2)-43)/46)
for k,factor in enumerate((.49,.48,.36)):tex[:,:,k]*=1-factor*edge
Image.fromarray(tex.clip(0,255).round().astype('uint8')).save(out/'worn-cotton.png')
