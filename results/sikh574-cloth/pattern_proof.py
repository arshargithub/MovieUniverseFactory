"""Numerical feasibility only: fit one rectangular pattern to two measured pose guides."""
from pathlib import Path
import json,sys
import numpy as np
from scipy import sparse
from scipy.ndimage import gaussian_filter1d
sys.path.insert(0,'results/sikh555-rider')
from material_fit import fit,cloth_metric
from panel_checks import crossings

D=Path('results/sikh574-cloth')
C=Path('.runtime/factory-native/sikh552-rider-face-turban-c324-shamla573-dress/patch-evidence.json')
def unit(v):
    return v/np.maximum(1.e-10,np.linalg.norm(v,axis=-1,keepdims=True))
def arc(points):
    return np.r_[0,np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=-1))]
def guide(a,W,rows,cols):
    c=a.mean(1);dist=arc(c);t=np.linspace(0,1,rows)
    raw=np.array([np.interp(t,dist/dist[-1],v) for v in a.reshape(len(a),-1).T]).T.reshape(rows,-1,3)
    mid=raw.mean(1);tangent=unit(np.gradient(gaussian_filter1d(mid,1,axis=0,mode='nearest'),axis=0))
    across=unit(raw[:,-1]-raw[:,0]);across=unit(across-tangent*(tangent*across).sum(1)[:,None])
    perpendicular=unit(np.cross(tangent,across))
    # Angle changes store the excess width in folds. Every adjacent transverse
    # pair starts at exactly W/(cols-1), even inside the narrow tuck.
    spread=np.linalg.norm(raw[:,-1]-raw[:,0],axis=-1).clip(.075,W*.99)
    sine=np.sqrt(1-(spread/W)**2)
    pleat=np.where(np.arange(cols-1)%2,1.,-1.)
    steps=(spread/W)[:,None,None]*across[:,None]+sine[:,None,None]*pleat[None,:,None]*perpendicular[:,None]
    pos=np.concatenate([np.zeros((rows,1,3)),np.cumsum(steps*W/(cols-1),axis=1)],axis=1)
    return mid[:,None]+pos-pos.mean(1,keepdims=True)
def measure(rest,p,g):
    m=cloth_metric(rest,p)
    m['width_range']=np.linalg.norm(np.diff(p,axis=1),axis=2).sum(1)[[0,-1]].tolist()
    m['max_centerline_error']=float(np.linalg.norm(p.mean(1)-g.mean(1),axis=1).max())
    m['self_crossing_triangle_pairs']=len(crossings(p)[0])
    return m
def main():
    source={k:np.array(v) for k,v in json.loads(C.read_text())['native_paths'].items()}
    rows,cols=41,17
    W,L=2.05,4.45
    s,w=np.meshgrid(np.linspace(0,L,rows),np.linspace(-W/2,W/2,cols),indexing='ij')
    rest=np.stack([w,s,np.zeros_like(s)],axis=-1)
    def empty(x):return sparse.csr_matrix((0,x.size)),np.empty(0)
    pins=np.zeros((rows,cols),bool)
    pins[0,[0,cols//2,-1]]=True
    results={};poses={}
    for name,a in source.items():
        fixed=pins.copy()
        if name=='covered':fixed[-1,cols//2]=True
        g=guide(a,W,rows,cols)
        p=fit(rest,g,fixed,empty,[(24,.4,.008,.02),(30,.85,.00012,.005),(60,1.,.000001,.001)])
        results[name]=measure(rest,p,g)
        poses[name]=p
    poses['linear_midpoint']=(poses['covered']+poses['released'])/2
    results['linear_midpoint']=measure(rest,poses['linear_midpoint'],poses['linear_midpoint'])
    results['flat_dimensions']=dict(length=L,width=W,units='native head units')
    np.savez_compressed(D/'fixed-pattern-control.npz',rest=rest,**poses)
    (D/'pattern-metrics.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results))
if __name__=='__main__':main()
