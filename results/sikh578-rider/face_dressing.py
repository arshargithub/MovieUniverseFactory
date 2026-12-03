"""Lay the cheek return onto the measured groom without a projecting side pocket."""
import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter
from scipy.interpolate import RegularGridInterpolator
from fixed_cut_endpoints import D,G
from source_route import smooth
from fabric_proof import actual_crossings

def dress(q,blend,depth):
    out=q.copy();j=np.arange(len(q))
    # A taut weave spans individual curls. Use a neighborhood envelope
    # followed by a soft field over the actual worn jaw and cheek.
    rad=G['radius']
    hull=maximum_filter(rad,size=(5,7))
    hull=np.maximum(hull,gaussian_filter(hull,(2,5)))
    lookup=RegularGridInterpolator((G['z'],G['angle']),hull,bounds_error=False,fill_value=None)
    center=q.mean(1);heading=np.unwrap(np.arctan2(center[:,0],-center[:,1]))
    alpha=smooth((j-15)/12)*smooth((62-j)/13)
    for k,row in enumerate(q):
        if alpha[k]==0: continue
        r=np.linalg.norm(row[:,:2],axis=1);angle=np.arctan2(row[:,0],-row[:,1])
        target=lookup(np.c_[row[:,2],angle])
        relief=(r-r.min())*depth+.037
        rv=r+blend*alpha[k]*(target+relief-r)
        out[k,:,:2]=np.c_[np.sin(angle)*rv,-np.cos(angle)*rv]
    return out
if __name__=='__main__':
    q=np.load(D/'returned-cheek.npz')['covered']
    for b,relief in [(1,.4),(.96,.60),(.88,.7),(.76,.8)]:
        r=dress(q,b,relief);cross=len(actual_crossings(r)[0])
        print(b,relief,cross,'width',np.round(np.percentile(np.linalg.norm(np.diff(r,axis=1),axis=2).sum(1)*87.72,[0,50,100]),1),'length',np.round(np.linalg.norm(np.diff(r,axis=0),axis=2).sum(0)[::5]*87.72,1))
        if not cross:
            np.savez_compressed(D/'jaw-dressed.npz',covered=r);break
