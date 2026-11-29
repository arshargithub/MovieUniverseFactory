from pathlib import Path
import numpy as np
from PIL import Image
src=Image.open('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png').convert('RGB')
rng=np.random.default_rng(55606)
tiles=[]
for x,y,w,h in [(218,275,28,77),(245,269,33,81),(201,272,30,69),(270,275,24,64)]:
    box=tuple(round(v*k) for v,k in zip([x,y,x+w,y+h],[src.width/467,src.height/700]*2))
    tile=np.array(src.crop(box).resize((144,384),Image.Resampling.LANCZOS))
    v,u=np.mgrid[0:1:384j,-1:1:144j]
    ridge=np.interp(u[0],np.linspace(-1,1,70),rng.uniform(-1,1,70))
    edge=np.clip((1-abs(u)+.040*np.sin(21*v+4*u)+.023*np.sin(40*v+8*u))/.24,0,1)
    ends=.91+.05*np.cos(3*u)+.034*np.sin(16*u)+.028*ridge
    alpha=edge*np.clip((ends-v)/.16,0,1)*np.clip(v/.19,0,1)
    tiles.append(np.dstack((tile,np.uint8(255*alpha))))
Image.fromarray(np.concatenate(tiles,axis=1)).save(Path('results/sikh556-beard/portrait-locks.png'))
