"""Fiber coverage for individually curled jaw locks, sampled from the approved beard."""
from PIL import Image,ImageDraw
from random import Random
from math import sin,pi
import numpy as np
from fit import G,MASTER
rng=Random(55220);photo=np.array(Image.open(MASTER).convert('RGB'));W,H=176,448;atlas=Image.new('RGBA',(W*8,H));
for tile in range(8):
    im=Image.new('RGBA',(W,H));dr=ImageDraw.Draw(im);swing=rng.uniform(-.18,.18);phase=rng.uniform(-2,2)
    for fiber in range(370):
        u=rng.gauss(0,.195);phase2=rng.uniform(-.35,.35);length=rng.uniform(.74,.99)-min(.23,abs(u)*.34);offset=rng.uniform(-.11,.11);wave=rng.uniform(.7,1.3);src_x=rng.randrange(475,625);src_y=rng.randrange(600,735);grey=rng.uniform(-3,5);last=None
        for j in range(45):
            t=j/44.;y=.006+t*length;es=(.58+.54*sin(t*pi))*(1-.94*t**2)+.13*t**4
            x=.50+u*es+swing*t+.088*sin(t*6.7+phase+phase2)*t+offset*t**1.7+.027*wave*sin(t*10+phase2+u*3)*t
            pos=(round(x*W),round(y*H));pix=photo[src_y+int(t*51),src_x+int(5*sin(t*6))].astype(float);v=np.clip(.86*pix.mean()+grey+6*sin(phase2+u*4+t*6),6,98);a=int(238*(1-.74*t**4)*min(1,.24+t*9));col=(int(v*1.07),int(v*.99),int(v*.93),a)
            if last is not None:dr.line((last,pos),fill=col,width=2 if fiber%5 else 1)
            last=pos
    atlas.paste(im,(tile*W,0))
atlas.save(G/'jaw-locks.png')
