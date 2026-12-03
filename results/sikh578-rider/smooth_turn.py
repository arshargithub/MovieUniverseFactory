from source_route import *
params=[.108,.0313,.1338,.1888,.056,-.0101,-.0445]
out={k:reshape(q,params).astype('f') for k,q in patterns.items()}
released=out['released']
j=np.arange(len(released))
# The release turns towards the shoulder while the covered state turns
# forwards. Round the release bend separately after the common sewn edge.
w=smooth((j-5)/5)*(1-smooth((j-10)/9))
rng=np.random.default_rng(387)
for d in np.vstack((np.diag([.08,-.08,-.08]),rng.uniform([-.15,-.22,-.18],[.14,.10,.15],(400,3)))):
    trial=(released+w[:,None,None]*d).astype('f')
    if len(actual_crossings(trial[:20])[0]):continue
    if any(hits(trial,t) for t in ('skin','crown')) or len(actual_crossings(trial)[0]):continue
    out['released']=trial;np.savez_compressed(D/'turned-weft-388.npz',**out)
    print('Local turn correction:',d,flush=True);break
