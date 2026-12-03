"""Seek a feasible folded cross-section through the actual source-side hem."""
import numpy as np
from scipy.optimize import differential_evolution
from scipy.spatial.transform import Rotation
from route_under_hem import *
def route_shape(q,params):
    shift_y,shift_z,angle,roll=params
    n=20;t=np.arange(n+1)
    w=eased(t/5.)*eased((21-t)/8.)
    p=q.copy();mid=q[:21].mean(1)
    rot=Rotation.from_rotvec(w[:,None]*np.array([roll,angle,0])).as_matrix()
    p[:21]=np.einsum('nij,nkj->nki',rot,q[:21]-mid[:,None])+mid[:,None]+w[:,None,None]*np.array([0.,shift_y,shift_z])
    return p
def score(q,pars):
    p=route_shape(q,pars)[:21]
    ys=p[:,:,1];zs=p[:,:,2];xs=p[:,:,0];coords=p[:,:,[2,1]]
    valid=zs>=np.interp(ys,chart['y'],chart['hem'])-.025
    lo=np.where(valid,crown(coords)-xs+.024,-1.).max(1)
    hi=(skin(coords)-xs-.018).min(1)
    lack=np.maximum(lo-hi,0)
    return lack.max()*10.+lack.sum()*.8+.035*np.sum(np.square(pars))+.03*np.maximum(lo,0).sum()
if __name__=='__main__':
    r=json.loads((src/'patch-evidence.json').read_text());out={}
    for name in ['covered','released']:
        q=np.array(r['native_render_paths'][name],dtype='f')
        opt=differential_evolution(lambda a:score(q,a),[(-.18,.28),(-.26,.22),(-.8,.8),(-.58,.58)],seed=122,popsize=7,maxiter=36,polish=False)
        p=route_shape(q,opt.x);p,slack=route(p)
        print(name,opt.x.round(3),'mm clearance shortfall',round(slack,2),'crossings',len(actual_crossings(p)[0]),flush=True)
        out[name]=p
    np.savez_compressed(D/'shaped-underhem-387.npz',**out)
