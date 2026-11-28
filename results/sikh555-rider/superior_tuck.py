"""Refit only the far corner of the face cover above the observed helix."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
from yarn_bias import area, shear, field, cells, overhead, obstacle, bend, smooth
from material_fit import fit, cloth_metric
from panel_checks import crossings


def solve():
    folder=Path('results/sikh555-rider')
    with np.load(folder/'cheek-selvage.npz') as data:
        source=data['q'].astype(float); rest=data['rest'].astype(float)
    record=json.loads((folder/'cottonfall-94-review/unit-outcome.json').read_text())
    readback=json.loads((Path(record['native']['path']).parent/'patch-evidence.json').read_text())
    if not np.array_equal(rest,np.asarray(readback['cloth_controls']['Uncovered']).reshape(rest.shape)):
        raise ValueError('The original cloth measurements changed on the current shoulder')
    row,col=np.indices(source.shape[:2])
    influence=smooth((row-45)/29)*smooth((col-1)/7)
    angle=.40*influence
    target=source.copy()
    y=source[:,:,1]+.70;z=source[:,:,2]-.03
    target[:,:,1]=-.70+np.cos(angle)*y-np.sin(angle)*z
    target[:,:,2]=.03+np.sin(angle)*y+np.cos(angle)*z
    frozen=(row<=41)|((col==0)&(row<61));frozen[-1,-1]=True
    free=(~frozen).ravel()
    # The actual front edge and nape are accepted controls. The far cheek may
    # fold naturally to absorb the extra rise while preserving woven lengths.
    shape=bend@target.ravel()
    q=target.copy()
    for stiffness,anchor,iterations in ((.12,.03,90),(.045,.004,105),(.012,.0005,100),(.002,.000025,115),(.0002,.000001,145)):
        def contact(v):
            j,r=obstacle(v,field,.026,free)
            h,k=overhead(v)
            c,d=cells(v,field);active=d>.022
            a,ar=area(v,.14);s,sr=shear(v,.36)
            mark=np.flatnonzero(((row>=74)&(col>=8)).ravel()&(v[:,2]<.467))
            ceiling=sparse.coo_matrix((np.ones(len(mark)),(np.arange(len(mark)),mark*3+2)),shape=(len(mark),v.size))
            return sparse.vstack((j*7,h*15,c[active]*6,bend*stiffness,a*stiffness,s*stiffness,ceiling*8)),np.r_[r*7,k*15,(d[active]-.022)*6,(shape-bend@v.ravel())*stiffness,ar*stiffness,sr*stiffness,(.467-v[mark,2])*8]
        q=fit(rest,target,frozen,contact,[(iterations,stiffness*.42,anchor,.014)],q)
    metric=cloth_metric(rest,q); hits=crossings(q)[0]
    print(metric, 'self crossings',len(hits),'outer overlap estimate',max(overhead(q.reshape(-1,3))[1],default=0), flush=True)
    if max(abs(v-1) for v in metric['yarn_ratio'])>=.005 or len(hits):
        raise ValueError('New terminal fold does not preserve the cotton')
    np.savez_compressed(folder/'superior-tuck.npz',q=q.astype('f'),rest=rest.astype('f'))


if __name__=='__main__':
    solve()
