"""Set adjacent plies down with the same smooth spatial deformation at the shoulder."""
from contact_leaf import *
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
def seat(p):
    gap,d=ray_gaps(p);j=np.arange(len(p))
    travel=np.clip(gap-.016,0,.16)*smooth((j-21)/6)*smooth((54-j)/8)
    travel=np.min(travel[:,None]+.025*abs(j[:,None]-j),axis=0);delta=d*travel[:,None]
    levels=p.mean(1)[:,2];sel=np.arange(19,55);order=sel[np.argsort(levels[sel])]
    z=np.linspace(-3.3,-.9,101)
    field=np.stack([gaussian_filter1d(np.interp(z,levels[order],delta[order,k],left=0.,right=0.),2.2) for k in (0,1)],1)
    q=p.copy()
    for k in (0,1):q[:,:,k+1]+=np.interp(p[:,:,2],z,field[:,k],left=0.,right=0.)
    return bridge(q)
if __name__=='__main__':
    p=np.load(D/'wardrobe-dressed-selvage.npz')['released'];q=seat(p)
    for t in (1.,.86,.7,.53,.33,.18,0):
        v=p+(q-p)*t
        s=len(actual_crossings(v)[0]);h=[len(contact(v,b)) for b in obstacles]
        print(t,s,h,flush=True)
        if not s and not any(h):
            np.savez_compressed(D/'supported-turn.npz',released=v);break
