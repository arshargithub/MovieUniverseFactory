"""Re-seat the packed end at the fixed bearing, checking the actual whole strip."""
from pathlib import Path
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import maximum_filter1d
from intercourse_fit import D,fit,eased
from clear_temple import clear
from fabric_proof import actual_crossings

def fit_seat():
    chart=np.load(D/'temple-section-381.npz')
    old=np.load(D/'seated-bearing-377.npz')['covered']
    q=fit(chart,old)
    q=clear(q,chart)
    # Do not count variable mesh spacing as extra cloth length. Redistribute
    # entire cross-sections together to preserve their registration in the folds.
    centers=q.mean(1);ds=np.linalg.norm(np.diff(centers,axis=0),axis=1)
    s=np.r_[0.,np.cumsum(ds)]
    target=s.copy();target[43:]=np.linspace(s[43],s[-1],len(s)-43)
    new=np.stack([np.interp(target,s,v) for v in q.reshape(len(q),-1).T],1).reshape(q.shape)
    print('fit',len(actual_crossings(new)[0]),'weft',np.percentile(np.linalg.norm(np.diff(new,axis=1),axis=2).sum(1)*87.72,[0,50,100]),
          'warp',np.percentile(np.linalg.norm(np.diff(new,axis=0),axis=2)*77/4.17,[0,50,99,100]))
    return new.astype('f')
if __name__=='__main__':np.savez_compressed(D/'seam-fold-383.npz',covered=fit_seat())
