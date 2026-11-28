from turnaround_surface import D
from scipy import ndimage as ndi
from PIL import Image
import numpy as np
# Retain the central ochre undercloth alone. A second warm island came from
# mismatched oblique projections at the silk-cotton border.
im=np.array(Image.open(D/"cloth-smooth.png"))
r,g,b=im[:,:,:3].astype(float).transpose(2,0,1)
warm=(r>b*.94)&(r>g*.98)
labels,n=ndi.label(warm)
main=labels[-1,im.shape[1]//2]
assert main!=0
remove=ndi.binary_dilation(warm&(labels!=main),iterations=10)
yy,xx=np.indices(warm.shape);donor=np.clip(xx+66,0,warm.shape[1]-1)
sm=ndi.gaussian_filter(remove.astype(float),3)[:,:,None]
im[:,:,:3]=im[:,:,:3]*(1-sm)+im[yy,donor,:3]*sm
Image.fromarray(im).save(D/"cloth-final.png")
im=np.array(Image.open(D/"beard-smooth.png"));H,W=im.shape[:2];yy,xx=np.indices((H,W))
a=(xx/(W-1)*2-1)*np.pi;z=.3-yy/(H-1)*1.98
x=.73*np.sin(a)+.018;mouth=np.cos(a)>.60
# Native mouth is higher than the design drawing. Clear the projected lip and
# the fused block above it; local upper-lip strands grow from the fitted face.
ellipse=np.sqrt((x/.46)**2+((z+.33)/.216)**2)
fade=np.clip((ellipse-.88)/.20,0,1)
im[:,:,3]=im[:,:,3]*np.where(mouth,fade,1.)
r,g,b=im[:,:,:3].astype(float).transpose(2,0,1)
skin=(r-g>20)&(r>g*1.30)&mouth&(z>-.78)
im[:,:,3]=im[:,:,3]*(1-ndi.gaussian_filter(skin.astype(float),1.1))
Image.fromarray(im).save(D/"beard-final.png")
