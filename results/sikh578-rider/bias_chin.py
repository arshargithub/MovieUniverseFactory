"""Shape the visible courses over the masked chin using the posed, dressed hair envelope."""
from worn_join import D,np,smooth,B,actual_crossings
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import maximum_filter,gaussian_filter
def wear(q):
    G=np.load(B/'posed-facial-envelope.npz')
    radius=G['radius'];angles=G['angle'];zs=G['z']
    # Fill shallow cavities beneath the nose and bridge neighbouring hairs.
    skin=RegularGridInterpolator((zs,angles),maximum_filter(radius,(3,3)),bounds_error=False,fill_value=None)
    n,m=q.shape[:2];u=np.linspace(0,1,m);out=q.copy()
    for j in range(15,70):
        source=q[j];rr=np.linalg.norm(source[:,:2],axis=1)
        a=np.arctan2(source[:,0],-source[:,1]);side=np.minimum(1,abs(a)/1.45)
        root=smooth((j-15)/14)*smooth((70-j)/14)
        # Rise across the cheek. The bottom selvage curls back toward the
        # throat beneath the folded beard; it does not hang vertically ahead of it.
        # The top edge closes against the nose, while the low selvage travels
        # along a diagonal pulled up toward the ears.
        z=source[:,2]+(.23+.31*side**1.5)*(1-u)**1.5
        bias=.080*np.sin(1.4*a+.4)
        height=u+bias
        z+=.038*np.sin(5*np.pi*height)*(1-u)**.35
        face=skin(np.c_[z,a])
        circum=.72+.21* np.cos(a)**2-.11*(1-u)
        rad=np.maximum(circum,face)+.032
        # Round returns over a broad lower fold, with a narrower upper fold.
        rad+=.107*np.exp(-((height-.26)/.105)**2)+.07*np.exp(-((height-.59)/.095)**2)
        dst=np.c_[rad*np.sin(a),-rad*np.cos(a),z]
        # Develop the full breadth into the silhouette. The returned inner
        # part carries excess cotton, leaving an oblique free edge under the jaw.
        def metric(v):
            d=dst.copy()
            phase=4.4*np.pi*(u+bias)
            inter=np.sin(np.pi*u)**.65
            d[:,2]+=v*inter*np.sin(phase)
            relief=.58*v*inter*(1+np.cos(phase))
            d[:,:2]+=relief[:,None]*np.c_[np.sin(a),-np.cos(a)]
            return d
        lo,hi=0.,.33
        for _ in range(18):
            mid=(lo+hi)/2
            if np.linalg.norm(np.diff(metric(mid),axis=0),axis=1).sum()>2.055:hi=mid
            else:lo=mid
        out[j]=(1-root)*source+root*metric((lo+hi)*.5)
    return out
if __name__=='__main__':
    src=np.load(D/'relieved-joined-wrap.npz')['covered']
    r=wear(src);print('self',len(actual_crossings(r)[0]),'width',np.percentile(np.linalg.norm(np.diff(r,axis=1),axis=2).sum(1)*87.72,[0,50,100]),flush=True)
    np.savez_compressed(D/'bias-covered-cotton.npz',covered=r)
