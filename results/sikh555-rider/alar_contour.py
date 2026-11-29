"""A soft return between the foreshortened nasal wall and cheek."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
base=Path('.runtime/factory-native/sikh552-rider-face-turban-c127-nosesection127-dress')
s=json.loads((base/'patch-evidence.json').read_text())['nasal_section']
z=np.asarray(s['depth'],float)
smooth=gaussian_filter(z,4.1)
np.savez_compressed('results/sikh555-rider/alar-contour-depth.npz',depth=z,fair=smooth,region=s['region'])
# Sample pigment variation from the actor's actual skin, excluding his
# shadow/nostril and the photographic background. Only the narrow diagonal
# needs new pigment. Let the native material handle the surrounding skin.
im=np.asarray(Image.open('.runtime/art-direction/sikh552-head/guides/fit-oblique.png').convert('RGB').resize((768,768),Image.Resampling.LANCZOS),float)/255
Y,X=np.mgrid[307:418,153:255]
sample=im[243+((Y-307)%88),245+((X-153)%62)]
fine=sample/np.maximum(.06,gaussian_filter(sample,(2.,2.,0)))
fine=np.clip(fine,.84,1.18)
skin=np.array([.42,.184,.104])
rgb=skin*(.75+.25*fine)
r=np.hypot((X-200-.66*(Y-369))/12,(Y-369)/15)
a=np.clip((2.14-r)/1.10,0,1);a=a*a*(3-2*a)
lat=np.clip((X-(180+.25*(Y-366)))/8,0,1);a*=lat*lat*(3-2*lat)
np.savez_compressed('results/sikh555-rider/alar-wall-tissue.npz',rgba=np.uint16(np.dstack((rgb,a))*65535+.5),region=[153,307,255,418])
