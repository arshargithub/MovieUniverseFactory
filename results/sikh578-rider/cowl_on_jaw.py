"""Trace the bias of the filmed jaw wrap on the actual dressed jaw and neck."""
from woven_pressure import B,D,smooth,np,actual_crossings
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import maximum_filter,gaussian_filter1d
from scipy.optimize import brentq
g=np.load(B/'posed-facial-envelope.npz')
a=g['angle'];zz=g['z'];env=maximum_filter(g['radius'],(3,3))
face=RegularGridInterpolator((zz,a),env,bounds_error=False,fill_value=None)
def cowl(seed,ratio=1):
    out=seed.copy();u=np.linspace(0,1,101);yarn=np.linspace(0,1,seed.shape[1])
    for j in range(18,73):
        amt=smooth((j-20)/14)*smooth((73-j)/13)*ratio
        if amt==0:continue
        old=seed[j];aa=np.unwrap(np.arctan2(old[:,0],-old[:,1]))
        theta=np.interp(.77,yarn,aa)
        # Real neck under the dressed beard. Below the chin the free edge
        # goes back toward the collar instead of ending in front of the chest.
        def section(span):
            az=theta-.12*(1-u)*smooth((j-35)/23)
            top=old[-1,2]
            bias=.14*np.sin(az+.25)
            z=top-span*(1-u)
            lower=np.interp(z,[-2.6,-1.8,-1.4,-1.12,-.78,-.45,-.1,.18],[.48,.50,.52,.62,.91,.99,1.04,1.10])
            lower=lower*(1-.19*np.sin(az)**2)
            radius=np.maximum(face(np.c_[z,az])+.04,lower)
            # The tension lines descend from the ear towards the front jaw.
            # Give each fold a broad convex lip and a narrower underside.
            h=u-bias-.15*abs(np.sin(az))
            lips=np.maximum(0,np.cos(4.8*np.pi*h+.4))**1.5
            rr=radius+.025+.110*lips*(.55+.45*np.sin(np.pi*u))
            return np.c_[rr*np.sin(az),-rr*np.cos(az),z]
        def sample(span):
            p=section(span);ab=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
            return np.array([np.interp(yarn*ab[-1],ab,c) for c in p.T]).T
        def width(s):return np.linalg.norm(np.diff(sample(s),axis=0),axis=1).sum()-2.055
        span=brentq(width, .45,2.35,xtol=.00005)
        row=sample(span);out[j]=old+amt*(row-old)
    return out.astype('f')
if __name__=='__main__':
    seed=np.load(D/'worn-weft-final.npz')['covered']
    for a in (1.,.90,.80,.67):
        q=cowl(seed,a);hits=len(actual_crossings(q)[0]);print('registration',a,hits,'weft',np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72,[0,50,100]),flush=True)
        if not hits:
            np.savez_compressed(D/'under-chin-panel.npz',covered=q);break
