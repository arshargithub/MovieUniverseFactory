"""Test the existing accordion as a folded bundle under the measured sewn-side turn."""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import distance_transform_edt
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from intercourse_fit import D,eased
from fabric_proof import actual_crossings

src=Path('.runtime/factory-native/sikh552-rider-face-turban-c385-mounted578-dress')
chart=np.load(src/'sewn-ear-pocket.npz')
def surface(name):
    a=chart[name];inds=distance_transform_edt(~np.isfinite(a),return_distances=False,return_indices=True)
    return RegularGridInterpolator((chart['z'],chart['y']),a[tuple(inds)],bounds_error=False,fill_value=None)
skin=surface('skin');crown=surface('crown')
orig=np.array(json.loads(Path('.runtime/factory-native/sikh552-rider-face-turban-c329-shamla574-dress/patch-evidence.json').read_text())['original_seam'])
def transform(q,k):
    center=q[0].mean(0);result=q.copy().astype(float)
    for j in range(24):
        w=1.-eased((j-3)/21)
        v=q[j]-center;rot=Rotation.from_rotvec(k[:3]*w).as_matrix()
        result[j]=v@rot.T+center+w*k[3:]
    return result
def trial():
    a=np.load(D/'seated-bearing-377.npz')['released'];b=np.load(D/'two-sided-fit-384.npz')['covered']
    def residual(k):
        hidden=np.vstack([transform(v[:24],k)[:4].reshape(-1,3) for v in [a,b]])
        yz=hidden[:,[2,1]];x=hidden[:,0]
        # Surface x is negative on the rider's right. Keep the folded
        # selvage underneath the crown and outside the ear/temple.
        return np.r_[np.minimum(0,x-crown(yz)-.015)*20,
                     np.minimum(0,skin(yz)-x-.012)*20,
                     .30*k[:3],1.1*(k[3:]-[.035,.045,.17])]
    res=least_squares(residual,[0.,-.6,0.,.03,.05,.18],bounds=([-1.4,-1.5,-1.,-.16,-.1,.06],[1.4,1.5,1.,.18,.22,.32]),max_nfev=75)
    r=transform(a,res.x).astype('f');c=transform(b,res.x).astype('f')
    print('rigid rotation, shift mm',np.round(res.x[:3],3),np.round(res.x[3:]*87.72,1))
    for name,p in [('release',r),('cover',c)]:
        yz=p[:4,:,[2,1]].reshape(-1,2);x=p[:4,:,0].ravel()
        print(name,'self contact',len(actual_crossings(p)[0]),'skin and exterior clearance mm',np.round([min(skin(yz)-x)*87.72,min(x-crown(yz))*87.72],2),'width',np.ptp(np.linalg.norm(np.diff(p[:24],axis=1),axis=2).sum(1)*87.72))
    return r,c,res.x
if __name__=='__main__':
    r,c,k=trial();np.savez_compressed(D/'buried-gather-study.npz',released=r,covered=c,rigid=k,original=orig)
