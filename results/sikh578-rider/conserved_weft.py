"""Restore material breadth along the free portion while keeping the upper corner tucked."""
import numpy as np
from scipy.optimize import brentq
from woven_pressure import pressure,D,smooth,actual_crossings
def fit(p):
    q=p.copy()
    for j in range(13,len(q)):
        i=np.arange(q.shape[1])
        pos=30-6*smooth((j-55)/13)
        root=np.interp(pos,i,q[j,:,2]);weight=1-smooth((i-pos)/3.)
        dz=(q[j,:,2]-root)*weight
        def span(s):
            row=q[j].copy();row[:,2]+=s*dz
            return np.linalg.norm(np.diff(row,axis=0),axis=1).sum()
        if (span(-.4)-2.055)*(span(.6)-2.055)<0:
            scale=brentq(lambda v:span(v)-2.055,-.4,.6)
            q[j,:,2]+=scale*dz
    return q
if __name__=='__main__':
    q=np.load(D/'worn-pressure-join.npz')['covered']
    for k in range(3):
        q=fit(q)
        print(k,len(actual_crossings(q)[0]),'widths',np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72,[0,50,100]),flush=True)
        if k<2:q=pressure(q)
    np.savez_compressed(D/'measured-worn-cotton.npz',covered=q)
