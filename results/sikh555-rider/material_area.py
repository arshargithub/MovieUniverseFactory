"""Preserve the broad cloth's local area as well as each longitudinal and crosswise yarn."""
from diagonal_cotton import *
from material_fit import edges
cells4=np.stack((grid[:-1,:-1],grid[1:,:-1],grid[1:,1:],grid[:-1,1:]),axis=-1).reshape(-1,4)
ridx=np.repeat(np.arange(len(cells4)),12);cidx=(cells4[:,:,None]*3+np.arange(3)).ravel()
def measure(v):
    p=v[cells4];u=p[:,1]-p[:,0];w=p[:,2]-p[:,0];z=p[:,3]-p[:,0]
    cr=np.cross(u,w);cr2=np.cross(w,z)
    a=np.linalg.norm(cr,axis=1);b=np.linalg.norm(cr2,axis=1)
    n=cr/np.maximum(1e-9,a[:,None]);n2=cr2/np.maximum(1e-9,b[:,None])
    grad=np.zeros_like(p)
    grad[:,1]=np.cross(w,n)
    grad[:,2]=np.cross(n,u)+np.cross(z,n2)
    grad[:,3]=np.cross(n2,w)
    grad[:,0]=-grad.sum(axis=1)
    return a+b,grad
rest_area=measure(p.reshape(-1,3))[0]
def area(v,tol):
    val,grad=measure(v);r=val/rest_area-1;keep=abs(r)>tol
    j=sparse.coo_matrix(((grad/rest_area[:,None,None]).ravel(),(ridx,cidx)),shape=(len(r),v.size)).tocsr()
    return j[keep],(-r+np.sign(r)*tol)[keep]
def solve():
    start=np.load(D/'diagonal-cotton.npz')['q'].astype(float)
    target=start.copy();q=start
    desired=bend@gaussian_filter(target,(1.8,.60,0),mode='nearest').ravel()
    ix=grid[53:,:3].ravel()
    margin=(.16+.13*np.sin(w*np.pi)**.6+.39*(1-smooth(t/.24))[:,None]+.24*smooth((t-.77)/.23)[:,None]).ravel()
    for stiff,wg,tol,it in ((.08,.90,.17,125),(.055,.70,.17,120),(.025,.45,.18,120),(.007,.30,.19,130),(.001,.23,.195,160),(.0001,.20,.20,140)):
        def safe(v):
            a,b=obstacle(v,field,.031,free);c,d=cells(v,field);ok=d>.014
            e,f=overhead(v);h,k=outside(v,margin);j,r=unfolding(v);valid=r>.195
            l,g=signed_scalar(v,grid[16:76,-1],topgap,.019)
            m,n=signed_scalar(v,visible,surface,.076)
            bad=ix[neckline(v[ix])>.018]
            nx,ng=signed_scalar(v,bad,neckline,.018)
            ar,dar=area(v,tol)
            return sparse.vstack((a*7,c[ok]*7,e*15,h*5,bend*stiff,j[valid]*.3,l*8,m*.32,nx*6,ar*wg)),np.r_[b*7,(d[ok]-.014)*7,f*15,k*5,(desired-bend@v.ravel())*stiff,(r[valid]-.195)*.3,g*8,n*.32,ng*6,dar*wg]
        q=fit(p,target,pins,safe,[(it,stiff*.7,stiff**2,.009)],q)
    print(cloth_metric(p,q),len(crossings(q)[0]),form_hits(q,proof['fitting_form']),max(overhead(q.reshape(-1,3))[1],default=0))
    np.savez_compressed(D/'bias-weave.npz',q=q.astype('f'),rest=p.astype('f'))
if __name__=='__main__':solve()
