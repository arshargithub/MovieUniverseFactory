"""Freeze only a measured, crossing-free candidate for the native handler."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from fabric_proof import actual_crossings

def bind(p):return dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
if __name__=='__main__':
    d=Path('results/sikh578-rider');old,name,release,cover,*solvers=sys.argv[1:]
    prev=d/(old+'.json');o=json.loads(prev.read_text())
    def get(path,key):
        q=np.load(path)
        return (q[key] if hasattr(q,'files') else q).astype('f')
    q=get(release,'released');w=get(cover,'covered');cross={k:len(actual_crossings(a)[0]) for k,a in [('released',q),('covered',w)]}
    assert cross=={'released':0,'covered':0},cross
    assert np.max(np.abs(q[0]-w[0]))<1e-5
    f=d/(name+'.npz');assert not f.exists()
    np.savez_compressed(f,released=q,covered=w)
    o.update(pattern=bind(f),crossings=cross,input_control=bind(prev),solver_stages=[bind(d/s) for s in solvers]);o.pop('review',None)
    rec=d/(name+'.json');rec.write_text(json.dumps(o,indent=2)+'\n')
    p=Path('src/movie_factory/adapters/blender/rider_mounted_shamla578.py');s=p.read_text();assert bind(prev)['sha256'] in s
    p.write_text(s.replace(old,name).replace(bind(prev)['sha256'],bind(rec)['sha256']))
