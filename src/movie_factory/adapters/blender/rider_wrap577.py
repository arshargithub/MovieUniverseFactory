"""Cut a continuous, open-front overgarment from the fitted shirt surface."""
import numpy as np

class Wrap:
    def __init__(self,vertices,faces,neck_ids):
        p=np.array(vertices);x,y,z=p.T
        neck=p[neck_ids]
        torso=(abs(x)<.23)&(z>.9)&(z<1.62)
        levels=np.linspace(.9,1.61,18)
        cy=[];half=[]
        for level in levels:
            v=y[torso&(abs(z-level)<.028)]
            a,b=np.percentile(v,[3,97]) if len(v) else (-.12,.12)
            cy.append((a+b)/2);half.append(max(.045,(b-a)/2))
        depth=(np.interp(z,levels,cy)-y)/np.interp(z,levels,half)
        # The robe turns over the same shoulder into the back. Cut both
        # armholes continuously down to the side seams, leaving the sleeve free.
        shoulder_x=.213+.062*np.clip((z-1.40)/.16,0,1)
        arm=shoulder_x-abs(x)
        seam=x-(-.175+.65*(z-1.17))
        gap=.009+.06*np.clip((z-1.35)/.27,0,1)
        open_front=np.maximum((.10-depth)*.19,abs(seam)-gap)
        edge=np.minimum.reduce((arm,z-.923,open_front))
        n=len(vertices)
        tri=np.asarray(faces)
        self.tri=tri
        self.a=[];self.b=[];self.f=[];self.polys=[];self.material=[]
        ids={}
        def at(i,j,t):
            k=(i,) if i==j else tuple(sorted((i,j)))
            if k not in ids:
                ids[k]=len(self.a);self.a.append(i);self.b.append(j);self.f.append(t)
            return ids[k]
        for t in tri[np.any(edge[tri]>=0,axis=1)]:
            poly=[]
            for j,b in enumerate(t):
                a=t[j-1];ea,eb=edge[a],edge[b]
                if (ea>=0)!=(eb>=0):poly.append(at(a,b,ea/(ea-eb)))
                if eb>=0:poly.append(at(b,b,0))
            if len(set(poly))<3:continue
            for j in range(1,len(poly)-1):
                self.polys.append((poly[0],poly[j],poly[j+1]))
                margin=np.mean(open_front[t]);front=np.mean(depth[t])>.12
                self.material.append(1 if front and margin<.052 else 0)
        self.a=np.array(self.a);self.b=np.array(self.b);self.f=np.array(self.f)[:,None]
        # Broad ridges gather toward the crossed waist, with deeper folds at
        # the open front. Sleeves and neck seam taper down to a sewn edge.
        phase=54*x-13*z+1.2*np.sin(7*z+3*x)
        pleat=np.power((1+np.cos(phase))/2,2.8)
        front=np.clip((depth+.10)/.65,0,1)
        crest=.006+.024*pleat+.008*np.cos(28*x+17*z)**4
        rim=np.exp(-((open_front-.012)/.013)**2)
        ease=(.005+front*(crest+.012*rim))*(.35+.65*np.clip(arm/.033,0,1))
        for i in neck_ids:ease[i]=.002
        self.ease=ease
    def fit(self,pos):
        from mathutils import Vector
        p=np.array(pos);t=self.tri
        normals=np.zeros_like(p)
        cross=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]])
        for c in range(3):np.add.at(normals,t[:,c],cross)
        normals/=np.maximum(.000001,np.linalg.norm(normals,axis=1)[:,None])
        points=p+normals*self.ease[:,None]
        out=(1-self.f)*points[self.a]+self.f*points[self.b]
        return [Vector(v) for v in out]
