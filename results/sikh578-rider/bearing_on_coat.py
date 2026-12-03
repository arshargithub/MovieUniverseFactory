"""Seat the troughs against the native coat, using actual triangle contacts."""
import numpy as np
from scipy.ndimage import gaussian_filter1d,minimum_filter1d
from source_route import D,S,smooth
from fabric_proof import actual_crossings

def ray_gaps(q):
    mesh=np.load(S/'mounted-fitting-surfaces.npz')
    all_tri=np.concatenate([mesh[f'v{i}'][mesh[f'f{i}']].astype(float) for i in range(5)])
    low,high=all_tri[:,:,0].min(1),all_tri[:,:,0].max(1)
    center=gaussian_filter1d(q.mean(1),3,axis=0);slope=np.gradient(center,axis=0)[:,1:]
    directions=-np.c_[slope[:,1],-slope[:,0]]
    directions/=np.linalg.norm(directions,axis=1)[:,None]
    gaps=np.zeros(len(q))
    for j in range(18,len(q)):
        d=directions[j];t=np.array([-d[1],d[0]])
        row=q[j]
        samples=np.concatenate([row[:-1]*(1-s)+row[1:]*s for s in (0,.25,.5,.75,1)])
        z=samples[:,1:]@t
        keep=(high>=samples[:,0].min())&(low<=samples[:,0].max())
        tri=all_tri[keep];v=tri[:,:,1:]@t
        good=(v.max(1)>=z.min())&(v.min(1)<=z.max())
        tri=tri[good];v=v[good]
        if not len(tri):continue
        x=tri[:,:,0];a,b=x[:,1]-x[:,0],x[:,2]-x[:,0]
        c,e=v[:,1]-v[:,0],v[:,2]-v[:,0]
        det=a*e-b*c;det=np.where(abs(det)<1.e-12,np.nan,det)
        X=samples[:,0,None]-x[:,0];Z=z[:,None]-v[:,0]
        u=(X*e-b*Z)/det;w=(a*Z-X*c)/det
        depth=tri[:,:,1:]@d
        dist=depth[:,0]+u*(depth[:,1]-depth[:,0])+w*(depth[:,2]-depth[:,0])-(samples[:,1:]@d)[:,None]
        ok=(u>=0)&(w>=0)&(u+w<=1)&(dist>-.01)
        if np.any(ok):gaps[j]=np.min(dist[ok])
    return gaps,directions

if __name__=='__main__':
    q=np.load(D/'supported-folds.npz')['released']
    gaps,dirs=ray_gaps(q);j=np.arange(len(q))
    h=np.maximum(0,gaps-.018)*smooth((j-17)/8)
    # A lower envelope keeps transitions continuous and never pulls the
    # cloth through a nearer solid just beyond the contact course.
    h=np.minimum.reduce([v+.045*abs(j-i) for i,v in enumerate(h)])
    new=q.copy();new[:,:,1:]+=h[:,None,None]*dirs[:,None,:]
    remaining,_=ray_gaps(new)
    print('old and new support, mm',np.round(87.72*np.stack((gaps,remaining))[:,24:46:2],1))
    print('self',len(actual_crossings(new)[0]),'fiber lengths',np.round(87.72*np.linalg.norm(np.diff(new,axis=0),axis=2).sum(0)[::5],1))
    np.savez_compressed(D/'seated-fall.npz',released=new)
