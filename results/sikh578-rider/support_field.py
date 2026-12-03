"""Seat all layers in a shared spatial displacement field without reversing ply order."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import gaussian_filter
from knife_fit import D
from bias_pleat import smooth
from freeze_utils import inputs
from fabric_proof import actual_crossings

def press(q,amount=1.):
    _,_,_,chart=inputs();x,z,y=chart
    dress=RegularGridInterpolator((z,x),np.asarray(y,float),bounds_error=False,fill_value=np.nan)
    # Sample corners, edges and face interiors. Only the innermost layer
    # can be seated against the coat. All overlying plies move together.
    samples=[q.reshape(-1,3)]
    for u,v in ((.5,0),(0,.5),(.5,.5),(.25,.75),(.75,.25)):
        h=(1-u)*(1-v)*q[:-1,:-1]+u*(1-v)*q[:-1,1:]+(1-u)*v*q[1:,:-1]+u*v*q[1:,1:]
        samples.append(h.reshape(-1,3))
    pts=np.concatenate(samples);xz=pts[:,[0,2]];gap=dress(pts[:,[2,0]])-pts[:,1]
    ok=np.isfinite(gap)&(pts[:,2]<-.65);xz=xz[ok];gap=gap[ok]
    xgrid=np.linspace(-2.02,-.08,93);zgrid=np.linspace(-4.18,-.58,154)
    X,Z=np.meshgrid(xgrid,zgrid);p=np.column_stack((X.ravel(),Z.ravel()))
    near,idx=cKDTree(xz).query(p,k=70)
    # Use the conservative lower envelope of the measured signed space in
    # overlapping folds. Bound gradients so it bends around hard fittings.
    room=np.min(gap[idx]+.25*near,axis=1).reshape(X.shape)
    room=np.minimum(room,.69)
    for _ in range(12):
        pad=np.pad(room,1,mode='edge')
        room=np.minimum.reduce([room,pad[1:-1,2:]+.016,pad[1:-1,:-2]+.016,pad[:-2,1:-1]+.017,pad[2:,1:-1]+.017])
    room=np.maximum(0,np.minimum(room-.013,gaussian_filter(room,1.1)-.013))
    slide=RegularGridInterpolator((zgrid,xgrid),room,bounds_error=False,fill_value=0.)(q[:,:,[2,0]])
    slide*=smooth((-q[:,:,2]-.67)/.42)
    out=q.copy();out[:,:,1]+=slide*amount
    return out,dress

if __name__=='__main__':
    s=np.load(D/'seated-knife-376.npz')['released'].astype(float)
    q,dress=press(s)
    print('hits',len(actual_crossings(q)[0]),'gap mm',np.nanpercentile((dress(q[24:46,:,[2,0]].transpose(1,2,0)) if False else dress(q[24:46][:,:,[2,0]])-q[24:46,:,1])*87.72,[0,10,50,90]))
    print('width range',np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1),[0,1,50,99,100]),'warp',np.percentile(np.linalg.norm(np.diff(q[20:],axis=0),axis=2)/(4.17/77),[0,1,99,100]))
    np.save('/private/tmp/mf578-pressure.npy',q)
