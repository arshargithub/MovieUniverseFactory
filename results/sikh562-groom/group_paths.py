"""Trace independent medium and long lock centre lines back from the source's free ends."""
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter as blur,map_coordinates
from PIL import Image
from mouth import REF,M,B,warp
D=Path(__file__).resolve().parent
rng=np.random.default_rng(205562)
ref=warp(REF,M,B);side=Image.open('results/sikh555-rider/graduated560-180-review/reference-and-native-profile.jpg').crop((0,0,488,654))
controls=[([225,238,256,275,295,314,333,358,382,405,426,450,471,490,504,515,528],[519,556,595,627,650,664,681,687,691,688,682,668,653,635,605,550,519]),
          ([28,37,49,64,80,97,111,127,144,162,180,196,215,237],[510,566,595,607,613,610,603,599,590,575,555,531,501,454])]
records=[];opts=[]
for index,img in enumerate([ref,side]):
    lum=np.array(img.convert('L'),float);vy,vx=np.gradient(blur(lum,2.))
    xx,xy,yy=[blur(k,4.7) for k in (vx*vx,vx*vy,vy*vy)]
    ang=.5*np.arctan2(2*xy,xx-yy)
    # Double-angle representation avoids sign jumps near vertical or horizontal.
    co=np.cos(2*ang);si=np.sin(2*ang)
    def get(layer,p):return map_coordinates(layer,[[p[1]],[p[0]]],order=1,mode='nearest')[0]
    for tier in [0,1,2]:
        n=(21 if index==0 else 14)+tier*3;centers=np.linspace(*((241,507) if not index else (44,222)),n)+rng.uniform(-3.3,3.3,n)
        for x in centers:
            hem=np.interp(x,*controls[index]);offset=[rng.uniform(-2,6),rng.uniform(18,52),rng.uniform(57,92)][tier]
            reach=rng.uniform(59,119) if not tier else rng.uniform(55,92)
            y=hem-offset;p=np.array([x,y]);line=[p.copy()];last=np.array([0.,-1.]);phase=rng.uniform(0,6.28)
            for j in range(46):
                probe=p.copy()
                probe[1]=min(probe[1],np.interp(probe[0],*controls[index])-12)
                a=np.arctan2(get(si,probe),get(co,probe))*.5
                tangent=np.array([-np.sin(a),np.cos(a)]);tangent*=1 if tangent@last>=0 else -1
                tangent[1]-=.72
                tangent[0]+=.12*np.sin(phase+4.3*j/46)
                last=.67*last+.33*tangent;last/=np.linalg.norm(last)
                p=p+last*reach/46;line.append(p.copy())
            guide=np.array(line[::-1]);w=rng.uniform(6.0,10.3) if not tier else rng.uniform(5,9.2)
            records.append(guide);opts.append([index,tier,w,phase,rng.uniform(.83,1.14)])
np.savez_compressed(D/'lock-centrelines.npz',path=np.array(records,dtype='f'),opt=np.array(opts,dtype='f'))
