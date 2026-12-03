"""Bridge the current worn face with a continuous tensioned profile above the beard."""
from pathlib import Path
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from fixed_cut_endpoints import D,N,deficit
from source_route import smooth
from fabric_proof import actual_crossings
import numpy as np
import json

def bridge(q):
    r=q.astype('d').copy()
    j=np.arange(len(r))
    base=q.mean(1);t=np.unwrap(np.arctan2(base[:,0],-base[:,1]))
    # Center each meridian over the supporting hair. Borrow clearance from
    # neighboring meridians so the sheet crosses hollows without puckering.
    # Move a whole meridian at once to preserve the folded material breadth.
    normal=np.c_[np.sin(t),-np.cos(t)]
    need=np.zeros(len(r))
    for k,line in enumerate(q):
        if not 12<=k<=63:continue
        points=np.concatenate([line[:-1]*(1-u)+line[1:]*u for u in [0,.25,.50,.75,1.]])
        need[k]=np.max(deficit(points))
    # Use the smallest smooth envelope over the contact field, including
    # negative ease where the old mask was already standing off the cheek.
    curve=np.maximum.reduce([v-.031*abs(j-i) for i,v in enumerate(need)])
    curve=gaussian_filter1d(curve,1.1)
    curve=np.maximum(curve,need)
    w=smooth((j-10)/6)*smooth((66-j)/6)
    r[:,:,:2]+=w[:,None,None]*curve[:,None,None]*normal[:,None,:]
    return r
def arclength(x):return np.linalg.norm(np.diff(x,axis=0),axis=2).sum(0)*87.72
if __name__=='__main__':
    q=np.load(D/'returned-cheek.npz')['covered'];r=bridge(q)
    print('ray fit',arclength(r)[::3].round(1),len(actual_crossings(r)[0]))
