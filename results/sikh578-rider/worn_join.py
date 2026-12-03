"""Keep the measured inner material gathered until it clears the source-side hem."""
import json
from source_route import D,np,smooth
from pathlib import Path
from fabric_proof import actual_crossings
B=next(Path('.runtime/factory-native').glob('*c395-mounted578-dress'))
ev=json.loads((B/'patch-evidence.json').read_text())
old=np.load(D/'registered-corner.npz')['covered'].astype(float)
p=np.array(ev['native_render_paths']['covered'])
jj,ii=np.indices(old.shape[:2])
def blend(start,end):
    a=smooth((jj-start)/(end-start))
    q=old*(1-a[:,:,None])+p*a[:,:,None]
    # Keep the top fold inside the physical entry slit as it rises toward the ear.
    b=smooth((jj-57)/6)*smooth((ii-25)/4)
    q=q*(1-b[:,:,None])+old*b[:,:,None]
    # Sample the correct side of the last skin-facing corner. The outer
    # lip stays opaque above it, with a smooth join to the free selvage.
    q[:,:,0]+=.022*np.exp(-((jj-76.)/2.8)**2-((ii-23.)/2)**2)
    return q.astype('f')
if __name__=='__main__':
    for start,end in [(19,31),(21,31),(22,38),(24,38),(24,45),(18,46)]:
        q=blend(start,end)
        width=np.linalg.norm(np.diff(q,axis=1),axis=2).sum(1)*87.72
        print(start,end,'cross',len(actual_crossings(q)[0]),'width',np.percentile(width,[0,50,100]),flush=True)
        if len(actual_crossings(q)[0])==0:
            np.savez_compressed(D/'relieved-joined-wrap.npz',covered=q);break
