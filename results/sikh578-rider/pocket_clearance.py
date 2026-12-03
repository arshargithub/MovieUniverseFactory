"""Measure connected open space from the current wrap hem to the temple above the ear."""
from pathlib import Path
import numpy as np
from scipy.ndimage import label,binary_erosion
def opening(path):
    f=np.load(path);yy=f['y'];zz=f['z'];top=f['crown'];head=f['skin'];Y,Z=np.meshgrid(yy,zz)
    hem=f['hem'][None,:]
    # Thickness of the existing crown away from the sewn gathering is
    # 0.012 scene units. Signed radial gap is an upper bound on normal room.
    gap=(top-head-.012)*87.72
    out={}
    for mm in [0.,.4,1.,2.,3.,4.,6.]:
        good=np.isfinite(gap)&(gap>=mm)
        labs,n=label(good,np.ones((3,3)))
        enter=(Z<=hem+.027)&good
        target=(Y>-.20)&(Y<.26)&(Z>.10)&(Z<.53)&good
        entries=set(labs[enter])- {0};dest=set(labs[target])-{0}
        common=entries&dest
        reachable=np.isin(labs,list(common))
        vals=Y[enter&reachable]
        out[mm]=dict(connected=bool(common),entry_y_span=[round(float(vals.min()),3),round(float(vals.max()),3)] if len(vals) else [],direct_at_ear=bool(np.any(enter&reachable&(Y>-.28)&(Y<.32))))
    return out
if __name__=='__main__':
 import sys,json
 print(json.dumps(opening(sys.argv[1]),indent=2))
