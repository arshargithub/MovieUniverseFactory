"""Matched directional hair variation in the frontal and side construction studies."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as blur
from mouth import warp, REF, M, B, frame
D=Path(__file__).resolve().parent
def save(view,ref,render):
    target=np.asarray(ref.convert('L'),float)
    actual=np.asarray(render.convert('L'),float)
    atlas=np.asarray(Image.open(D/f'pigment-{view}.png')).copy()
    # Remove the studio's broad light gradient. Preserve both the long,
    # winding locks and the small tonal gaps between their component fibres.
    target=target-blur(target,27)
    field=(blur(target,.55)-.5*blur(target,2.6))*.90 + .88*blur(target,3)
    current=blur(actual,3.2)-blur(actual,21)
    pigment=np.clip(32+1.18*field-.68*current,4,105)
    atlas[:,:,0]=np.uint8(np.round(255*pigment/110.))
    if view=='front':
        y,x=np.indices(actual.shape)
        # Include existing growth on either side of the mouth while preserving
        # bare lip / underlip, which are distinct meshes.
        cheek=np.clip((abs(x-382)-57)/20,0,1)*np.clip((y-435)/35,0,1)*np.clip((543-y)/30,0,1)
        atlas[:,:,1]=np.maximum(atlas[:,:,1],np.uint8(255*cheek))
    Image.fromarray(atlas).save(D/f'locks-{view}.png')
save('front',warp(REF,M,B),frame('lowerrooted562',197,'front'))
src=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg')
save('side',src.crop((0,0,488,654)),frame('lowerrooted562',197,'profile').crop((145,59,633,713)))
