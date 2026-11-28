"""Seat the visible upper edge across the nose bridge and fan diagonal folds toward the tuck."""
from bridge_fold import *
from scipy.ndimage import minimum_filter
def signed_scalar(v,ix,fn,tolerance=0.):
    pts=v[ix];res=fn(pts)
    sel=abs(res)>tolerance
    chosen=ix[sel];u=pts[sel]
    grad=np.column_stack([(fn(u+axis*.001)-fn(u-axis*.001))/.002 for axis in np.eye(3)])
    j=sparse.coo_matrix((grad.ravel(),(np.repeat(np.arange(len(chosen)),3),(3*chosen[:,None]+np.arange(3)).ravel())),shape=(len(chosen),v.size)).tocsr()
    return j,-res[sel]+np.sign(res[sel])*tolerance
line=PchipInterpolator([-2.6,-2.1,-1.52,-1.10,-.70,-.35,-.07,.10,.50,.90,1.25,1.64,2.5],
                       [-.59,-.54,-.41,-.24,-.09,.060,.166,.214,.229,.235,.27,.36,.36])
def topgap(v):
    x,y,z=v.T;return z-line(np.arctan2(x,-y))
def main():
    before=np.load(D/'bridge-fold.npz')['q'].astype(float)
    # Begin with a smooth sloping bridge instead of retaining the stretched crescent around the nose.
    q=before.copy();delta=topgap(before[:,-1]);fall=smooth((t-.14)/.18)*(1-smooth((t-.87)/.13))
    q[:,:,2]-=(fall*delta)[:,None]*(w**2)
    q[0]=p[0];q[-1,-1]=tip
    target=q.copy();shape=bend@gaussian_filter(target,(2.0,.62,0),mode='nearest').ravel()
    margin=(.112+.093*np.sin(w*np.pi)**.6+.36*(1-smooth(t/.24))[:,None]+.13*smooth((t-.85)/.15)[:,None]).ravel()
    # Keep the visible far hem from projecting away from the neckline.
    margin[grid[57:,0]]=.10
    for strength,it in ((.14,100),(.08,120),(.03,140),(.008,145),(.001,120),(.0001,130)):
        def safe(v):
            a,b=obstacle(v,field,.035,free);c,d=cells(v,field);e,f=overhead(v);h,k=outside(v,margin)
            j,r=unfolding(v);valid=r>.18
            l,g=signed_scalar(v,grid[16:76,-1],topgap,.011)
            return sparse.vstack((a*7,c*7,e*13,h*5,bend*strength,j[valid]*.6,l*10)),np.r_[b*7,d*7,f*13,k*5,(shape-bend@v.ravel())*strength,(r[valid]-.18)*.6,g*10]
        q=fit(p,target,pins,safe,[(it,strength/2,strength**2+.0000001,.012)],q)
    print(cloth_metric(p,q),len(crossings(q)[0]),form_hits(q,proof['fitting_form']),max(overhead(q.reshape(-1,3))[1],default=0))
    print('top',topgap(q[16:76,-1]).min(),topgap(q[16:76,-1]).max())
    np.savez_compressed(D/'face-selvage.npz',q=q.astype('f'),rest=p.astype('f'))
if __name__=='__main__':main()
