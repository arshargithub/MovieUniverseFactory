"""Trace the visible crest of the governing portrait at native comparison scale."""
import numpy as np
from scipy.ndimage import gaussian_filter,median_filter
from sources import refs,view,d
from PIL import ImageDraw
def outline():
    pic=refs()[1]
    ar=np.array(pic.convert('L'),float)
    # Anchor at the visible changes in lap direction. Refine on the sky-to-indigo edge.
    keys=np.array([(175,228),(191,214),(206,194),(227,176),(247,156),(261,146),(283,135),(306,124),(330,114),(352,107),(365,102),(388,98),(410,96),(424,99),(437,101),(449,95),(458,95),(469,99),(484,105),(498,113),(511,132),(524,147),(534,162)])
    xs=np.arange(keys[0,0],keys[-1,0]+1);guess=np.interp(xs,keys[:,0],keys[:,1])
    a=gaussian_filter(ar,.65)
    offsets=np.arange(-9,10);ys=guess.astype(int)[:,None]+offsets
    edge=(a[ys-2,xs[:,None]]-a[ys+2,xs[:,None]])
    strength=edge-.42*np.abs(offsets)[None,:]
    scores=strength[0].copy();prev=[]
    for i in range(1,len(xs)):
        diff=offsets[None,:]-offsets[:,None]
        c=scores[:,None]-.85*np.abs(diff)-.30*diff**2
        ix=c.argmax(axis=0);prev.append(ix);scores=strength[i]+c[ix,np.arange(len(ix))]
    path=[scores.argmax()]
    for row in prev[::-1]:path.append(row[path[-1]])
    top=ys[np.arange(len(xs)),path[::-1]]
    return xs,median_filter(top,3)
if __name__=='__main__':
    xs,ys=outline();im=refs()[1].copy();dr=ImageDraw.Draw(im)
    dr.line(list(zip(xs.tolist(),ys.tolist())),fill='#ee6820',width=1)
    im.crop((140,75,558,267)).resize((745,342)).save('/private/tmp/trace565.jpg')
