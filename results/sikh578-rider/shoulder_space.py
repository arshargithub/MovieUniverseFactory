"""Measure support beside the shoulder strap in physically posed garment sections."""
import numpy as np
from pathlib import Path
D=Path('.runtime/factory-native/sikh552-rider-face-turban-c384-mounted578-dress')
data=np.load(D/'mounted-fitting-surfaces.npz')
def upper(v,f,x,y):
    pts=v[f]
    keep=(pts[:,:,0].min(1)<=x)&(pts[:,:,0].max(1)>=x)&(pts[:,:,1].min(1)<=y)&(pts[:,:,1].max(1)>=y)
    a=pts[keep];p=a[:,1]-a[:,0];q=a[:,2]-a[:,0];dx=x-a[:,0,0];dy=y-a[:,0,1]
    det=p[:,0]*q[:,1]-p[:,1]*q[:,0];ok=abs(det)>1.e-9
    u=(dx*q[:,1]-dy*q[:,0])/np.where(ok,det,1);w=(p[:,0]*dy-p[:,1]*dx)/np.where(ok,det,1)
    ok&=(u>=0)&(w>=0)&(u+w<=1)
    z=(a[:,0,2]+u*p[:,2]+w*q[:,2])[ok]
    return z.max() if z.size else np.nan
if __name__=='__main__':
    X=np.arange(-2.6,-.34,.035)
    for y in [-.42,-.55,-.7,-.9,-1.1]:
        coat,band=[np.array([upper(data['v'+str(i)],data['f'+str(i)],x,y) for x in X]) for i in [0,1]]
        # The horizontal shoulder ledge ends where the sleeve slopes down.
        cut=np.nanmax(coat)-.32
        zon=X[np.isfinite(coat)&(coat>=cut)];strp=X[np.isfinite(band)&(band>=cut)]
        print('depth',y,'supported coat x',np.round([min(zon),max(zon)],2),'band x',np.round([min(strp),max(strp)],2) if len(strp) else [])
