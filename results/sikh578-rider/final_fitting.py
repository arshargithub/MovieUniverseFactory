"""Smooth the lateral tension line and separate a real diagonal outer leaf in the drape."""
from pathlib import Path
import json
import numpy as np
from scipy.ndimage import gaussian_filter1d
from fabric_proof import actual_crossings
from buckle_clearance import D,obstacles,contact
from returned_hem_corner import corner
from source_route import smooth

def prepare():
    source=next(Path('.runtime/factory-native').glob('*c399-mounted578-dress/patch-evidence.json'))
    d=json.loads(source.read_text())
    pose={k:np.array(v) for k,v in d['native_render_paths'].items()}
    q=pose['covered'];j,i=np.indices(q.shape[:2]);theta=np.unwrap(np.arctan2(q[:,:,0],-q[:,:,1]),axis=0)
    r=np.linalg.norm(q[:,:,:2],axis=2);z=q[:,:,2]
    # The two visible outliers at the cheek are material stations 63 and 19,
    # located by projecting the actual evaluated panel into the arrival camera.
    # Smooth the envelope longitudinally, keeping both retained ear contacts.
    w=smooth((j-12)/7)*(1-smooth((j-64)/9)*smooth((i-18)/7))*smooth((77-j)/6)
    rad=(gaussian_filter1d(r,3.,axis=0)-r)*w
    p=q.copy();p[:,:,:2]+=q[:,:,:2]/r[:,:,None]*rad[:,:,None]
    zgoal=gaussian_filter1d(z,3.,axis=0)
    p[:,:,2]+=w*(zgoal-z)
    for a in (1,.85,.68,.50,.35):
        o=q+a*(p-q);num=len(actual_crossings(o)[0])
        print('smooth',a,num,flush=True)
        if not num:
            np.savez_compressed(D/'continuous-cheek-line.npz',covered=o.astype('f'));break
    q=pose['released']
    # Return the outer leaf at the hem. Side order is opposite on the other leaf.
    shape=corner(q[:,::-1].copy(),117,65,.51)[:,::-1].copy()
    assert not len(actual_crossings(shape)[0]) and not any(len(contact(shape,b)) for b in obstacles)
    np.savez_compressed(D/'diagonal-returned-tip.npz',released=shape.astype('f'))
if __name__=='__main__':prepare()
