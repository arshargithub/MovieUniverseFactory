"""Apply proven material controls as smooth fields, retaining resolved contact geometry."""
from pathlib import Path
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from source_route import D,S,smooth
from fixed_cut_endpoints import N
import json
from fabric_proof import actual_crossings

def corrected(name):
    base=np.array(json.loads((N/'patch-evidence.json').read_text())['native_render_paths'][name])
    control=np.load(D/'woven-metric-controls.npz')[name]
    src=np.load(D/'corrected-bearing.npz')['released'] if name=='released' else base
    rows=np.r_[0:78:2,77];cols=np.arange(0,31,3)
    change=control-src[rows][:,cols]
    j,i=np.indices(src.shape[:2])
    field=RegularGridInterpolator((rows,cols),change)
    for weight in [1,.85,.7,.54,.33]:
        p=src+weight*field(np.stack((j,i),-1))
        width=np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)*87.72
        warp=np.linalg.norm(np.diff(p,axis=0),axis=2).sum(0)*87.72
        cross=len(actual_crossings(p)[0])
        print(name,weight,'crossings',cross,'width',np.round([min(width),max(width)],1),'length',np.round([min(warp),max(warp)],1),flush=True)
    return p
if __name__=='__main__':
    for state in ['released','covered']:corrected(state)
