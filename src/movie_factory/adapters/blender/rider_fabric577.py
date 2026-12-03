"""Relax stretched cloth edges and hinges while pinning openings to the rider."""
import numpy as np


class Cloth:
    def __init__(self, points, polygons):
        self.count=len(points)
        faces=[(f[0],f[i],f[i+1]) for f in polygons for i in range(1,len(f)-1)]
        edges={}
        for f in faces:
            for i,a in enumerate(f):
                b=f[(i+1)%3];edge=tuple(sorted((a,b)))
                edges.setdefault(edge,[]).append(f[(i+2)%3])
        self.edges=np.asarray(list(edges))
        hinge=[tuple(sorted(v)) for v in edges.values() if len(v)==2 and v[0]!=v[1]]
        self.pairs=np.concatenate((self.edges,np.asarray(hinge)))
        self.pins=np.zeros(len(points),dtype=bool)
        for edge,v in edges.items():
            if len(v)==1:self.pins[list(edge)]=True
        a,b=self.pairs.T;self.length=np.linalg.norm(points[a]-points[b],axis=1)
        self.k=np.r_[np.ones(len(self.edges)),np.full(len(hinge),.38)]
        self.counts=np.bincount(a,weights=self.k,minlength=len(points))+np.bincount(b,weights=self.k,minlength=len(points))
        # Reproduce the exact midpoint subdivision ordering used by the donor.
        self.levels=[]
        count=len(points)
        for _ in range(2):
            mid={};refined=[]
            def split(a,b):
                edge=tuple(sorted((a,b)))
                if edge not in mid:mid[edge]=count+len(mid)
                return mid[edge]
            for a,b,c in faces:
                x,y,z=split(a,b),split(b,c),split(c,a)
                refined.extend(((a,x,z),(x,b,y),(z,y,c),(x,y,z)))
            self.levels.append(np.asarray(list(mid)));faces=refined;count+=len(mid)

    def solve(self, initial, project=None):
        p=initial.copy();a,b=self.pairs.T
        weight=(~self.pins).astype(float)
        share=weight[a]/np.maximum(1,weight[a]+weight[b])
        for step in range(95):
            edge=p[b]-p[a]
            length=np.linalg.norm(edge,axis=1)
            bias=np.clip(1-self.length/np.maximum(1.e-8,length),-.5,.75)
            adjustment=edge*(bias*self.k)[:,None]
            dp=np.zeros_like(p)
            np.add.at(dp,a,share[:,None]*adjustment)
            np.add.at(dp,b,-(1-share[:,None])*adjustment)
            p+=(1.4*dp/np.maximum(1,self.counts[:,None])+.002*(initial-p))*weight[:,None]
            if project and (step%8==7 or step==94):project(p,weight)
        return p

    def interpolate(self, coarse):
        out=coarse
        for e in self.levels:out=np.vstack((out,(out[e[:,0]]+out[e[:,1]])/2))
        return out
