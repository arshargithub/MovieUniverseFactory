"""Resolve true cloth intersections by separating the overlapping plies in depth."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import factorized
from scipy.optimize import minimize
from fabric_proof import actual_crossings
from movie_factory.adapters.blender.rider_fabric578 import layout

def barycentric(p,tri):
    m=np.column_stack((tri[0]-tri[2],tri[1]-tri[2]))
    if abs(np.linalg.det(m))<1e-10:return None
    a,b=np.linalg.solve(m,p-tri[2]);return np.array([a,b,1-a-b])

def overlap(a,b):
    points=[]
    for tri,other in ((a,b),(b,a)):
        for p in tri:
            w=barycentric(p,other)
            if w is not None and min(w)>=-1e-6:points.append(p)
    for i in range(3):
        for j in range(3):
            x=a[(i+1)%3]-a[i];y=b[(j+1)%3]-b[j]
            m=np.column_stack((x,-y))
            if abs(np.linalg.det(m))<1e-10:continue
            s,t=np.linalg.solve(m,b[j]-a[i])
            if min(s,t)>=-1e-7 and max(s,t)<=1+1e-7:points.append(a[i]+s*x)
    return np.unique(np.round(points,8),axis=0)

def resolve(src,guide,iterations=12):
    n,m=src.shape[:2];ret=src.copy()
    v,fs=layout(ret)
    tr=np.array([[f[0],f[i],f[i+1]] for f in fs for i in range(1,len(f)-1)])
    # Map actual mixed-resolution triangles back to the material grid.
    ids=np.arange(n*m).reshape(n,m)
    flat=np.r_[ids[:17,::3].ravel(),ids[17:].ravel()]
    tri=flat[tr];a=src.reshape(-1,3);g=guide.reshape(-1,3)
    count=n*m
    pairs=np.vstack([np.column_stack((ids[:-1].ravel(),ids[1:].ravel())),np.column_stack((ids[:,:-1].ravel(),ids[:,1:].ravel()))])
    rr=np.repeat(np.arange(len(pairs)),2)
    L=sparse.csr_matrix((np.tile([1.,-1.],len(pairs)),(rr,pairs.ravel())),shape=(len(pairs),count))
    h=(L.T@L).tocsc();free=ids[17:].ravel()
    H=sparse.eye(count,format='csc')+.85*h+2*(h@h)
    solve=factorized(H[free][:,free].tocsc())
    seen=set();rows=[];vals=[];cols=[];rhs=[]
    for _ in range(iterations):
        aa,bb=actual_crossings(ret)
        if not len(aa):return ret
        for x,y in zip(aa,bb):
            key=tuple(sorted((x,y)))
            if key in seen:continue
            seen.add(key);fi,bi=tri[x],tri[y]
            if (fi%m).mean()>(bi%m).mean():fi,bi=bi,fi
            sf=a[fi][:,[0,2]];sb=a[bi][:,[0,2]]
            for p in overlap(sf,sb):
                fw=barycentric(p,sf);bw=barycentric(p,sb)
                if fw is None or bw is None:continue
                row=len(rhs);rows.extend([row]*6);cols.extend([*fi,*bi]);vals.extend([*-fw,*bw])
                rhs.append(.012+(fw@a[fi,1]-bw@a[bi,1]))
        if not rhs:break
        mat=sparse.csr_matrix((vals,(rows,cols)),shape=(len(rhs),count))[:,free]
        b=np.asarray(rhs)
        def dual(mu):
            nodal=mat.T@mu;disp=solve(nodal)
            return .5*nodal@disp-mu@b+5e-10*(mu@mu),mat@disp-b+1e-9*mu
        sol=minimize(dual,np.zeros(len(b)),jac=True,method='L-BFGS-B',bounds=[(0,None)]*len(b),options={'maxiter':200,'ftol':1.e-14,'gtol':1.e-9})
        ret.reshape(-1,3)[free,1]=a[free,1]+solve(mat.T@sol.x)
    return ret
