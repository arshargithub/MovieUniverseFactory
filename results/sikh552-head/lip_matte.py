"""Matte individual upper-lip hair from the same agreed four-view design."""
from turnaround_surface import D
import numpy as np
from PIL import Image
from scipy import ndimage as nd
im=np.asarray(Image.open(D/"actor-turnaround.png").convert("RGB").crop((0,0,543,724)))
yy,xx=np.indices(im.shape[:2]);r,g,b=im.astype(float).transpose(2,0,1)
xs=[185,207,225,245,264,280,292,300,311,328,345,364,381,399,414]
top=[439,428,414,405,399,395,397,401,395,398,404,416,425,434,438]
bottom=[472,478,478,461,447,436,429,429,433,439,452,462,477,476,468]
up=np.interp(xx,xs,top);down=np.interp(xx,xs,bottom)
hspan=np.clip((xx-xs[0])/12,0,1)*np.clip((xs[-1]-xx)/12,0,1)
edge=np.clip((yy-up+3)/7,0,1)*np.clip((down-yy+4)/9,0,1)
# Preserve high-frequency hairs at the borders and the few lighter fibres inside.
hair=np.clip((40.-(r-g))/19,0,1)*np.clip((124-r)/41,0,1)
alpha=edge*hspan*hair
near=nd.distance_transform_edt(alpha<.4,return_distances=False,return_indices=True)
rgb=im[near[0],near[1]].copy();rgb[alpha>.4]=im[alpha>.4]
Image.fromarray(np.dstack((rgb,(255*alpha).astype(np.uint8)))).save(D/"registered-moustache.png")
