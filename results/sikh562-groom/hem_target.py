"""Compare the strong lower silhouette against the registered source after growing its fringe."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.ndimage import median_filter, gaussian_filter1d
sys.path.insert(0,str(Path('results/sikh558-silhouette').resolve()))
from overlay import native,edges,reference_outline
D=Path('results/sikh562-groom')
rows=np.arange(506,683)
edge=gaussian_filter1d(median_filter(edges(native(196,'lowerpigment562','front'),rows),size=(5,1)),2.,axis=0)
delay=4*np.clip((rows-643)/35,0,1)
goal=reference_outline(rows-delay)
# The bare native neck has a different endpoint from the illustrated collar.
# Keep a few millimetres of central fall beneath the registered beard.
diff=.87*(goal-edge);diff=np.clip(diff,[-7,-26],[30,6])
diff*=np.clip((rows-514)/29,0,1)[:,None]
np.savez_compressed(D/'hem-target.npz',rows=rows.astype('f'),edges=edge.astype('f'),offsets=diff.astype('f'))
(D/'hem-target.json').write_text(json.dumps({int(y):{'current':a.round().astype(int).tolist(),'target':b.tolist(),'apply':d.round(1).tolist()} for y,a,b,d in zip(rows[::8],edge[::8],goal[::8],diff[::8])},indent=2)+'\n')
