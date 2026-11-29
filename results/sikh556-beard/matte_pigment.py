from pathlib import Path
from PIL import Image
import numpy as np
d=Path('results/sikh556-beard')
original=Image.open('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png').convert('RGB')
old=Image.open(d/'portrait-locks.png').convert('RGBA')
tiles=[]
for i,(x,y,w,h) in enumerate([(72,173,18,55),(92,185,19,58),(112,175,20,59),(129,174,17,53)]):
    sc=original.width/800
    rgb=np.array(original.crop(tuple(round(a*sc) for a in [x,y,x+w,y+h])).resize((144,384),Image.Resampling.LANCZOS)).astype(float)
    grey=rgb@np.array([.24,.63,.13]);lo,hi=np.percentile(grey,[4,97])
    value=.047+.13*np.clip((grey-lo)/(hi-lo),0,1)**.84
    color=255*value[:,:,None]*np.array([1.06,.985,.95])
    alpha=np.array(old.crop((144*i,0,144*i+144,384)))[:,:,3]
    tiles.append(np.dstack((color,alpha)).astype('uint8'))
Image.fromarray(np.concatenate(tiles,axis=1)).save(d/'matte-locks.png')
