"""Extract hair colour and lock direction from the approved true side study."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
from scipy.ndimage import distance_transform_edt
root=Path('results/sikh555-rider')
source=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB')
reference=source.resize((980,327),Image.Resampling.LANCZOS).crop((245,0,489,327)).resize((488,654),Image.Resampling.LANCZOS)
mask=Image.new('L',reference.size);draw=ImageDraw.Draw(mask)
draw.polygon([(64,423),(106,407),(140,404),(178,367),(209,342),(225,356),(230,393),(235,422),(232,457),(220,488),(210,513),(200,536),(180,556),(157,572),(132,583),(112,596),(72,601),(53,574),(44,544),(43,509),(49,473)],fill=255)
m=np.asarray(mask)>0
indices=distance_transform_edt(~m,return_distances=False,return_indices=True)
rgb=np.asarray(reference)[tuple(indices)]
edge=np.asarray(mask.filter(ImageFilter.GaussianBlur(9)),float)/255
# The atlas supplies hair colour only. Its edge mask excludes face and collar.
alpha=(np.clip(edge*.75,0,.75)*255).astype('uint8')
Image.fromarray(np.dstack((rgb,alpha))).save(root/'profile-lock-colour.png')
