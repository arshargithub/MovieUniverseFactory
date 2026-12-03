"""Bridge the covered groom without driving whole courses out from the cheek."""
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import maximum_filter
from worn_join import D,B,smooth,actual_crossings

def pressure(q):
    g=np.load(B/'posed-facial-envelope.npz')
    shape=maximum_filter(g['radius'],(3,3))
    face=RegularGridInterpolator((g['z'],g['angle']),shape,bounds_error=False,fill_value=None)
    a=np.arctan2(q[:,:,0],-q[:,:,1]);r=np.linalg.norm(q[:,:,:2],axis=2);z=q[:,:,2]
    jj,ii=np.indices(a.shape)
    mobile=smooth((jj-9)/5)*(1-smooth((jj-62)/8)*smooth((ii-17)/7))
    d=face(np.dstack((z,a)))+.028-r
    rr=mobile*np.logaddexp(0,32*d)/32
    p=q.copy();p[:,:,:2]+=rr[:,:,None]*q[:,:,:2]/r[:,:,None]
    return p
if __name__=='__main__':
    q=np.load(D/'soft-jaw-cotton.npz')['covered']
    p=pressure(q);print('cross',len(actual_crossings(p)[0]),'width',np.percentile(np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)*87.72,[0,50,100]),flush=True)
    np.savez_compressed(D/'worn-pressure-join.npz',covered=p)
