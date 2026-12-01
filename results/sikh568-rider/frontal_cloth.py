"""Fit the frontal weave colour and reduce local surface puckering on the existing wrap."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates
d=Path('results/sikh568-rider');source=Path('results/sikh567-wrap-and-twirl')
grid=np.load(source/'seated-volume.npz')['grid'].astype(float)
camera=next(Path('.runtime/factory-native').glob('*c273-seated567-front/frames.json'))
import json
mat=np.array(json.loads(camera.read_text())['frames'][0]['camera_matrix'])
q=(grid-mat[:3,3])@mat[:3,:3]*(768/(3.82*1.15))
px,py=384+q[:,:,0],384-q[:,:,1]
def ease(a):
    t=np.clip(a,0,1)
    return t*t*(3-2*t)
def blur(a,sz):
    return gaussian_filter(a,(*sz,0),mode=('nearest','wrap','nearest'))
az=np.arctan2(grid[:,:,0],-(grid[:,:,1]+.08))
front=ease((np.cos(az)+.04)/.63)*ease((467-py)/95)
row=np.arange(len(grid))[:,None]
upper=front*ease((225-py)/105)
# Preserve the seated lower hem, the cap attachment and the silhouette of the entire back.
weight=front*ease((row-8)/24)*(1-ease((row-167)/7))
# Smooth the small stepped variations in depth. Leave long oblique turns and the principal crest.
soft=blur(grid,(2.7,2.6));broad=blur(grid,(5.8,4.5))
adjusted=grid+weight[:,:,None]*(.76*(soft-grid)+(.15+.48*upper)[:,:,None]*(broad-soft))
atlas=np.array(Image.open(source/'seated-indigo.png').convert('RGB'));h,w,_=atlas.shape;m=4*w//5
xc=np.dstack([px,py,front]);xc=np.concatenate((xc,xc[:,:1]),axis=1)
art=np.load(source/'turn-pigments.npz')['front'].astype(float)
# Build a partial Fresnel-facing map; keep the reference dye on indigo only.
# The forehead, underside, free end and all back-facing material retain their original atlas.
for j in range(0,h,48):
    v,u=np.mgrid[j:min(j+48,h),:m]
    sample=[(1-v/(h-1))*174,u/(m-1)*320]
    xx,yy,vis=[map_coordinates(xc[:,:,ch],sample,order=1) for ch in range(3)]
    rgb=np.stack([map_coordinates(art[:,:,ch],[yy,xx],order=1,mode='nearest') for ch in range(3)],axis=2)
    base=atlas[j:j+len(v),:m].astype(float)
    trust=vis*ease((base[:,:,2]-base[:,:,0]-1)/12)*ease((rgb[:,:,2]-rgb[:,:,0]-1)/13)*.92
    # Keep the brightness range of this painted night costume in the existing studio exposure.
    dye=rgb*[.82,.81,.79]+1
    atlas[j:j+len(v),:m]=np.rint(base+trust[:,:,None]*(dye-base)).clip(0,255)
Image.fromarray(atlas).save(d/'frontal-indigo.png')
np.savez_compressed(d/'frontal-wrap.npz',delta=(adjusted-grid).astype('f'))
print('Maximum fabric correction',abs(adjusted-grid).max())
