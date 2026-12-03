"""Recover yarn length over a continuous support spanning the raised metal fittings."""
import numpy as np


class Support:
    def __init__(self,chart):
        self.x,self.z,q=chart
        self.x=np.asarray(self.x);self.z=np.asarray(self.z)
        q=np.asarray(q,dtype=float)
        self.valid=np.isfinite(q)
        q=np.where(self.valid,q,30.)
        # The textile bridges a buckle before touching the shirt. Bound
        # the ramp to its high points along both material directions.
        for _ in range(17):
            x,z=self.x,self.z
            f=np.pad(q,1,mode='edge')
            q=np.minimum.reduce([q,f[:-2,1:-1]+(z[1]-z[0])*.90,f[2:,1:-1]+(z[1]-z[0])*.90,
                f[1:-1,:-2]+(x[1]-x[0])*.90,f[1:-1,2:]+(x[1]-x[0])*.90])
        self.y=q
    def ceiling(self,p):
        a=(p[...,0]-self.x[0])/(self.x[1]-self.x[0]);b=(p[...,2]-self.z[0])/(self.z[1]-self.z[0])
        i=np.floor(a).astype(int).clip(0,len(self.x)-2);j=np.floor(b).astype(int).clip(0,len(self.z)-2)
        u=(a-i).clip(0,1);v=(b-j).clip(0,1)
        q=self.y
        y=(1-v)*((1-u)*q[j,i]+u*q[j,i+1])+v*((1-u)*q[j+1,i]+u*q[j+1,i+1])
        return np.where(self.valid[j,i] & (a>=0)&(a<len(self.x)-1)&(b>=0)&(b<len(self.z)-1),y-.04,30.)
    def project(self,p):
        bound=self.ceiling(p)
        v=np.maximum(0,p[:,:,1]-bound);v[:15]=0
        center=(p[1:,1:]+p[:-1,1:]+p[1:,:-1]+p[:-1,:-1])*.25
        face=np.maximum(0,center[:,:,1]-self.ceiling(center))
        face[:15]=0
        for i,j in ((0,0),(0,1),(1,0),(1,1)):
            target=v[i:i+len(v)-1,j:j+v.shape[1]-1];np.maximum(target,face,out=target)
        p[:,:,1]-=v


