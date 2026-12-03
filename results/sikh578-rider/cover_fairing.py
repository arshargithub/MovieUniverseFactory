"""Round the visible face folds, then recover the original warp and weft."""
import sys
import numpy as np
from scipy import sparse
sys.path.insert(0,'results/sikh555-rider')
from material_fit import fit
from bias_pleat import softened_cover,smooth
from movie_factory.adapters.blender.rider_fabric578 import subdivide

def wrap(coarse):
    original=subdivide(coarse,3);guide=softened_cover(coarse)
    phase=smooth((np.arange(len(guide))-16)/14)*smooth((76-np.arange(len(guide)))/15)
    # Open downwards across the beard, maintaining the eye line and tuck.
    guide[:,:,2]-=.18*(1-np.linspace(0,1,31))[None,:]*phase[:,None]
    direction=np.mean(guide[:,:,:2],axis=1);direction[:,1]-=.06
    direction/=np.linalg.norm(direction,axis=1,keepdims=True)
    guide[:,:,:2]+=.035*phase[:,None,None]*direction[:,None,:]
    pins=np.zeros(original.shape[:2],dtype=bool);pins[:17]=True;pins[-4:]=True
    guide[pins]=original[pins]
    # Use the exact yarn dimensions of the starting wrap. Keep the fit
    # close to this broad profile, and the cut and the loaded ends fixed.
    def space(q):
        return sparse.csr_matrix((0,q.size)),np.empty(0)
    softened=fit(original,guide,pins,space,[(12,.11,2.0,1.),(18,.065,.25,.5)],initial=guide)
    mix=smooth((np.arange(len(guide))-22)/9)[:,None,None]
    return original+(softened-original)*mix
