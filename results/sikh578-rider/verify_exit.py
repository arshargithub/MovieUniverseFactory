import numpy as np
from source_route import D,patterns,reshape,samples,check,hits
from fabric_proof import actual_crossings
rng=np.random.default_rng(578)
center=np.array([.108,.0313,.1338,.1888,.056,-.0101,-.0445])
for k in range(600):
    params=center+rng.normal(0,1,7)*[.07,.016,.032,.031,.045,.04,.029]
    out={name:reshape(q,params).astype('f') for name,q in patterns.items()}
    if min(check(samples(q)).min() for q in out.values()) < .006:continue
    if any(len(actual_crossings(q[:20])[0]) for q in out.values()):continue
    if any(hits(q,t) for q in out.values() for t in ('crown','skin')):continue
    if any(len(actual_crossings(q)[0]) for q in out.values()):continue
    print(k,params,flush=True);np.savez_compressed(D/'turned-weft-388.npz',**out);break
