"""Fade the frontal study before its projection runs tangent to the temple."""
import numpy as np
from PIL import Image
from pathlib import Path
d=Path('results/sikh564-crown')
front=np.array(Image.open(d/'winding-checked.png')).astype(float)
side=np.array(Image.open(d/'frontal-cotton.png')).astype(float)
angle=np.linspace(-np.pi,np.pi,front.shape[1])
# Sharply foreshortened source pixels cannot describe a surface in profile.
# Retain the independently observed side winding outside the frontal patch.
t=np.clip((1.32-angle)/.42,0,1);t=(t*t*(3-2*t))[None,:,None]
tex=np.rint(t*front+(1-t)*side).astype('uint8')
assert np.array_equal(tex[:,angle>1.32],side[:,angle>1.32])
assert np.array_equal(tex[:,angle<.89],front[:,angle<.89])
Image.fromarray(tex).save(d/'front-and-side.png')
