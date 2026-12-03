"""Pay for the folds in actual cut width without allowing the strap to flatten them."""
import numpy as np
from scipy.optimize import brentq
from scipy.ndimage import gaussian_filter1d
from source_route import D,S,smooth,hits
from fabric_proof import actual_crossings
from folded_fall import pattern,Support
import json
src=np.load(D/'turned-weft-388.npz')['released']
new=pattern(src)
chart=json.loads((S/'contact-chart.json').read_text())
support=Support([chart['x'],chart['z'],chart['y']])
# Move each cross section forward as a unit. Vertex-by-vertex projection
# would stamp the hard step of the leather fitting onto the thin voile.
def bridge(q):
    need=np.maximum(0,q[:,:,1]-support.ceiling(q)).max(1);need[:17]=0
    need=np.maximum.reduce([v-.027*abs(np.arange(len(q))-i) for i,v in enumerate(need)])
    q[:,:,1]-=np.maximum(0,need)[:,None];return q
def widened(row,direction):
    mid=row.mean(0);delta=row-mid
    def line(k):return row+k*(delta@direction)[:,None]*direction[None,:]
    def residual(k):return np.linalg.norm(np.diff(line(k),axis=0),axis=1).sum()-2.05
    if residual(0)<0:return line(brentq(residual,0,8))
    return row
def test():
    for angle in [0,.15,-.22,.48,-.55,.90]:
        q=new.copy()
        for j in range(17,len(q)):
            q[j]=widened(q[j],np.array([np.cos(angle),np.sin(angle),0]))
        q=bridge(q).astype('f')
        a,b=actual_crossings(q)
        width=np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)
        print(angle,'cross',len(a),'width',np.round(87.72*width[[width.argmin(),width.argmax()]],2),'warp quantiles',np.linalg.norm(np.diff(q,axis=0),axis=2).sum(0)[::5].round(2),flush=True)
        if not len(a):
            np.savez_compressed(D/'supported-folds.npz',released=q);break
if __name__=='__main__':test()
