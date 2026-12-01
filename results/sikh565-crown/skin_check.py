from sources import view
import numpy as np
from scipy.ndimage import binary_erosion,label
def check(n,slug):
    out={}
    for k in ('front','left','right'):
        old=np.array(view(233,k,'planes565'),float);cur=np.array(view(n,k,slug),float)
        r,g,b=old.transpose(2,0,1);y=np.arange(len(old))[:,None]
        cotton=(b>r*1.15+3)&(b>g*1.09)&(r<126)&(y>100)&(y<468)
        safe=binary_erosion(cotton,iterations=4)
        r,g,b=cur.transpose(2,0,1)
        skin=(r>g*1.12+5)&(r>b*1.34+6)&(r>59)
        groups,_=label(safe&skin);out[k]=int(max(np.bincount(groups.ravel())[1:],default=0))
    return out
if __name__=='__main__':
 import sys
 print(check(int(sys.argv[1]),sys.argv[2]))
