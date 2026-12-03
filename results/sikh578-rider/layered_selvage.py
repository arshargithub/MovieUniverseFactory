"""Lay one outer selvage back over the chest on a continuous rounded return."""
from turned_hem import D, np, smooth, PchipInterpolator, brentq, actual_crossings
from scipy.ndimage import gaussian_filter1d
def fit(base):
    q=base.copy().astype(float)
    u=np.linspace(0,1,31); s=np.linspace(0,1,901)
    k=[0,.20,.29,.34,.48,.57,.68,.77,.89,1.]
    xx=PchipInterpolator(k,[-.04,-.41,-.52,-.53,-.28,-.13,.02,.20,.40,.63])(s)
    yy=PchipInterpolator(k,[-.18,-.19,-.16,-.09,-.06,-.08,-.015,-.09,-.014,-.065])(s)
    zz=PchipInterpolator(k,[.30,.34,.24,.11,.13,.06,.07,.05,.035,-.045])(s)
    def profile(depth):
        p=np.c_[xx,depth*yy,zz]
        arc=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
        return np.array([np.interp(u*arc[-1],arc,col) for col in p.T]).T
    r=profile(brentq(lambda h:np.linalg.norm(np.diff(profile(h),axis=0),axis=1).sum()-2.055,.1,6.))
    center=gaussian_filter1d(base.mean(1),3,axis=0)
    for j in range(23,78):
        a=smooth((j-23)/29); fall=smooth((j-42)/28)
        row=r.copy();row[:,0]+=-1.29
        row[:,2]+=center[j,2]-.16-.34*fall
        # All plies bank with the coat at a given height. Each layer
        # remains separated even where its free edge is cut on the bias.
        row[:,1]+=np.interp(row[:,2],[-4.5,-3.72,-3.,-2.4,-2.,-1.5,-1.1],[-1.14,-1.23,-1.21,-1.16,-.87,-.47,-.36])
        q[j]=(1-a)*base[j]+a*row
    return q.astype('f')
if __name__=='__main__':
    q=fit(np.load(D/'corrected-bearing.npz')['released'])
    print('self',len(actual_crossings(q)[0]),'width mm',np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72,[0,10,50,100]),'fiber mm',np.round(np.linalg.norm(np.diff(q,axis=0),axis=2).sum(0)[::5]*87.72))
    np.savez_compressed(D/'banked-selvage.npz',released=q)
