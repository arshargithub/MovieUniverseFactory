"""Isometric contact correction against measured radial sections of the fitted head and shoulders."""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

HINGES=np.array([1,3,5,8,11,14,18,22,26,30,34,38,42,47,52,57,62,67,72])
Z0=-3.34
DZ=.026
NA=176
DA=2*np.pi/NA

def sections(bpy,objects):
    g=bpy.context.evaluated_depsgraph_get()
    trees=[BVHTree.FromObject(o,g) for o in objects]
    nz=199;rad=np.zeros((nz,NA))
    for k in range(NA):
        a=k*DA;direction=Vector((np.sin(a),-np.cos(a),0));start=direction*4
        for i in range(nz):
            start.z=Z0+i*DZ
            rad[i,k]=max([0.]+[float(p.dot(direction)) for tree in trees if (p:=tree.ray_cast(start,-direction,5)[0]) is not None])
    return rad

def lookup(field,z,a):
    ai=(a/DA)%NA;zi=np.clip((z-Z0)/DZ,0,len(field)-1.00001)
    j=np.floor(ai).astype(int);i=zi.astype(int);u=ai-j;v=zi-i
    x=field[i,j]*(1-u)+field[i,(j+1)%NA]*u
    y=field[i+1,j]*(1-u)+field[i+1,(j+1)%NA]*u
    return (1-v)*x+v*y

def rotation(axis,theta):
    x,y,z=axis
    K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
    return np.eye(3)+np.sin(theta)*K+(1.-np.cos(theta))*(K@K)

def bend(p,angles):
    value=p.copy();R=np.eye(3);t=np.zeros(3)
    for j,k in enumerate(HINGES):
        axis=p[k,-1]-p[k,0];axis/=np.linalg.norm(axis)
        pivot=p[k].mean(0);nr=R@rotation(axis,angles[j]);t+=(R-nr)@pivot;R=nr
        chunk=slice(k+1,HINGES[j+1]+1 if j<len(angles)-1 else 78)
        value[chunk]=p[chunk]@R.T+t
    return value

def repair(poses,field,margin=.033):
    n=len(HINGES);Id=np.eye(n);delta=np.diff(Id,axis=0)
    rows=np.broadcast_to(np.arange(78)[:,None],(78,11)).ravel()
    def distances(p):
        xyz=p.reshape(-1,3);x,y,z=xyz.T;a=np.arctan2(x,-y)
        r=np.maximum(np.hypot(x,y),.001)
        surface=lookup(field,z,a)
        ddz=(lookup(field,z+.009,a)-lookup(field,z-.009,a))/.018
        dda=(lookup(field,z,a+.012)-lookup(field,z,a-.012))/.024
        D=np.column_stack((x/r+dda*y/r**2,y/r-dda*x/r**2,-ddz))
        return r-surface,D
    result=[];angles=[]
    for i,original in enumerate(poses):
        p=original.astype(float)
        x=np.zeros(n) if not angles else angles[-1].copy()
        # Clear the true skin even while slipping the terminal out of the fold.
        u=i/(len(poses)-1)
        desired=np.minimum(np.maximum(rows-1,0)*.009,margin)
        if i==len(poses)-1:
            result.append(original);angles.append(np.zeros(n));continue
        for _ in range(40):
            pt=bend(p,x);d,normal=distances(pt);bad=(d<desired)&(rows>=2)
            if not bad.any():break
            ids=rows[bad];vs=pt.reshape(-1,3)[bad]
            axis=pt[HINGES,-1]-pt[HINGES,0];axis/=np.linalg.norm(axis,axis=1)[:,None]
            dp=np.cross(axis[None,:,:],vs[:,None,:]-pt[HINGES].mean(1)[None,:,:])
            J=np.sum(dp*normal[bad,None,:],axis=-1)*(ids[:,None]>HINGES)
            reg=.060
            A=np.vstack((J,reg*Id,.065*delta));b=np.r_[desired[bad]-d[bad],-reg*x,-.065*delta@x]
            step=np.linalg.lstsq(A,b,rcond=1e-7)[0];step*=min(1,.13/(abs(step).max()+1e-12))
            score=((desired[bad]-d[bad])**2).sum()+reg**2*np.sum(x*x)
            for f in (1.,.5,.25,.1):
                nx=x+f*step
                nd,_=distances(bend(p,nx))
                next_score=np.square(np.maximum(0,desired[rows>=2]-nd[rows>=2])).sum()+reg**2*np.sum(nx*nx)
                if next_score<score:break
            else:break
            x=nx
        result.append(bend(p,x).astype('f'));angles.append(x)
    return np.array(result),np.array(angles)
