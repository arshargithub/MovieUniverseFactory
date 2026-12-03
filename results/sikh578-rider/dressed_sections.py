"""Fit a single curved hem around the throat, gathering excess width toward each ear."""
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.ndimage import gaussian_filter
from scipy.interpolate import RegularGridInterpolator
from cowl_on_jaw import D,B,smooth,actual_crossings
from common_width_dressing import true_width, bank
from returned_hem_corner import corner
from buckle_clearance import contact, obstacles

def wrap(seed):
    g=np.load(B/'posed-facial-envelope.npz')
    support=RegularGridInterpolator((g['z'],g['angle']),gaussian_filter(g['radius'],(.85,.80)),bounds_error=False,fill_value=None)
    dest=seed.copy()
    u=np.linspace(0.,1.,141)
    yarn=np.linspace(0,1,seed.shape[1])
    for j in range(13,77):
        original=seed[j]
        blend=smooth((j-12)/7)*smooth((77-j)/8)
        a=np.interp(j,[12,20,44,69,77],[-1.13,-.80,-.045,1.16,1.54])
        # A hanging lower edge is lowest at the throat. The same yarn is
        # gathered into deeper flutes as it approaches the temples.
        top=original[-1,2]
        bottom=-1.66+.96*(abs(np.sin(a))**1.32)
        az=a-.095*(1-u)*smooth((j-26)/28)
        z=bottom+(top-bottom)*u
        neck=np.interp(z,[-2.7,-1.65,-1.25,-1.,-.78,-.52,-.12,.2],[.52,.50,.52,.66,.88,.96,1.03,1.07])*(1-.20*np.sin(az)**2)
        base=np.maximum(support(np.c_[z,az])+.025,neck)
        h=u-.10*np.sin(a)-.15*abs(np.sin(a))**1.5
        fold=(.5+.5*np.cos(6*np.pi*h+.17*np.sin(3*a)))**1.65
        def sample(amplitude):
            radius=base+.043+amplitude*fold
            pt=np.c_[radius*np.sin(az),-radius*np.cos(az),z]
            arc=np.r_[0,np.linalg.norm(np.diff(pt,axis=0),axis=1).cumsum()]
            return np.array([np.interp(yarn*arc[-1],arc,c) for c in pt.T]).T
        def error(d):
            return np.linalg.norm(np.diff(sample(d),axis=0),axis=1).sum()-2.055
        amp=brentq(error,0,.75) if error(0)<0 else .015
        desired=sample(amp)
        hold=smooth((j-62)/10)*smooth((np.arange(len(original))-19)/5)
        dest[j]=original+blend*(1-hold[:,None])*(desired-original)
    return dest

if __name__=='__main__':
    base=np.load(D/'woven-neck-pattern.npz')['covered']
    q=wrap(base)
    print('covered',len(actual_crossings(q)[0]),'width mm',np.round(np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72,[0,50,100])),flush=True)
    if len(actual_crossings(q)[0])==0:np.savez_compressed(D/'curved-jaw-hem.npz',covered=q)
    a=np.load(D/'gathered-shoulder.npz')['released'];b=np.load(D/'shoulder-intrinsic.npz')['released']
    for tilt in (118,105,95):
        drape=corner(a+.78*(b-a),tilt,65,.45)
        r,off=bank(true_width(drape))
        print('release',tilt,len(actual_crossings(r)[0]),[len(contact(r,o)) for o in obstacles],np.round(87.72*off.max(),2),flush=True)
        if not len(actual_crossings(r)[0]) and not any(len(contact(r,o)) for o in obstacles):
            np.savez_compressed(D/'bent-corner-supported-fall.npz',released=r.astype('f'));break
