"""Register the blue courses to the actual straight-on native camera and unwrap once."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates,distance_transform_edt,gaussian_filter
from scipy.interpolate import PchipInterpolator
sys.path.insert(0,'results/sikh558-silhouette')
from overlay import REF,M,B,warp

d=Path('results/sikh564-crown')
atlas=np.array(Image.open(d/'frontal-cotton.png').convert('RGBA'))
height,width=atlas.shape[:2]
iy,ix=np.indices((height,width))
angle=(2*ix/(width-1)-1)*np.pi
grid=np.load('.runtime/art-direction/sikh552-head/guides/cloth-smooth.npy')
uv=[(1-iy/(height-1))*174,ix/(width-1)*320]
x,y,z=[map_coordinates(grid[:,:,i],uv,order=1) for i in range(3)]
scale=768/(3.82*1.15)
u=384+scale*(x+.000445)
v=384-scale*((z-.06)*.999861+(y+.171191)*.016664)
ref=np.array(warp(REF,M,B).convert('RGB'),dtype=float)
native=np.array(Image.open(d/'temples564-226-review/front.png').convert('RGB'),dtype=float)
def mask(a):
    r,g,b=a.transpose(2,0,1)
    return (b>r*1.12+2)&(b>g*1.05+1)&(r<142)
ref_blue=mask(ref)
native_blue=mask(native);native_blue[:,:150]=False;native_blue[:,598:]=False
def span(mask):
    k=np.arange(768);yy,xx=np.where(mask)
    lo=np.full(768,768);hi=np.zeros(768,dtype=int)
    np.minimum.at(lo,yy,xx);np.maximum.at(hi,yy,xx)
    ok=(hi-lo)>11
    return [np.interp(k,k[ok],arr[ok]) for arr in (lo,hi)]
def ease(t):
    t=t.clip(0,1);return t*t*(3-2*t)
# Align the cap and the V before sampling. Determine the outer envelope from
# the blue cloth; preserve the inner ochre triangle and its seated edge.
rl,rr=span(ref_blue);nl,nr=span(native_blue)
# Native background is a uniform studio gray-blue: isolate it from mask().
bg=native[0,0]
native_blue &= np.linalg.norm(native-bg,axis=2)>28
nl,nr=span(native_blue)
vr=np.interp(v,[46,53,218,340],[51,59,216,338])
def at(trace,h):return np.interp(h,np.arange(768),trace)
l=at(nl,v);r=at(nr,v)
u_ref=at(rl,vr)+(u-l)/(r-l).clip(10)*(at(rr,vr)-at(rl,vr))
proximity=distance_transform_edt(ref_blue)
nearest=distance_transform_edt(~ref_blue,return_distances=False,return_indices=True)
ink=ref[nearest[0],nearest[1]]
rgb=np.stack([map_coordinates(ink[:,:,i],[vr,u_ref],order=1,mode='nearest') for i in range(3)],axis=2)
front=ease((2.12-abs(angle))/.43)
t=front*ease((z-.83)/.32)*ease((v-44)/18)*ease((258-v)/25)*ease((map_coordinates(proximity,[vr,u_ref],order=1,mode='nearest')+1)/5)
# Hold the ochre pigmentation from the approved brow fit.
warm=atlas[:,:,0].astype(float)>atlas[:,:,2].astype(float)*1.12
t*=1-gaussian_filter(warm.astype(float),1.2)
atlas[:,:,:3]=np.rint(t[:,:,None]*rgb*.86+(1-t[:,:,None])*atlas[:,:,:3]).astype('uint8')
Image.fromarray(atlas).save(d/'registered-winding.png')
# The original loft had a small geometric embossing of its obsolete composite
# texture. Recover the smooth measured envelope instead. Preserve the fitted
# lower corners and the entire reverse; only adjust upper relief.
nodes=[-.68,-.42,-.12,.16,.52,.82,1.13,1.40,1.62,1.78,1.89,1.955]
rx=PchipInterpolator(nodes,[.73,.83,.98,1.07,1.15,1.16,1.13,1,.82,.63,.36,.012])
ry=PchipInterpolator(nodes,[.79,.99,1.10,1.14,1.17,1.18,1.15,1.04,.86,.67,.40,.012])
phase=(np.rint(np.linspace(0,1199,321))/1199*2-1)*np.pi
Z=grid[:,:,2].clip(nodes[0],nodes[-1])
dx=-.035+rx(Z)*np.sin(phase)-grid[:,:,0]
dy=.085-ry(Z)*np.cos(phase)-grid[:,:,1]
w=ease((Z-.89)/.35)*ease((2.08-abs(phase))/.48)
delta=np.stack((dx*w,dy*w,0*dx),axis=2).astype('f')
assert abs(delta).max()<.016
np.save(d/'old-relief-removal.npy',delta,allow_pickle=False)
