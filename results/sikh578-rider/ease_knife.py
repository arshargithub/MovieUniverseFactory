"""Balance yarn lengths, the folded layer order and a smooth shoulder transition."""
import sys
import numpy as np
from scipy import sparse
from layer_clearance import resolve
from fabric_proof import actual_crossings
sys.path.insert(0,'results/sikh555-rider')
from material_fit import fit
from cloth_support import Support
from freeze_utils import inputs

def ease(sheet,goal):
    q=sheet.copy()
    n,m=q.shape[:2]
    z,x=np.meshgrid(np.linspace(0,4.17,n),np.linspace(0,2.05,m),indexing='ij')
    rest=np.stack((x,x*0,z),axis=2)
    pins=np.zeros((n,m),dtype=bool);pins[:32]=True
    # The established upper garment fit is frozen. Optimise the actual
    # free rectangle below it and project each trial against the dress.
    _,_,_,chart=inputs();support=Support(chart)
    width=3*n*m
    def collision(pos):
        gap=pos[:,1]-support.ceiling(pos)
        active=np.where((gap>0)&(~pins.ravel()))[0];count=len(active)
        return sparse.csr_matrix((np.full(count,-28.),(np.arange(count),3*active+1)),shape=(count,width)),28.*gap[active]
    # Solve the unpinned rows only to avoid singular constrained defects
    # being attributed to the already-woven narrow gathering.
    for i in range(3):
        out=fit(rest,goal,pins,collision,[(10,.09,2.5,.8),(9,.065,.8,.4)],initial=q)
        q=resolve(out,goal)
        print('round',i,'intersections',len(actual_crossings(q)[0]),'weft',np.percentile(np.linalg.norm(np.diff(q[32:],axis=1),axis=2)/(2.05/30),[0,1,99,100]),flush=True)
        goal=goal*.40+q*.60
    return q

if __name__=='__main__':
    z=np.load('/private/tmp/mf578-knife-study.npz')
    q=ease(np.load('/private/tmp/mf578-separated.npy'),np.load('/private/tmp/mf578-separated.npy'))
    np.save('/private/tmp/mf578-eased.npy',q)
