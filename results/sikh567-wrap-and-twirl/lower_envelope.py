"""Compare lower lobe breadth and side-to-chin slope without counting neck or cloth."""
from pathlib import Path
import sys,json
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter
sys.path.insert(0,'results/sikh565-crown')
from boards import view,refs
d=Path('results/sikh567-wrap-and-twirl')
def native(n,slug,k):
    im=view(n,k,slug)
    if k=='profile':im=im.crop((145,59,633,713))
    a=np.asarray(im,dtype=float);r,g,b=a.transpose(2,0,1)
    hair=(r<91)&(r-g<19)&(g-b<16)&(b<r+5)&(r>3)
    if k=='front':
        y,x=np.indices(hair.shape)
        hair&=(x>np.interp(y,[540,590,630,655,680,710],[238,248,260,277,296,317]))&(x<521)
        ys=[565,595,615,630,645,655,665,675,682,688,693,698]
    else:
        hair[:,:13]=False;hair[:,249:]=False
        ys=[535,550,560,570,580,590,600,605,610,615,620,625,630,635]
    dense=gaussian_filter(hair.astype(float),2.3)>.64
    edges=[];dr=ImageDraw.Draw(im)
    for y in ys:
        ids=np.where(dense[y])[0]
        if len(ids)<3:continue
        lo,hi=map(int,(ids[0],ids[-1]))
        edges.append((y,lo,hi))
        dr.line((lo-5,y,lo+5,y),fill='#6affcf',width=2);dr.line((hi-5,y,hi+5,y),fill='#6affcf',width=2)
    box=(205,495,551,722) if k=='front' else (12,450,245,653)
    im.crop(box).resize((2*(box[2]-box[0]),2*(box[3]-box[1]))).save(d/f'lower-breadth-{n}-{k}.jpg',quality=94)
    return edges
if __name__=='__main__':
    n,tag=int(sys.argv[1]),sys.argv[2]
    e={k:native(n,tag,k) for k in ('front','profile')}
    (d/f'lower-envelope-{n}.json').write_text(json.dumps(e)+'\n')
    print(e)
