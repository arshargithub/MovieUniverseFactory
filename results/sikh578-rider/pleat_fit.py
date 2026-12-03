"""Transfer the photo outline onto the collision-free simulation in invertible shears."""
from pathlib import Path
import json
import numpy as np
from bias_pleat import smooth, softened_cover
from cloth_support import Support
from fit_textile import fit
from fabric_proof import actual_crossings
from movie_factory.adapters.blender.rider_fabric578 import subdivide
D=Path('results/sikh578-rider')

def outline(base,source,support):
    original=np.load(D/'seated-cut-374.npz')['released'].astype('d')
    q=original.copy()
    x,y,z=q.transpose(2,0,1)
    # Preserve the existing folded-over outside ply. Broaden the outer
    # margin progressively down the chest. The lower border should open.
    reach=smooth((-z-1.10)/2.5)
    x-=reach*(.10+.48*smooth((-x-.38)/1.00))
    # A sheared hem gives the far, middle and near plies different falls.
    # The nearer return takes the highest line across the lower panel.
    lift=(.12+.31*np.exp(-((x+1.47)/.34)**2)
          -.13*np.exp(-((x+1.88)/.23)**2)-.20*np.exp(-((x+.61)/.19)**2))
    z+=lift*reach
    # The outside ply comes progressively forward to clear the underlying
    # layer, while the body can continue to rest on the band.
    y-=reach*(.11*np.exp(-((x+1.55)/.29)**2))
    return q

def solve():
    from freeze_utils import inputs
    sim,coarse,covered,chart=inputs()
    q=fit(sim,subdivide(coarse,3),chart,placement=outline)
    w=softened_cover(covered)
    for k,a in [('released',q),('covered',w)]:
        hits=actual_crossings(a);yarn=np.linalg.norm(np.diff(a[17:],axis=0),axis=2)/(.05415584)
        print(k,len(hits[0]),np.percentile(yarn,[0,1,99,100]), flush=True)
    return q,w
if __name__=='__main__':
    q,w=solve();np.savez_compressed('/private/tmp/mf578-bias-native-fit.npz',released=q,covered=w)

def material_cover(coarse):
    simple=subdivide(coarse,3)
    rounded=softened_cover(coarse)
    for row in range(17,len(rounded)-1):
        p=rounded[row].copy()
        if np.max(abs(p-simple[row]))<1e-8:continue
        top=p[:,2].max()
        profile=top-p[:,2]
        width=np.linalg.norm(np.diff(simple[row],axis=0),axis=1).sum()
        lo,hi=1.,4.
        for _ in range(30):
            scale=(lo+hi)*.5
            p[:,2]=top-scale*profile
            if np.linalg.norm(np.diff(p,axis=0),axis=1).sum()<width:lo=scale
            else:hi=scale
        p[:,2]=top-(lo+hi)*.5*profile
        # Keep every material course the same length; the broader vertical
        # wrap exposes fewer hard pleat noses. Fit both ends exactly as tied.
        rounded[row]=p
    return rounded

def mounted_fit():
    from freeze_utils import inputs
    _,_,covered,_=inputs()
    pack=np.load('/private/tmp/mf578-bias-native-fit.npz')
    retained=np.load(D/'seated-cut-374.npz')['released']
    phase=smooth((np.arange(len(retained))-23)/14)[:,None,None]
    q=retained*(1-phase)+pack['released']*phase
    return q,material_cover(covered)
