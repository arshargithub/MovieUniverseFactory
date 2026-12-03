"""Seat constant-breadth courses together so bridging metal never lengthens a weft."""
from bridged_hardware import np,D,obstacles,contact,actual_crossings
from source_route import smooth
from scipy.ndimage import gaussian_filter1d
from pathlib import Path
import json
def true_width(points):
    q=points.copy().astype(float)
    width=np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)
    j=np.arange(len(q));flex=smooth((j-16)/8)
    factor=1.+flex*(2.055/width-1)
    anchor=q.mean(1,keepdims=True)
    q=anchor+(q-anchor)*factor[:,None,None]
    return q
def bank(q):
    j=np.arange(len(q)); shift=np.zeros(len(q))
    for _ in range(30):
        p=q.copy();p[:,:,1]-=shift[:,None]
        hits=np.unique(np.concatenate([contact(p,b) for b in obstacles]))
        if not len(hits):return p,shift
        local=np.min(abs(j[:,None]-hits[None,:]),axis=1)
        shift+=.023*np.exp(-(local/5.5)**2)
        # Prefer a shallow, continuous approach to a metal fitting.
        shift=np.max(shift[:,None]-.032*abs(j[:,None]-j),axis=0)
    return p,shift
if __name__=='__main__':
    q=np.load(D/'supported-turn.npz')['released']
    q,shift=bank(true_width(q))
    print('front offsets',np.round(shift[::5]*87.72,1),'intersections',len(actual_crossings(q)[0]),'width',np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72,[0,50,100]),flush=True)
    np.savez_compressed(D/'common-breadth-release.npz',released=q.astype('f'))
