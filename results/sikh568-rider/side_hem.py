"""Fit two distinct earside descents from the frontal and true side artwork."""
from pathlib import Path
import json,sys
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d,gaussian_filter
sys.path.insert(0,'results/sikh567-wrap-and-twirl')
from fit_controls import refs
d=Path('results/sikh568-rider');p=Path('results/sikh567-wrap-and-twirl')
g=np.load(p/'seated-volume.npz')['grid'].astype(float)+np.load(d/'sewn-turns.npz')['delta']
cams={k:np.array(json.loads(next(Path('.runtime/factory-native').glob('*c307-meridians568-'+k+'/frames.json')).read_text())['frames'][0]['camera_matrix']) for k in ['profile','front','left']}
def pr(g,k):
 c=cams[k];q=(g-c[:3,3])@c[:3,:3]*174.82
 return 384+q[...,0],384-q[...,1]
def ease(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
j=np.arange(320)
# The original hero and opposite side are asymmetric. The genuine side study
# locates the visible hem relative to the ear, registered at the nose.
x,y=pr(g,'profile');frontx,fronty=pr(g,'front')
sx=np.array([0,90,110,130,150,170,190,210,230,250,270,290,310,330,350,370,390,410,430,450,470,515])+145
sy=np.array([120,179,173,207,237,260,281,302,319,335,349,369,387,398,417,430,411,384,360,335,263,205])+59
# Move the lower temple mass toward the ear rather than raising the full
# circumference. Leave the far side's accepted portrait slope as a second constraint.
near=ease((j-166)/32)*ease((312-j)/34)
sx_goal=x[0]+32*near
height=np.interp(sx_goal,sx,sy)
dz=(y[0]-height)*near*.89
# Left temple is too broad and ends too low. Concentrate its angular point
# and taper the neighbouring bottom edge, keeping the hero rear skirt.
dz+=np.interp(j,[0,40,55,70,83,93,102,110,126,319],[0,0,2,8,15,23,18,8,0,0])
dx=np.interp(j,[0,47,63,75,85,95,104,115,128,190,206,220,241,254,266,280,319],
               [0,0,-4,-8,-13,-18,-15,-6,0,0,5,12,18,21,12,0,0])
dy=sx_goal-x[0]
rows=np.arange(175)[:,None];fade=np.exp(-(rows/39)**1.7)
v=np.zeros_like(g);v[:,:,0]=fade*dx/174.82;v[:,:,1]=fade*dy/174.82;v[:,:,2]=fade*dz/174.82
# The true profile also shows the rear wrapping continuing behind the skull
# at mid height. Anchor both temples and grow the rear section only.
back=ease((x-446)/93)*np.exp(-((y-268)/137)**4)
v[:,:,1]+=.145*back
# Maintain the now-correct frontal crest while restoring its missing lateral
# thickness (~7 pixels total). Offsets relax above the temple.
v[:,:,0]+=np.sign(g[:,:,0])*.023*ease((abs(frontx-366)-123)/67)*ease((fronty-76)/86)*ease((389-fronty)/78)
v=gaussian_filter(v,(1.7,2.1,0),mode=('nearest','wrap','nearest'));v[-1]=0
np.savez_compressed(d/'side-hem.npz',delta=v.astype('f'))
print('max displacement',np.linalg.norm(v,axis=2).max(),'near hem lift in pixels',dz.max(),'greatest descent',dz.min())
