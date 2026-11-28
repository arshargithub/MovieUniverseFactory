"""Limit bias shear while preserving the verified fit and crown contact."""
from material_area import *
ea,eb,nwarp=edges(p.shape[:2]);ea=ea[nwarp:];eb=eb[nwarp:]
base_points=p.reshape(-1,3);diag_len=np.linalg.norm(base_points[ea]-base_points[eb],axis=1)
def shear(v,tol):
    dv=v[eb]-v[ea];lens=np.linalg.norm(dv,axis=1);r=lens/diag_len-1
    use=np.flatnonzero(abs(r)>tol)
    grad=(dv/(lens*diag_len)[:,None])[use]
    cols=np.column_stack((ea[use,None]*3+np.arange(3),eb[use,None]*3+np.arange(3))).ravel()
    j=sparse.coo_matrix((np.column_stack((-grad,grad)).ravel(),(np.repeat(np.arange(len(use)),6),cols)),shape=(len(use),v.size)).tocsr()
    return j,(-r+np.sign(r)*tol)[use]
def build():
    q=np.load(D/'bias-weave.npz')['q'].astype(float);target=q.copy()
    desired=bend@gaussian_filter(q,(1.8,.60,0),mode='nearest').ravel()
    ix=grid[53:,:3].ravel()
    margin=(.17+.16*np.sin(w*np.pi)**.6+.39*(1-smooth(t/.24))[:,None]+.25*smooth((t-.77)/.23)[:,None]).ravel()
    for st,wg,tol,wdiag,td,it in ((.075,.9,.06,.5,.25,100),(.035,.65,.066,.4,.29,100),(.01,.40,.07,.23,.31,110),(.0015,.25,.075,.15,.32,140),(.0003,.14,.08,.08,.34,110)):
        def safe(v):
            a,b=obstacle(v,field,.030,free);c,d=cells(v,field);ok=d>.017
            e,f=overhead(v);h,k=outside(v,margin);j,r=unfolding(v);valid=r>.199
            l,g=signed_scalar(v,grid[16:76,-1],topgap,.021)
            m,n=signed_scalar(v,visible,surface,.086)
            bad=ix[neckline(v[ix])>.03];nx,ng=signed_scalar(v,bad,neckline,.03)
            ar,dar=area(v,tol);sh,ds=shear(v,td)
            return sparse.vstack((a*7,c[ok]*7,e*15,h*4,bend*st,j[valid]*.27,l*8,m*.25,nx*5,ar*wg,sh*wdiag)),np.r_[b*7,(d[ok]-.017)*7,f*15,k*4,(desired-bend@v.ravel())*st,(r[valid]-.199)*.27,g*8,n*.25,ng*5,dar*wg,ds*wdiag]
        q=fit(p,target,pins,safe,[(it,st*.5,st*st,.01)],q)
    print(cloth_metric(p,q),len(crossings(q)[0]),form_hits(q,proof['fitting_form']),max(overhead(q.reshape(-1,3))[1],default=0))
    np.savez_compressed(D/'jaw-and-nape.npz',q=q.astype('f'),rest=p.astype('f'))
if __name__=='__main__':build()
