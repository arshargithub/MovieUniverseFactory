"""Fit the gathered cloth in coordinates on the garment, with explicit bearing yarns."""
import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.ndimage import median_filter,gaussian_filter
from pathlib import Path
from bias_pleat import smooth
from freeze_utils import inputs
from fabric_proof import actual_crossings
from layer_clearance import resolve
from scipy import sparse
import sys
sys.path.insert(0,'results/sikh555-rider')
from material_fit import fit
D=Path('results/sikh578-rider')

class Garment:
    def __init__(self,chart):
        x,z,y=chart;self.sample=RegularGridInterpolator((z,x),np.asarray(y,float),bounds_error=False,fill_value=np.nan)
    def y(self,a):return self.sample(a[..., [2,0]])
def seat():
    _,_,_,chart=inputs();body=Garment(chart)
    seed=np.load(D/'seated-knife-376.npz')['released'].astype(float);n,m=seed.shape[:2]
    j,i=np.indices((n,m));t=j/(n-1);u=i/(m-1);front=body.y(seed)
    gap=front-seed[:,:,1]
    # Preserve the real ridges, while seating their troughs on the clothing.
    # The projected garment can include a buckle or a deep underarm. Smooth
    # only the slack behind each ply, retaining the real garment as a barrier.
    baseline=gaussian_filter(np.nan_to_num(gap,nan=0).clip(0,.80),(3.4,2.1))
    outer_leaf=.15*(1-smooth((u-.10)/.19))*smooth((t-.36)/.39)
    relief=.13*np.maximum(0,np.sin((u+.045)*5.7*np.pi))**1.35+outer_leaf
    # Where the wrap lies down on the shoulder its innermost longitudinal
    # valleys meet the dressed rider; outside, the high points drape freely.
    seat=smooth((t-.19)/.14)
    bottom=smooth((t-.56)/.23)
    desired=np.where(np.isfinite(gap),np.maximum(0,baseline-.012-relief),0)
    displacement=desired*seat*(1-.28*bottom)
    # Avoid crossing any measured obstacle along the direction of placement.
    displacement=np.minimum(displacement,np.nan_to_num(gap-.009,nan=0)).clip(0)
    goal=seed.copy();goal[:,:,1]+=displacement
    # Move the soft span behind the neck closer to the natural fall off
    # the lower crown. Fade continuously into the measured shoulder.
    goal[:,:,1]+=.12*smooth((t-.025)/.14)*(1-smooth((t-.18)/.14))
    lower=smooth((t-.38)/.5)
    goal[:,:,2]-=.13*lower*(.48+.52*u)
    z,x=np.meshgrid(np.linspace(0,4.17,n),np.linspace(0,2.05,m),indexing='ij')
    rest=np.stack((x,x*0,z),axis=2)
    pins=(j<17)
    goal[pins]=seed[pins];ids=np.arange(n*m).reshape(n,m)
    # Make the measured, continuous shoulder contacts a strong fitting
    # objective, in addition to preventing penetration by all adjacent cloth.
    contacts=(j>=24)&(j<=49)&np.isfinite(front)&(relief<.021)&(gap<.72)
    def collision(pos):
        b=body.y(pos)
        active=np.where(np.isfinite(b)&(pos[:,1]>b-.012)&(~pins.ravel()))[0]
        hold=np.where(contacts.ravel() & np.isfinite(b))[0]
        all_ids=np.r_[active,hold]
        w=np.r_[np.full(len(active),48.),np.full(len(hold),6.)]
        dy=np.zeros((len(all_ids),3));dy[:,1]=-1.
        for axis in (0,2):
            delta=np.zeros(3);delta[axis]=.001
            t1=body.y(pos[all_ids]+delta);t2=body.y(pos[all_ids]-delta)
            dy[:,axis]=np.nan_to_num((t1-t2)/.002).clip(-3,3)
        rows=np.repeat(np.arange(len(all_ids)),3);cols=(3*all_ids[:,None]+np.arange(3)).ravel()
        mat=sparse.csr_matrix(((dy*w[:,None]).ravel(),(rows,cols)),shape=(len(all_ids),pos.size))
        return mat,w*(pos[all_ids,1]-b[all_ids]+.012)
    q=fit(rest,goal,pins,collision,[(12,.15,2.2,1.1),(22,.08,.45,.55)],initial=goal)
    q=resolve(q,goal)
    return q,body
if __name__=='__main__':
    q,b=seat();hits=actual_crossings(q)
    d=(b.y(q)-q[:,:,1])*87.72
    print('intersections',len(hits[0]),'front gap at shoulder',np.nanpercentile(d[24:45],[0,10,50,90]),'weft',np.percentile(np.linalg.norm(np.diff(q[17:],axis=1),axis=2)/(.068333),[0,1,99,100]),flush=True)
    np.save('/private/tmp/mf578-seated.npy',q)
