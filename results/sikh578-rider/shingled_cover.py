"""Shape one broad face veil with flat, nested laps and constant cross-grain length."""
import numpy as np
from face_wrap import D,head_field,evaluate,smooth
from fabric_proof import actual_crossings
from scipy.ndimage import gaussian_filter1d

def make():
    orig=np.load(D/'seated-bias-375.npz')['covered'].astype('d')
    n,m=orig.shape[:2];u=np.linspace(0,1,m);fine=np.linspace(0,1,241)
    field,zs=head_field()
    def rad(h,z):
        v=np.column_stack((np.sin(h),-np.cos(h),z));return evaluate(v,field,zs)[0]+1
    h0=np.arctan2(orig[:,:,0],-orig[:,:,1]);r0=np.linalg.norm(orig[:,:,:2],axis=2)
    p=orig.copy()
    for j in range(16,76):
        t=j/(n-1);blend=smooth((j-16)/13)*smooth((75-j)/14)
        if blend<1e-9:continue
        old=orig[j];h=h0[j];r=r0[j];zo=old[:,2]
        top=zo[-1];hi=h.mean()
        # A long forward-facing leaf, a short buried return, then the next leaf.
        # The radial order is monotone at coincident levels, including inside
        # the loops. This keeps the lap flat instead of forming a bellows.
        ut=np.array([0,.20,.25,.32,.50,.55,.62,.84,.89,.93,1.])
        zz=np.array([-.93,-.52,-.57,-.71,-.30,-.34,-.49,-.065,-.09,-.16,0.])
        zline=np.interp(fine,ut,zz);zline=gaussian_filter1d(zline,1)
        orig_f=np.column_stack([np.interp(fine,u,arr) for arr in (zo,h,r)])
        oz,oh,orr=orig_f.T
        hg=(1-blend)*oh+blend*(hi+.06*(fine-.5))
        od=orr-rad(oh,oz)
        def curve(k):
            z=(1-blend)*oz+blend*(top+zline*k)
            depth=.047+.15*fine+.035*np.sin(4.4*z+.7*np.sin(5*t))**2
            R=rad(hg,z)+(1-blend)*od+blend*depth
            return np.stack([R*np.sin(hg),-R*np.cos(hg),z],axis=1)
        lo,hi2=.15,2.7
        for _ in range(18):
            mid=(lo+hi2)/2;q=curve(mid);dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
            out=np.stack([np.interp(u*dist[-1],dist,q[:,i]) for i in range(3)],axis=1)
            if np.linalg.norm(np.diff(out,axis=0),axis=1).sum()>2.05:hi2=mid
            else:lo=mid
        p[j]=out
    return p
if __name__=='__main__':
    q=make();hits=actual_crossings(q)
    print('hit rows',len(hits[0]),np.unique((hits[0]-360)//60+17,return_counts=True),'width cm',np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*8.772,[0,50,100]),'warp cm',np.linalg.norm(np.diff(q,axis=0),axis=2).sum(0)[::3].round(2)*8.772)
    np.save('/private/tmp/mf578-laps.npy',q)
