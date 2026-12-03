"""Re-form the side points of the single fitted sheet with a continuous cylindrical map."""
from dressed_sections import D,np,smooth,actual_crossings,brentq
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
def sweep(p):
    q=p.copy();r=np.linalg.norm(p[:,:,:2],axis=2);a=np.arctan2(p[:,:,0],-p[:,:,1]);z=p[:,:,2]
    # The side points are on different material courses from the centre.
    # Use the lower edge in physical space so adjacent courses stay together.
    l=np.argsort(a[11:,0]);az=a[11:,0][l];bottom=gaussian_filter1d(z[11:,0][l],.7)
    measured=np.interp(a,az,bottom)
    wanted=-1.64+1.05*abs(np.sin(a))**1.15
    w=smooth((a+1.27)/.40)*smooth((1.56-a)/.26)
    w*=1-smooth((np.arange(len(p))[:,None]-64)/9)*smooth((np.linspace(0,1,p.shape[1])-.63)/.16)
    # Compress side width below the cheek. Remaining fullness rolls into
    # rounded diagonal lips, well clear of the fitted corners above the ears.
    upper=.12+.21*smooth((a-1.02)/.48)
    v=(upper-z)/np.maximum(.1,upper-measured)
    newz=z+w*(wanted-measured)*np.clip(v,0.,1.)**1.13
    newr=r+w*(-.25*smooth((-.50-newz)/.65)+.055*np.sin(3.85*np.pi*(v-.13*np.sin(a)**2))*np.sin(np.pi*np.clip(v,0,1)))
    q[:,:,:2]=p[:,:,:2]*(newr/r)[:,:,None];q[:,:,2]=newz
    return q
if __name__=='__main__':
    src=np.load(D/'woven-neck-pattern.npz')['covered']
    q=sweep(src)
    for t in (1.,.95,.87):
        p=src+t*(q-src)
        n=len(actual_crossings(p)[0]);width=np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)*87.72
        print('map',t,'hits',n,'breadth percentiles',np.round(np.percentile(width,[0,50,100])),flush=True)
        if not n:np.savez_compressed(D/'single-swept-neck.npz',covered=p.astype('f'));break

def pack_width(p):
    from scipy.ndimage import gaussian_filter1d
    q=p.copy();u=np.linspace(0,1,p.shape[1])
    for j in range(12,len(p)):
        row=p[j].copy();az=np.arctan2(row[:,0],-row[:,1])
        unit=np.c_[np.sin(az),-np.cos(az),np.zeros_like(u)]
        mobility=smooth((j-12)/6)*(1-smooth((j-62)/10)*smooth((u-.58)/.20))
        weight=mobility*np.sin(np.pi*u)**.7
        def width(v):return np.linalg.norm(np.diff(v,axis=0),axis=1).sum()
        if width(row)>2.055:
            soft=gaussian_filter1d(row,3,axis=0)
            soft=row+(soft-row)*weight[:,None]
            if width(soft)<2.055:
                k=brentq(lambda k:width(row+k*(soft-row))-2.055,0,1)
                row+=k*(soft-row)
        else:
            # Compress a turned lip along the grain, with almost flat plies
            # against the garment and strongest folds near the ears.
            phi=7*np.pi*u+(az-.42)**2*.8
            dr=(.51+.49*np.cos(phi))*weight
            dz=np.sin(phi)*weight
            base=row.copy()
            def fold(k):return base+unit*(.54*k*dr[:,None])+np.c_[np.zeros_like(u),np.zeros_like(u),k*dz]
            if width(fold(.7))>2.055:
                k=brentq(lambda k:width(fold(k))-2.055,0,.7)
                row=fold(k)
        q[j]=row
    return q

def reeded(q):
    a=np.arctan2(q[:,:,0],-q[:,:,1]);z=q[:,:,2];r=np.linalg.norm(q[:,:,:2],axis=2)
    prof=a[:,-1]
    w=smooth((np.arange(len(q))[:,None]-11)/5)*(1-smooth((np.arange(len(q))[:,None]-64)/8)*smooth((np.linspace(0,1,q.shape[1])-.61)/.18))
    phase=(z+.18*np.sin(a)**2-.045*np.sin(2*a))*14.2
    shape=(.5+.5*np.cos(phase))**1.5
    amp=np.zeros(len(q));compress=np.ones(len(q))
    for j,row in enumerate(q):
        def size(t):
            rad=r[j]+t*w[j]*shape[j]
            v=np.c_[rad*np.sin(a[j]),-rad*np.cos(a[j]),z[j]]
            return np.linalg.norm(np.diff(v,axis=0),axis=1).sum()
        if size(0)<2.055 and size(.9)>2.055:amp[j]=brentq(lambda t:size(t)-2.055,0,.9)
    amp=gaussian_filter1d(amp,.8)
    out=q.copy();rr=r+amp[:,None]*w*shape
    out[:,:,:2]=q[:,:,:2]*(rr/r)[:,:,None]
    return out
