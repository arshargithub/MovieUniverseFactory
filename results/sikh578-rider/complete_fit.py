from pathlib import Path
import sys,json,hashlib
import numpy as np
from freeze_utils import inputs
from pleat_fit import mounted_fit
from cover_fairing import wrap
from fabric_proof import actual_crossings
def bind(path):
    return dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
d=Path('results/sikh578-rider')
q,_=mounted_fit();_,_,coarse,_=inputs();w=wrap(coarse)
counts={k:len(actual_crossings(a)[0]) for k,a in [('released',q),('covered',w)]}
print('exact intersections',counts,flush=True)
np.savez_compressed('/private/tmp/mf578-fairing.npz',released=q,covered=w)
if any(counts.values()):raise SystemExit(2)
f=d/'seated-bias-375.npz';np.savez_compressed(f,released=q.astype('f'),covered=w.astype('f'))
doc=json.loads((d/'seated-cut-374.json').read_text());doc.update(pattern=bind(f),crossings=counts,
    input_control=bind(d/'seated-cut-374.json'),process=[bind(d/s) for s in ('bias_pleat.py','fit_textile.py','pleat_fit.py','cover_fairing.py','complete_fit.py')])
(d/'seated-bias-375.json').write_text(json.dumps(doc,indent=2)+'\n')
