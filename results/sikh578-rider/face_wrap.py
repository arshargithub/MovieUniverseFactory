"""Wrap the same material breadth in two shallow overlapping folds across the face."""
from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from freeze_utils import inputs
from knife_fit import D
from bias_pleat import smooth
from fabric_proof import actual_crossings
sys.path.insert(0,'results/sikh574-cloth')
from obstacles import head_field,evaluate

def wrapped():
    original=np.load(D/'seated-bias-375.npz')['covered'].astype('d');n,m=original.shape[:2]
    field,heights=head_field()
    # These are offsets in a meridian of the actual face. The long faces
    # of the laps turn back into two narrow, rounded folds toward the skin.
    profile=np.array([[-1.17,.12],[-.92,.16],[-.68,.18],[-.49,.17],[-.46,.145],[-.50,.123],
        [-.68,.095],[-.72,.075],[-.69,.057],[-.50,.050],[-.40,.067],[-.24,.14],
        [-.15,.16],[-.12,.14],[-.17,.119],[-.28,.096],[-.31,.076],[-.27,.061],
        [-.16,.060],[-.05,.085],[0,.085]])
    ab=np.r_[0,np.cumsum(np.linalg.norm(np.diff(profile,axis=0),axis=1))]
    uv=PchipInterpolator(ab,profile)(np.linspace(0,ab[-1],151))
    def radius(h,z):
        probes=np.column_stack((np.sin(h),-np.cos(h),z))
        return 1+evaluate(probes,field,heights)[0]
    path=original.mean(1);bearing=np.unwrap(np.arctan2(path[:,0],-path[:,1]))
    goal=original.copy()
    for j in range(17,75):
        tint=smooth((j-16)/13)*smooth((75-j)/13)
        # Positional continuity at the ear and under the lowest turn is
        # fixed. The cloth spans the mouth and beard at the riding camera.
        angle=bearing[j];top=np.max(original[j,:,2])
        def surface(scale):
            z=top+uv[:,0]*scale
            heading=angle+(.045*np.sin(np.pi*j/(n-1)))*(z-top)
            radial=radius(heading,z)
            # Under tension the bridge spans cavities in the facial surface.
            # Interpolate only the broad contour, reserving the local pleat depth.
            r=np.maximum(gaussian_filter1d(radial,6),radial)+uv[:,1]+.065
            return np.column_stack((r*np.sin(heading),-r*np.cos(heading),z))
        lo,hi=.50,1.35
        for _ in range(16):
            mid=(lo+hi)/2;q=surface(mid)
            length=np.linalg.norm(np.diff(q,axis=0),axis=1).sum()
            if length>2.06:hi=mid
            else:lo=mid
        q=surface((lo+hi)/2);arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
        desired=np.column_stack([np.interp(np.linspace(0,arc[-1],m),arc,q[:,k]) for k in range(3)])
        goal[j]=original[j]+tint*(desired-original[j])
    return original,goal

if __name__=='__main__':
    b,g=wrapped();hits=actual_crossings(g)
    print('crossings',len(hits[0]),np.unique((hits[0]-360)//60+17,return_counts=True))
    d=np.linalg.norm(np.diff(g,axis=1),axis=2).sum(1);w=np.linalg.norm(np.diff(g[17:],axis=0),axis=2)/(4.17/77)
    print('width mm',np.percentile(d*87.72,[0,10,50,90,100]),'warp',np.percentile(w,[0,1,99,100]))
    np.save('/private/tmp/mf578-face-guide.npy',g)
