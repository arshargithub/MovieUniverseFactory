"""Construct directional edge relief and a closer lower return on the crown."""
from pathlib import Path
import numpy as np
from PIL import Image
d=Path('results/sikh565-crown')
def s(x):
 t=np.clip(x,0,1);return t*t*(3-2*t)
base=np.load('.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy')
mesh=base+sum(np.load(d/f) for f in ('crest.npy','brow-seat.npy','taut.npy'))
a=np.linspace(-np.pi,np.pi,321)[None,:];row=np.arange(175)[:,None]/174
z=mesh[:,:,2];height=z-z[:1];side=np.abs(np.sin(a))
# The binding itself retains its fitted position; lift and gather excess immediately above it.
lo=s(height/.13)*(1-s((height-.19)/.64))*(1-s((z-.73)/.38))
rear=s((.25-np.cos(a))/.83)
rad=-.18*lo*(.50*side+.80*rear)
up=.09*lo*rear
# The top cloth turns over a short edge; drop either shoulder of the peak before the crest.
high=s((z-1.08)/.43)
up+=high*(.041*s((z-1.605)/.105)-.080*(1-s((z-1.60)/.12)))*(.75+.25*np.cos(a))
# Separate the rims of successive wraps by shallow asymmetrical relief. At the pole all
# azimuths must meet; at the lower selvage no offsets may propagate into the attached end.
phase=(z-(.36+.92*np.cos(a+.48)+.23*np.sin(2*a-.45)))/.29
p=(phase-np.floor(phase))
ridge=np.interp(p,[0,.10,.22,.49,.70,.9,1],[.72,.95,.68,.20,-.16,-.36,.72])
fold_weight=s(height/.23)*(1-s((row-.975)/.025))
rad+=.041*ridge*fold_weight
up+=.030*ridge*fold_weight*high
# Narrow the rear quarter all the way up from the side roll, with the brow opening pinned.
rad-=.085*s(height/.22)*s((z-.08)/.47)*(1-s((z-1.45)/.25))*rear
gather=s((abs(a)-1.69)/.42)*(1-s(height/.65))
rad-=.062*gather
up+=.11*gather
delta=np.stack([rad*np.sin(a),-rad*np.cos(a),up],axis=-1)
delta[:,-1]=delta[:,0]
assert not np.any(abs(delta[0,82:93])>1e-5)
np.save(d/'course-edges.npy',delta.astype('f'),allow_pickle=False)
im=np.asarray(Image.open(d/'raked-cotton.png'),float);r,g,b=im[:,:,:3].transpose(2,0,1)
v=np.linspace(0,1,im.shape[0])[:,None]
# Remove gray inherited matte and painted specular flecks in indigo cloth while retaining
# deep fold lines, ochre and the colour differences between individual lengths of cotton.
indigo=s((b-r+8)/18)
hi=s((r-44)/52)*indigo
im[:,:,:3]*=(1-hi[:,:,None]*[.33,.29,.18])
im[:,:,:3]*=(1-(indigo*s((.58-v)/.42))[:,:,None]*[.14,.14,.11])
Image.fromarray(im.clip(0,255).round().astype('uint8')).save(d/'matte.png')
