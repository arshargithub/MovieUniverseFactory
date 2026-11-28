"""Relax the last yarn discrepancies inside the clearance already present."""
from face_wrap_fit import *
from material_fit import edges
from scipy.optimize import least_squares
from scipy import sparse
def relaxed(q):
    J,v=obstacle(q,surface,.032,free)
    ja,va=unfolding(q);keep=va>.13
    return sparse.vstack((J*6,ja[keep]*.4)),np.r_[v*6,(va[keep]-.13)*.4]
if __name__=='__main__':
    q=np.load(D/'turned-face.npz')['q']
    q=fit(p,q,pins,relaxed,[(140,.008,.00005,.04),(160,.002,.000012,.01),(160,.0002,.000002,.008)],q)
    print(cloth_metric(p,q),len(crossings(q)[0]),form_hits(q,proof['fitting_form']))
    np.savez_compressed(D/'folded-face-fit.npz',q=q.astype('f'),rest=p.astype('f'))
