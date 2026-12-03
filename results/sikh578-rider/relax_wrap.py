"""Recover the wide wrap's yarn lengths with fixed sewn and tucked ends."""
import numpy as np
from scipy import sparse
import sys
from wide_wrap import covering,D,head_field,evaluate,smooth
from fabric_proof import actual_crossings
sys.path.insert(0,'results/sikh555-rider')
from material_fit import fit

def relax():
    original=np.load(D/'seated-bias-375.npz')['covered'].astype(float)
    goal=covering()
    n,m=goal.shape[:2]
    z,x=np.meshgrid(np.linspace(0,4.17,n),np.linspace(0,2.05,m),indexing='ij')
    rest=np.stack((x,x*0,z),axis=2);pins=np.zeros((n,m),bool)
    pins[:17]=True;pins[-3:]=True;goal[pins]=original[pins]
    field,levels=head_field()
    def collision(pos):
        gap,dr=evaluate(pos,field,levels);am=gap+.030
        active=np.where((am>0)&(~pins.ravel()))[0]
        return sparse.csr_matrix(((-dr[active]*28).ravel(),(np.repeat(np.arange(len(active)),3),(3*active[:,None]+np.arange(3)).ravel())),shape=(len(active),pos.size)),am[active]*28
    q=fit(rest,goal,pins,collision,[(18,.12,2.0,1.),(28,.055,.32,.55)],initial=goal)
    hits=actual_crossings(q)
    print('relaxed',len(hits[0]),np.unique((hits[0]-360)//60+17,return_counts=True),'width mm',np.percentile(np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72,[0,1,50,99,100]),'warp',np.percentile(np.linalg.norm(np.diff(q[17:],axis=0),axis=2)/(4.17/77),[0,1,99,100]),flush=True)
    return q
if __name__=='__main__':np.save('/private/tmp/mf578-faced.npy',relax())
