"""Shape broad diagonal folds around the hairy jaw; turn the lower hem around the nape."""
from face_selvage import *
from scipy.ndimage import gaussian_filter1d
qold=np.load(D/'eyeline-drape.npz')['q'].astype(float)
# The fabric covers the old facial groom rather than flattening its silhouette.
# Use a smooth outer hull so isolated hair fibres do not print through as bumps.
dye=gaussian_filter(np.maximum(field,floor),sigma=(3.5,2.2),mode=('nearest','wrap'))
dye=np.maximum(dye,field-.006)
visible=grid[18:69].ravel()
def surface(q):
    x,y,z=q.T;r=np.hypot(x,y);a=np.arctan2(x,-y)
    u=-z+.22*np.sin(a)+.11*(1-np.cos(a))
    # Unequally spaced, soft overlapping ridges that converge at the left temple.
    s=.020+.094*np.exp(-np.square((u-.13)/.13))+.115*np.exp(-np.square((u-.63)/.18))+.084*np.exp(-np.square((u-1.12)/.16))
    return r-(lookup(dye,z,a)+.055+s)
def neckline(q):
    x,y,z=q.T;return x-(.83+.07*np.exp(-np.square((z+.7)/.6)))
def build():
    target=qold.copy()
    a=np.arctan2(target[:,:,0],-target[:,:,1]);r=np.linalg.norm(target[:,:,:2],axis=2)
    z=target[:,:,2]
    opp=smooth((t-.59)/.29)[:,None]*(1-w)**2
    a+=.67*opp
    r-=.25*opp
    z+=.27*opp
    target[:,:,0]=r*np.sin(a);target[:,:,1]=-r*np.cos(a);target[:,:,2]=z
    target[0]=p[0];target[-1,-1]=tip
    q=target.copy()
    desired=bend@gaussian_filter(q,(2.9,.77,0),mode='nearest').ravel()
    idx=grid[54:,:3].ravel()
    margin=(.18+.12*np.sin(w*np.pi)**.6+.39*(1-smooth(t/.24))[:,None]+.24*smooth((t-.77)/.23)[:,None]).ravel()
    for s,wgt,tol,it in ((.15,2.,.032,110),(.08,1.3,.047,100),(.03,.75,.052,110),(.010,.29,.065,110),(.002,.12,.070,115),(.0003,.045,.075,130)):
        def safe(v):
            a,b=obstacle(v,field,.031,free);c,d=cells(v,field);ok=d>.015
            e,f=overhead(v);h,k=outside(v,margin);j,r=unfolding(v);valid=r>.19
            l,g=signed_scalar(v,grid[16:76,-1],topgap,.018)
            m,n=signed_scalar(v,visible,surface,tol)
            bad=idx[neckline(v[idx])>0]
            nx,ng=signed_scalar(v,bad,neckline)
            return sparse.vstack((a*7,c[ok]*7,e*15,h*5,bend*s,j[valid]*.35,l*8,m*wgt,nx*6)),np.r_[b*7,(d[ok]-.015)*7,f*15,k*5,(desired-bend@v.ravel())*s,(r[valid]-.19)*.35,g*8,n*wgt,ng*6]
        q=fit(p,target,pins,safe,[(it,s/2,s**2,.013)],q)
    print(cloth_metric(p,q),len(crossings(q)[0]),form_hits(q,proof['fitting_form']),max(overhead(q.reshape(-1,3))[1],default=0))
    np.savez_compressed(D/'diagonal-cotton.npz',q=q.astype('f'),rest=p.astype('f'))
if __name__=='__main__':build()
