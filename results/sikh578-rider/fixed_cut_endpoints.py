"""Test a common longer cut against the mounted hair and glove-free riding coat."""
from pathlib import Path
from scipy import sparse
import numpy as np
import sys
sys.path.insert(0,'results/sikh555-rider')
from material_fit import fit,cloth_metric
from source_route import D,S,smooth
from fabric_proof import actual_crossings
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import maximum_filter
import json
N=next(Path('.runtime/factory-native').glob('*c391-mounted578-dress'));G=np.load(N/'posed-facial-envelope.npz')
fh=RegularGridInterpolator((G['z'],G['angle']),maximum_filter(G['radius'],size=(3,5)),bounds_error=False,fill_value=None)
def deficit(v):
    a=np.arctan2(v[:,0],-v[:,1]);return fh(np.c_[v[:,2],a])-np.hypot(v[:,0],v[:,1])+.035
def study(name,cut):
    if name=='covered':
        raw=np.asarray(json.loads((N/'patch-evidence.json').read_text())['native_render_paths'][name])
    else:raw=np.load(D/'corrected-bearing.npz')['released'].astype('d')
    q=raw.copy()
    # Sample the actually resolved upper fan, then refine by material
    # coordinate. Select the same yarns on both wearing states.
    rows=np.r_[0:78:2,77];cols=np.arange(0,31,3)
    q=q[rows][:,cols]
    j,i=np.meshgrid(rows,cols,indexing='ij')
    rest=np.stack((2.05*i/30,cut*j/77,0*i),axis=2)
    pins=j==0
    if name=='covered':pins|=(j>=74)
    front=j.ravel()
    def collision(v):
        a=np.where((front>=15)&(front<=60))[0] if name=='covered' else np.empty(0,'i')
        d=deficit(v[a]) if len(a) else np.empty(0);a=a[d>0];d=d[d>0]
        grad=np.empty((len(a),3));dy=.001
        for k in range(3):
            q0=np.zeros(3);q0[k]=dy
            grad[:,k]=(-(deficit(v[a]+q0)-deficit(v[a]-q0))/(2*dy)).clip(-5,5)*20
        mat=sparse.csr_matrix((grad.ravel(),(np.repeat(np.arange(len(a)),3),(a[:,None]*3+np.arange(3)).ravel())),shape=(len(a),v.size))
        return mat,20*d
    p=fit(rest,q,pins,collision,[(14,.18,1.3,.7),(35,.24,.3,.25)],initial=q)
    warp=np.linalg.norm(np.diff(p,axis=0),axis=2).sum(0)*87.72
    print(name,cut,'lengths_mm',np.round(warp,1),'width_mm',np.percentile(np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)*87.72,[0,50,100]).round(1),'offset_mm',np.percentile(np.linalg.norm(q-p,axis=2)*87.72,[50,95,100]).round(1),flush=True)
    return p
if __name__=='__main__':
    for length in (4.95,):
        pts={k:study(k,length) for k in ['released','covered']}
        np.savez_compressed(D/'woven-metric-controls.npz',**pts)
