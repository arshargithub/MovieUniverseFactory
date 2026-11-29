"""Recover a bounded matte skin colour patch from the actor and neutral-clay controls."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image
ROOT=Path('.runtime/factory-native')
def read(p):return np.array(Image.open(p).convert('RGB').resize((768,768),Image.Resampling.LANCZOS),float)/255.
s=read('.runtime/art-direction/sikh552-head/guides/fit-oblique.png')
w=read(next(ROOT.glob('*c126-alarwall126-source-oblique-bare/frame.png')))
clay=read(next(ROOT.glob('*c127-nosesection127-nasal-clay/frame.png')))
y,x=np.indices(s.shape[:2]);skin=(x>175)&(x<224)&(y>335)&(y<390)
r=np.hypot((x-201-.49*(y-368))/22,(y-366)/29)
ring=skin&(r>1.05)&(r<1.6)
gain=np.median((w[ring]+.032)/(s[ring]+.032),axis=0)
target=np.minimum(s*gain,1)
lighting=gaussian_filter(clay,(2.35,2.35,0))
raw=.41*np.maximum(.03,(target+.025)/(lighting+.025))**2.60
# Skin pigment must stay smooth across the foreshortened tip. Keep fine
# reference variation but prevent highlights or creases from becoming ink.
broad=gaussian_filter(raw,(3.5,3.5,0))
detail=raw/np.maximum(broad,.015)
value=np.clip(broad*np.clip(detail,.88,1.12),[.09,.038,.016],[.68,.39,.23])
t=np.clip((1.77-r)/.78,0,1);mask=t*t*(3-2*t)
x0,y0,x1,y1=153,307,255,418
rgba=np.dstack((value,mask))[y0:y1,x0:x1]
np.savez_compressed('results/sikh555-rider/alar-matte.npz',rgba=(rgba*65535+.5).astype(np.uint16),region=[x0,y0,x1,y1])
