"""Bend the free lower portion in space, retaining the already supported shoulder."""
import numpy as np
from scipy.optimize import brentq
from fabric_proof import actual_crossings
from intercourse_fit import D,eased

def relief(source):
    x,y,z=np.moveaxis(source.astype(float),-1,0)
    # Use depth beyond the jacket for fine folds. On an inward return the
    # same spatial map carries both plies, maintaining their layer order.
    weight=eased((-z-1.94)/.90)
    phase=x+.105*(z+2.7)+.025*np.sin(5*(z+2.9))
    crest=(.10*np.exp(-((phase+1.53)/.072)**2)+.072*np.exp(-((phase+1.33)/.055)**2)+
           .115*np.exp(-((phase+1.08)/.09)**2)+.070*np.exp(-((phase+.76)/.065)**2))
    free=eased((-z-2.45)/.85)
    dz=(.15*np.sin(6.1*(x+1.25))+.065*np.sin(13*(x+.82)))*free
    # Repack the width towards the center to pay for the depth of each
    # new crease. Keep fitted edge lengths in both states in millimetres.
    q=source.astype(float).copy()
    q[:,:,0]=-1.14+(x+1.14)*(1.-.065*weight)
    q[:,:,1]-=.55*weight*crest
    q[:,:,2]+=.55*dz
    return q.astype('f')
if __name__=='__main__':
    source=np.load(D/'seated-bearing-377.npz')['released']
    q=relief(source)
    for weight in [1.,.90,.8,.7,.6,.5,.4,.3,.2]:
        a=(source+weight*(q-source)).astype('f')
        n=len(actual_crossings(a)[0]);print(weight,n,np.percentile(np.linalg.norm(np.diff(a,axis=1),axis=2).sum(1)*87.72,[0,50,100]))
        if n==0:np.savez_compressed(D/'free-hem-384.npz',released=a);break
