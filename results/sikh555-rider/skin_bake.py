"""One feathered pigment field across the whole auricle, excluding photographic background."""
from pathlib import Path
import numpy as np
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import map_coordinates,distance_transform_edt,gaussian_filter
from PIL import Image,ImageDraw
D=Path('results/sikh555-rider');yy,xx=np.mgrid[0:280,0:240];points=np.stack([xx+282,yy+147],-1)
land=np.array([(382,207),(360,220),(350,241),(346,265),(351,291),(366,321),(379,344),(405,372),(414,373),(424,356),(414,320),(412,290),(404,281),(410,253),(406,227),(381,255),(380,290),(398,308)])
source=np.array([(194,56),(234,68),(254,99),(269,164),(260,224),(229,287),(191,351),(124,415),(92,416),(55,398),(74,328),(111,251),(110,216),(130,178),(143,107),(205,151),(200,231),(148,286)])/3.5+[321,151]
im=np.array(Image.open('.runtime/art-direction/sikh552-head/guides/fit-oblique.png').convert('RGB'))/255
UV=RBFInterpolator(land,source,kernel='thin_plate_spline',smoothing=2)(points.reshape(-1,2)).reshape(280,240,2)*im.shape[0]/500
rgb=np.stack([map_coordinates(im[:,:,k],[UV[:,:,1],UV[:,:,0]],order=1) for k in range(3)],axis=-1)
poly=Image.new('L',(240,280));ImageDraw.Draw(poly).polygon([tuple(v) for v in land[[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14]]-[282,147]],fill=255)
mask=np.array(poly)>0;valid=mask & ((rgb[:,:,0]-rgb[:,:,2])>.15)
_,indices=distance_transform_edt(~valid,return_indices=True)
rgb=rgb[tuple(indices)]
# Feather chroma at the edge but provide edge-colored padding at every texel.
dist=distance_transform_edt(mask)-distance_transform_edt(~mask)
strength=np.clip((dist+10)/15,0,1);strength=strength**2*(3-2*strength)
shade=gaussian_filter(rgb.mean(axis=2),9);ratio=(.51/np.maximum(shade,.13))**.36
rgb=np.clip(rgb*ratio[:,:,None]*.86,0,1)
Image.fromarray(np.uint8(np.dstack((rgb,strength))*255)).save(D/'whole-pinna.png')
