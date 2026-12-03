"""Quilt cloth-only brush marks from the production portrait into a directional tile."""
from pathlib import Path
import numpy as np
from PIL import Image
src=Path('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png')
source=np.asarray(Image.open(src).convert('RGB').crop((806,1058,982,1234)),float)
rng=np.random.default_rng(577)
size=512;patch=80;overlap=22;step=patch-overlap
out=np.zeros((size+patch,size+patch,3))
for y in range(0,size,step):
    for x in range(0,size,step):
        existing=out[y:y+patch,x:x+patch]
        best=None;cost=float('inf')
        for j in range(26):
            a,b=rng.integers(0,len(source)-patch+1,size=2)
            v=source[a:a+patch,b:b+patch]
            score=(np.mean((existing[:overlap]-v[:overlap])**2) if y else 0)+(np.mean((existing[:,:overlap]-v[:,:overlap])**2) if x else 0)
            if score<cost:cost,best=score,v
        alpha=np.ones((patch,patch));feather=.5-.5*np.cos(np.linspace(0,np.pi,overlap))
        if y:alpha[:overlap]*=feather[:,None]
        if x:alpha[:,:overlap]*=feather[None,:]
        out[y:y+patch,x:x+patch]=existing*(1-alpha[:,:,None])+best*alpha[:,:,None]
out=out[:size,:size].copy()
for axis in [0,1]:
    q=np.swapaxes(out,0,axis);edge=(q[0]+q[-1])/2
    for i in range(16):
        t=(1-i/16)**2
        q[i]=q[i]*(1-t)+edge*t;q[-i-1]=q[-i-1]*(1-t)+edge*t
out=(out-np.median(out,axis=(0,1)))*1.12+np.array([64,49,37])
Image.fromarray(np.uint8(np.clip(out,0,255))).save('results/sikh577-drape/walnut-canvas.png')
