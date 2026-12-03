"""Separate the turning shoulder edge from the next course without a pointed hem."""
from roll_transition import *
import itertools
q=np.load(D/'layback-on-shoulder.npz')['released']
j,u=np.indices(q.shape[:2]);win=np.exp(-((j-37)/4.8)**2)*np.exp(-(u/3.)**2)
best=11
for axis,dx in itertools.product((0,2,1),(-.07,.07,-.14,.14,-.26,.26)):
    v=q.copy();v[:,:,axis]+=dx*win
    hits=len(actual_crossings(v)[0])
    if hits<best:
        print(axis,dx,hits,flush=True);best=hits
        np.savez_compressed(D/'returned-leaf.npz',released=v)
    if hits==0:break
