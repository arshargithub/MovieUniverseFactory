"""Trace graded longitudinal folds across an actual cotton-width section."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from fabric_proof import actual_crossings

def smooth(x):
    t=np.clip(x,0.,1.);return t*t*(3.-2.*t)

def textile(a):
    out=a.astype(float).copy()
    # Cross-section along the selvage in material order. The two outside
    # leaves double back. A short return separates the central folds.
    anchors=np.array([[.22,-.17,.32],[.09,-.16,.30],[0,-.11,.25],
        [.03,-.067,.17],[.24,-.047,.07],[.42,-.09,.02],[.53,-.135,.005],
        [.51,-.088,-.06],[.46,-.048,-.11],[.63,-.028,-.14],[.74,-.075,-.10],
        [.80,-.12,-.06],[.78,-.065,-.10],[.74,-.030,-.16],[.92,-.04,-.20],
        [1.03,-.092,-.20],[1.14,-.063,-.19],[1.18,-.03,-.22]])
    dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(anchors,axis=0),axis=1))]
    spline=PchipInterpolator(dist,anchors,axis=0)
    trace=spline(np.linspace(0,dist[-1],601))
    def profile(size,loft):
        x,y,z=trace.T
        form=np.column_stack([x*size,y*loft,z])
        arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(form,axis=0),axis=1))]
        return np.column_stack([np.interp(np.linspace(0,arc[-1],31),arc,v) for v in form.T])
    for j in range(3,78):
        row=out[j];mid=row.mean(0);f=j/77
        # Keep the tip anchored and the folds developing on the body.
        # In the sewn gathering, turn width into narrow plies alongside
        # the neck instead of projecting in a ball by the beard.
        if j<22:
            yz=row[:,1:]-mid[1:]
            angle=.55*np.sin(np.pi*(j-2)/21)
            row[:,1]=mid[1]+yz[:,0]*np.cos(angle)-yz[:,1]*np.sin(angle)
            row[:,2]=mid[2]+yz[:,0]*np.sin(angle)+yz[:,1]*np.cos(angle)
        if j<31:continue
        blend=smooth((j-31)/27)
        scale=1.+.08*f
        profile0=profile(scale,1.1+.50*np.sin(3.3*f))
        profile0-=profile0.mean(0)
        # Follow the existing shoulder-to-chest course. Put the shorter
        # outer leaf in front, allowing the lower hem behind it to show.
        profile0[:,0]*=1.05
        goal=profile0+mid
        goal[:,1]-=.06
        row[:]=row*(1-blend)+goal*blend
    return out.astype('f')
