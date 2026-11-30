"""Derive hair-only albedo for the three-dimensional reference-guided outer coat."""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as blur
from mouth import warp,REF,M,B
D=Path(__file__).resolve().parent
for side,img in [('front',warp(REF,M,B)),('side',Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').crop((0,0,488,654)))]:
    p=np.array(img.convert('RGB'),float);y=p@np.array([.28,.55,.17])
    # Suppress the portrait lighting without discarding medium-size wave structure.
    y=np.clip(35+(y-blur(y,28))*(1.24 if side=='front' else 1.11)+.28*(blur(y,28)-34),6,115)
    rgb=np.stack([y*1.06,y*.99,y*.92],axis=-1)
    Image.fromarray(rgb.round().clip(0,255).astype('uint8')).save(D/f'coat-{side}.png')
