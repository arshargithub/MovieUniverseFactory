"""Compare large-scale band direction separately from individual-hair direction."""
import sys,numpy as np
from scipy.ndimage import gaussian_filter
from pathlib import Path
from mouth import warp,REF,M,B,frame
def scores(pic):
    f=np.array(pic.convert('L'),float);out={}
    for s in (1.,3.,7.):
        y,x=np.gradient(gaussian_filter(f,s))
        y,x=y[523:641,282:480],x[523:641,282:480]
        jxx,jxy,jyy=[gaussian_filter(g,4*s) for g in (x*x,x*y,y*y)]
        theta=.5*np.arctan2(2*jxy,jxx-jyy);weight=np.hypot(jxx-jyy,2*jxy)
        out[s]=round(float((np.sin(theta)**2*weight).sum()/weight.sum()),3)
    return out
if __name__=='__main__':print('Horizontal tangent energy by Gaussian scale',scores(warp(REF,M,B)),scores(frame(sys.argv[1],int(sys.argv[2]),'front')))
