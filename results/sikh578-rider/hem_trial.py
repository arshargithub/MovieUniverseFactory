"""Fit and independently screen the photographed asymmetric hem on the current torso."""
import numpy as np
from fabric_proof import actual_crossings
from release_pleats import textile,smooth
from freeze_utils import inputs
from fit_textile import fit
from intercourse_fit import D

def trial():
    a=np.load(D/'seated-bearing-377.npz')['released'].astype(float)
    goal=textile(a)
    _,_,_,chart=inputs()
    gen=fit(a,a,chart,placement=lambda *_:goal)
    for s in [1.,.9,.75,.60,.45]:
        # Keep the settled shoulder exactly where it bears on the coat.
        # The new hem influences only free cloth below the contact region.
        w=smooth((np.arange(78)-42)/15)[:,None,None]*s
        p=((1-w)*a+w*gen).astype('f')
        print(s,len(actual_crossings(p)[0]),np.percentile(np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)*87.72,[0,100]),flush=True)
        if not len(actual_crossings(p)[0]):
            np.savez_compressed(D/'released-edge-trial.npz',released=p);break
if __name__=='__main__':trial()
