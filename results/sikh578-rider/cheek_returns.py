"""Work excess width into two descending cheek pleats, keeping a lower centre at the throat."""
from cowl_on_jaw import np,face,D,smooth,actual_crossings,brentq
from scipy.interpolate import PchipInterpolator
def form(q):
    new=q.copy();v=np.linspace(0,1,181);sel=np.linspace(0,1,q.shape[1])
    for j in range(18,74):
        w=smooth((j-19)/12)*smooth((74-j)/13)
        r=q[j];theta=np.interp(.76,sel,np.unwrap(np.arctan2(r[:,0],-r[:,1])))
        # The material gathered closer to either ear must travel less far
        # vertically than the centre at the throat. It turns back over itself
        # there, like the sagging diagonal creases in the arrival illustration.
        az=theta-.10*(1-v)*smooth((j-34)/22)
        top=r[-1,2];bot=-1.66+.72*abs(np.sin(theta))**1.3
        shift=.06*np.cos(theta+.4);knots=np.array([0,.115,.24,.32,.44,.57,.67,.74,.87,1.])
        knots[1:-1]+=shift
        pleat=PchipInterpolator(knots,[0,0.,.76,-.55,0.,0.,.62,-.34,0.,0.])(v)
        def panel(depth):
            z=bot+(top-bot)*v+depth*pleat
            support=np.interp(z,[-2.5,-1.75,-1.40,-1.15,-.9,-.65,-.2,.18],[.48,.49,.53,.60,.86,1.,1.025,1.10])*(1-.18*np.sin(az)**2)
            radius=np.maximum(face(np.c_[z,az])+.045,support)
            # Distinct radial order prevents a doubled-back ply from
            # passing through its neighbour at the same height.
            rr=radius+.024+.113*v
            points=np.c_[rr*np.sin(az),-rr*np.cos(az),z]
            dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=1))]
            return np.array([np.interp(sel*dist[-1],dist,d) for d in points.T]).T
        def width(d):return np.linalg.norm(np.diff(panel(d),axis=0),axis=1).sum()
        if width(0.)>2.06:
            # For a longer throat path shorten the visible fall only as much
            # as the fixed yarn requires, preserving the attachment height.
            z0=bot
            for dz in np.arange(.025,.50,.025):
                bot=z0+dz
                if width(0.)<2.05:break
        depth=brentq(lambda d:width(d)-2.055,0,.9) if width(0)<2.055 else 0.
        dest=panel(depth);new[j]=r+w*(dest-r)
    return new
if __name__=='__main__':
    seed=np.load(D/'woven-neck-pattern.npz')['covered'];p=form(seed)
    for mix in (1.,.9,.75,.60):
        q=(seed+mix*(p-seed)).astype('f')
        print('mix',mix,'self',len(actual_crossings(q)[0]),'weft',np.round(np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72,[0,50,100])),flush=True)
        if not len(actual_crossings(q)[0]):
            np.savez_compressed(D/'retucked-cheek-folds.npz',covered=q);break
