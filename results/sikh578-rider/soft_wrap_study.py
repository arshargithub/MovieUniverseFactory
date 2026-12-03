"""Trace the smallest material change that eases the ridges in the mask."""
import numpy as np
from cover_ease import open_panel
from intercourse_fit import D,eased
from fabric_proof import actual_crossings

def study():
    original=np.load(D/'seated-bearing-377.npz')['covered']
    soft=open_panel(original)
    pocket=np.load(D/'two-sided-fit-384.npz')['covered']
    for amount in [.32,.48,.64]:
        # The checked temple and its adjacent feeder folds are held. Work
        # solely on the cloth over the nose, cheeks and the edge of the jaw.
        taper=eased((55-np.arange(len(original)))/12.)[:,None,None]
        p=pocket+amount*taper*(soft-original)
        ds=np.linalg.norm(np.diff(p,axis=0),axis=2)*87.72
        crossings=len(actual_crossings(p)[0])
        print('spread',amount,'crossings',crossings,'vertical mm',round(np.ptp(p[36,:,2])*87.72,1),
              'length mm',np.percentile(ds.sum(0),[0,50,100]).round(1),'breadth mm',np.percentile(np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)*87.72,[0,100]).round(1))
        if amount==.48:np.savez_compressed(D/'cheek-diagnostic-385.npz',covered=p.astype('f'))
if __name__=='__main__':study()
