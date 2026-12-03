"""Draw the lower selvage continuously up to the ears, maintaining the turned lip at the neck."""
from dressed_sections import D,np,actual_crossings,smooth,brentq
from woven_pressure import B
from scipy.ndimage import gaussian_filter,maximum_filter
from scipy.interpolate import RegularGridInterpolator

def shape(q):
    ans=q.copy()
    g=np.load(B/'posed-facial-envelope.npz')
    table=gaussian_filter(maximum_filter(g['radius'],(5,5)),(1.8,1.8))
    envelope=RegularGridInterpolator((g['z'],g['angle']),table,bounds_error=False,fill_value=None)
    u=np.linspace(0,1,q.shape[1]);dense=np.linspace(0,1,141)
    for j in range(12,len(q)):
        row=q[j];a=np.unwrap(np.arctan2(row[:,0],-row[:,1]));r=np.linalg.norm(row[:,:2],axis=1)
        w=smooth((j-12)/8)
        theta=np.interp(.8,u,a)
        # Preserve early gathering folds. Raise the lowest strands first,
        # blending smoothly into the expanded cheek by material station.
        base=-1.56+1.04*np.sin(abs(theta))**1.15
        top=row[-1,2]
        bottom=row[:,2].min()
        frac=(row[:,2]-bottom)/max(.05,top-bottom)
        z=row[:,2]+(base-bottom)*np.clip(1-frac,0,1)**1.15
        blend=w*(1-smooth((j-63)/10)*smooth((u-.58)/.20))
        z=row[:,2]+blend*(z-row[:,2])
        # Follow the measured groom until it turns under the chin. Broad
        # diagonal ridges converge at the rising ends of this same sheet.
        support=np.maximum(envelope(np.c_[z,a])+.055,np.interp(z,[-2.1,-1.45,-1.1,-.85,-.48,0,.5],[.52,.56,.66,.87,1.01,1.06,1.07])*(1-.17*np.sin(a)**2))
        guide=smooth((j-14)/12)*(1-smooth((j-67)/9))
        lower=.5+.5*np.cos(5.5*np.pi*(u-.20*np.sin(theta)**2-.10*np.sin(theta))+.2)
        rr=r+guide*(support+.020+.085*lower**1.55-r)
        # Place excess breadth inside flutes which rise from chest to cheek.
        def section(h):
            zz=z+h*guide*(1-smooth((j-65)/8)*smooth((u-.58)/.20))*np.sin(7*np.pi*u)*(1-.2*np.cos(np.pi*u))
            need=np.maximum(envelope(np.c_[zz,a])+.032,np.interp(zz,[-2.2,-1.4,-1.05,-.75,-.3,0,.55],[.52,.55,.69,.91,1.,1.01,1.06])*(1-.18*np.sin(a)**2))
            rad=np.maximum(rr,rr+guide*(need-rr))
            # Order the pleats across the contour; coarse fibres interpolate
            # from the gathered ear to the long convex fabric lip.
            rad+=h*guide*.8*u
            return np.c_[rad*np.sin(a),-rad*np.cos(a),zz]
        def err(h):return np.linalg.norm(np.diff(section(h),axis=0),axis=1).sum()-2.055
        amp=brentq(err,0,.45) if err(0)<0 and err(.45)>0 else 0
        v=section(amp)
        keep=smooth((j-62)/10)*smooth((u-.60)/.20)
        ans[j]=v*(1-keep[:,None])+row*keep[:,None]
    return ans

if __name__=='__main__':
    q=np.load(D/'woven-neck-pattern.npz')['covered'];p=shape(q)
    for carry in (1.,.93,.85,.75):
        r=q+carry*(p-q);h=len(actual_crossings(r)[0])
        print(carry,h,np.percentile(np.linalg.norm(np.diff(r,axis=1),axis=2).sum(1)*87.72,[0,50,100]))
        if not h:np.savez_compressed(D/'raised-cheek-selvage.npz',covered=r.astype('f'));break
