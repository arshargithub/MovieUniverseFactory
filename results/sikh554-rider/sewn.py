"""Solve two draped configurations simultaneously for a shared material metric."""
from fabric import *
from scipy.sparse import coo_matrix, vstack, hstack, eye, diags
from scipy.sparse.linalg import spsolve
ctr=np.arange(len(i))
cols=np.r_[3*i,3*i+1,3*i+2,3*j,3*j+1,3*j+2];rows=np.tile(ctr,6)
def jac(v):
    vec=A@v.reshape(-1,3);length=np.linalg.norm(vec,axis=1);u=vec/(length*denom)[:,None]
    return coo_matrix((np.r_[-u[:,0],-u[:,1],-u[:,2],u[:,0],u[:,1],u[:,2]],(rows,cols)),shape=(len(i),2574)).tocsr(),length
def obstacle(v,field,margin,free):
    p=v.reshape(-1,3);x,y,z=p.T;a=np.arctan2(x,-y);r=np.maximum(.0001,np.hypot(x,y))
    gap=lookup(field,z,a)+margin-r
    inds=np.flatnonzero((gap>0)&free)
    a=a[inds];z=z[inds];r=r[inds];x=x[inds];y=y[inds];gap=gap[inds]
    dz=(lookup(field,z+.006,a)-lookup(field,z-.006,a))/.012
    da=(lookup(field,z,a+.008)-lookup(field,z,a-.008))/.016
    u=np.column_stack((x/r+da*y/r**2,y/r-da*x/r**2,-dz))
    J=coo_matrix((u.ravel(),(np.repeat(np.arange(len(inds)),3),(3*inds[:,None]+np.arange(3)).ravel())),shape=(len(inds),2574)).tocsr()
    return J,gap
# The closed nose/cheek panel may form fine slack folds. Its tucked terminal
# and the mesh boundary remain fixed in the anatomical fitting.
freeA=np.ones(858,bool);freeA[:11]=False
freeB=freeA.copy();freeB[-55:]=False
def join(p,q,targetp,targetq,iters=120):
    p=p.reshape(-1,3).copy();q=q.reshape(-1,3).copy()
    tp=targetp.reshape(-1,3);tq=targetq.reshape(-1,3)
    select=np.r_[np.repeat(freeA,3),np.repeat(freeB,3)]
    anchor=np.r_[np.repeat(.007,2574),np.repeat(.025,2574)][select]
    for it in range(iters):
        ja,la=jac(p);jb,lb=jac(q);delta=(lb-la)/denom
        # Broadphase lateral support; the ear tip is allowed inside the cloth of the crown.
        sa,pa=obstacle(p,body,.030,freeA)
        sb,pb=obstacle(q,np.maximum(body,hair),.035,freeB & (np.arange(858)//11>=10) & (np.arange(858)//11<65))
        J=vstack((hstack((ja,-jb)),hstack((sa,sparse.csr_matrix((len(pa),2574))))*4,hstack((sparse.csr_matrix((len(pb),2574)),sb))*4)).tocsr()[:,select]
        rhs=np.r_[delta,pa*4,pb*4];pred=(np.r_[(tp-p).ravel(),(tq-q).ravel()])[select]
        coef=anchor*(1 if it<35 else .2 if it<70 else .04)
        dx=spsolve((J.T@J+diags(coef+.032)).tocsc(),J.T@rhs+coef*pred)
        full=np.zeros(5148);full[select]=dx
        step=full.reshape(2,-1,3)
        # Limit individual changes when adjacent facets approach a small fold.
        f=min(1.,.024/(abs(step).max()+1e-10))
        def error(aa,bb):
            sd=(lens(aa)-lens(bb))/denom
            da=obstacle(aa,body,.030,freeA)[1]
            db=obstacle(bb,np.maximum(body,hair),.035,freeB & (np.arange(858)//11>=10) & (np.arange(858)//11<65))[1]
            return sd@sd+16*(da@da+db@db)
        before=error(p,q)
        for back in (1.,.5,.25,.125,.0625,.03125):
            pp=p+back*f*step[0];qq=q+back*f*step[1]
            if error(pp,qq)<=before:break
        else:
            # The geometry has converged with this tether. Give priority
            # to intrinsic length after acquiring the two fitting poses.
            if it<70:continue
            pp=p+f*.0125*step[0];qq=q+f*.0125*step[1]
        p,q=pp,qq
        if it%20==0:print(it,round(abs(delta).max(),5),round(np.linalg.norm(rhs),3),round(f,3),flush=True)
    return p.reshape(78,11,3),q.reshape(78,11,3)
if __name__=='__main__':
    s=np.load(D/'draped-test.npz')
    p,q=join(s['loose'],s['covered'],s['guide'],s['covered'],180)
    ratio=lens(p)/lens(q)
    print('same cotton',ratio.min(),ratio.max(),'tip',p[-1].mean(0),flush=True)
    np.savez_compressed(D/'sewn-endpoints.npz',loose=p,covered=q)
