"""Trace the sloping shoulder's outer surface in sections transverse to the cotton."""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import PchipInterpolator
from buckle_clearance import D,obstacles,contact,actual_crossings
from source_route import smooth
class Chart:
    def __init__(self,q):
        base=np.concatenate(obstacles)
        self.center=gaussian_filter1d(q.mean(axis=1),5,axis=0)
        slope=np.gradient(self.center[:,1:],axis=0);self.t=slope/np.linalg.norm(slope,axis=1)[:,None]
        self.d=np.c_[-self.t[:,1],self.t[:,0]]
        self.tri=[]
        for j,center in enumerate(self.center):
            t,d=self.t[j],self.d[j]
            v=base[:,:,1:]@t;level=center[1:]@t
            good=(v.min(1)<=level+.62)&(v.max(1)>=level-.62)&(base[:,:,0].max(1)>-2.4)&(base[:,:,0].min(1)<-.04)
            ux=base[good,:,0];s=v[good];h=base[good,:,1:]@d
            x1,x2=(ux[:,1:]-ux[:,:1]).T;y1,y2=(s[:,1:]-s[:,:1]).T
            det=x1*y2-x2*y1;det=np.where(abs(det)>1.e-11,det,np.nan)
            self.tri.append((ux[:,0],s[:,0],x1,x2,y1,y2,det,h))
    def depth(self,j,x,t,default):
        ux,y,x1,x2,y1,y2,det,h=self.tri[j];xx=x[:,None]-ux;yy=t[:,None]-y
        a=(xx*y2-yy*x2)/det;b=(yy*x1-xx*y1)/det
        depths=np.where((a>=0)&(b>=0)&(a+b<=1),h[:,0]+a*(h[:,1]-h[:,0])+b*(h[:,2]-h[:,0]),np.inf)
        near=np.min(depths,axis=1,initial=np.inf)
        return np.where(np.isfinite(near),near,default)
def rest(seed):
    chart=Chart(seed)
    q=seed.copy()
    for j in range(19,56):
        row=seed[j];d=chart.d[j];t=chart.t[j]
        x=row[:,0];s=row[:,1:]@t;h=row[:,1:]@d
        floor=chart.depth(j,x,s,h+.02)
        # Only the troughs bear weight. Keep modest relief over the
        # supported fabric and bridge shallow gaps between the support points.
        u=np.linspace(0,1,len(x));raw=floor-h
        relief=.016+.070*(.5+.5*np.cos(5*np.pi*u+.25*j/55))**2
        delta=np.minimum(raw-.024,raw-relief)
        # Limit high differences across the fold at collar edge.
        low=np.min(delta[:,None]+.50*np.sqrt((x[:,None]-x)**2+(s[:,None]-s)**2),axis=0)
        change=np.clip(low,-.18,.22)*smooth((j-19)/7)*smooth((56-j)/9)
        q[j,:,1:]+=change[:,None]*d
    return q
if __name__=='__main__':
    base=np.load(D/'gathered-shoulder.npz')['released']
    p=rest(base)
    for a in (1.,.82,.65,.45):
        q=base+a*(p-base);print(a,len(actual_crossings(q)[0]),[len(contact(q,b)) for b in obstacles],flush=True)
    np.savez_compressed(D/'shoulder-intrinsic.npz',released=p)
