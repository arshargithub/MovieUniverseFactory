"""Measure the downward growth direction on the two registered hair studies."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter as blur
from PIL import Image
from mouth import warp, REF, M, B
D=Path(__file__).resolve().parent
def field(image):
    lum=np.array(image.convert('L'),float)
    dy,dx=np.gradient(blur(lum,1.3))
    xx,xy,yy=[blur(k,3.8) for k in (dx*dx,dx*dy,dy*dy)]
    ang=.5*np.arctan2(2*xy,xx-yy)
    co=np.cos(ang)
    slope=np.clip(-np.sin(ang)/np.maximum(.34,co),-1.20,1.20)
    # Flat, mostly horizontal bands at the garment or face edge do not
    # constitute evidence for a horizontal lock.
    confidence=np.hypot(xx-yy,2*xy)/(xx+yy+3)*np.clip((co-.12)/.47,0,1)
    return (slope*confidence).astype('f')
profile=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').crop((0,0,488,654))
np.savez_compressed(D/'lower-flow.npz',front=field(warp(REF,M,B)),side=field(profile))
