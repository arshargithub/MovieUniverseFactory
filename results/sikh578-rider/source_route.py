"""Fit the gathered cotton beneath the true crown rim before turning it toward the face."""
import json
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.ndimage import distance_transform_edt, map_coordinates
from scipy.optimize import differential_evolution
from fabric_proof import actual_crossings
from movie_factory.adapters.blender.rider_fabric578 import layout

D = Path('results/sikh578-rider')
S = next(Path('.runtime/factory-native').glob('*c387-mounted578-dress'))
raw = json.loads((S/'patch-evidence.json').read_text())
patterns = {k:np.asarray(v) for k,v in raw['native_render_paths'].items()}
chart = np.load(S/'sewn-ear-pocket.npz')
surfaces = np.load(S/'source-side-input-surfaces.npz')

def smooth(x):
    x = np.clip(x,0,1)
    return x*x*(3-2*x)

def reshape(q,params):
    twist, slide, advance, sink, middle, outward, pitch = params
    j = np.arange(len(q))
    w = 1-smooth((j-3)/13)
    rot = Rotation.from_euler('y',(twist*w)[:,None]).as_matrix()
    center = q.mean(1)
    r = np.einsum('jik,juk->jui',rot,q-center[:,None,:])+center[:,None,:]
    a = smooth(j/4)*(1-smooth((j-5)/12))
    r[:,:,0] += (w*slide+a*outward)[:,None]
    r[:,:,1] += (w*advance+a*middle)[:,None]
    r[:,:,2] += (w*pitch-a*sink)[:,None]
    return r

def field(k):
    a=chart[k];idx=distance_transform_edt(~np.isfinite(a),return_distances=False,return_indices=True)
    return a[tuple(idx)]
C=field('crown');H=field('skin')
hem=np.interp(chart['y'],chart['y'][np.isfinite(chart['hem'])],chart['hem'][np.isfinite(chart['hem'])])
def check(v):
    x,y,z=v.T
    idx=np.array([(z-chart['z'][0])/(chart['z'][1]-chart['z'][0]),(y-chart['y'][0])/(chart['y'][1]-chart['y'][0])])
    sk=map_coordinates(H,idx,order=1,mode='nearest')-x
    cr=x-map_coordinates(C,idx,order=1,mode='nearest')
    rim=np.interp(y,chart['y'],hem)-z
    return np.minimum(sk,np.maximum(cr,rim))
def samples(q):
    r=q[:12,::3]
    return np.concatenate([r.reshape(-1,3),((r[:-1]+r[1:])/2).reshape(-1,3),((r[:,:-1]+r[:,1:])/2).reshape(-1,3),((r[:-1,:-1]+r[1:,1:])/2).reshape(-1,3)])
def fit(params):
    margins=np.concatenate([check(samples(reshape(q,params))) for q in patterns.values()])
    bad=np.maximum(0,.022-margins)
    return 40*bad.max()+8*np.sqrt(np.mean(bad**2))+.04*np.linalg.norm(params)
def triangles(q):
    v,fs=layout(q)
    return v[np.array([(f[0],f[i],f[i+1]) for f in fs if max(f)<300 for i in range(1,len(f)-1)])]
def hits(q,tag):
    A=triangles(q);B=surfaces[tag+'_vertices'][surfaces[tag+'_triangles']].astype(float)
    amin,amax=A.min(1),A.max(1);bmin,bmax=B.min(1),B.max(1)
    ai,bi=np.nonzero(((amin[:,None]<=bmax)&(amax[:,None]>=bmin)).all(2))
    A,B=A[ai],B[bi]
    ea=np.roll(A,1,axis=1)-A;eb=np.roll(B,1,axis=1)-B
    na=np.cross(ea[:,0],ea[:,1]);nb=np.cross(eb[:,0],eb[:,1])
    axes=np.concatenate([na[:,None],nb[:,None],np.cross(ea,na[:,None]),np.cross(eb,nb[:,None]),np.cross(ea[:,:,None],eb[:,None,:]).reshape(len(ai),9,3)],1)
    va=np.einsum('nvk,nak->nva',A,axes);vb=np.einsum('nvk,nak->nva',B,axes)
    return int((~((va.max(1)<vb.min(1)-1e-12)|(vb.max(1)<va.min(1)-1e-12)).any(1)).sum())
if __name__=='__main__':
    import sys
    for seed in range(4):
        bounds=[(.1,1.55),(-.06,.13),(-.08,.14),(.01,.36),(-.14,.18),(-.12,.14),(-.06,.08)]
        res=differential_evolution(fit,bounds,popsize=5,maxiter=35,seed=seed,polish=True,tol=.008)
        changed={k:reshape(q,res.x).astype('f') for k,q in patterns.items()}
        stats={k:[hits(v,'crown'),hits(v,'skin'),len(actual_crossings(v)[0])] for k,v in changed.items()}
        print(seed,res.fun,res.x.round(4),stats,flush=True)
        if all(not any(counts) for counts in stats.values()):
            np.savez_compressed(D/'turned-weft-388.npz',**changed);break
