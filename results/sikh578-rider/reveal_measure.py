"""Measure the installed linear shape control between its two exact, evaluated endpoints."""
import sys
from pathlib import Path
import json
import numpy as np
from fabric_proof import actual_crossings
from hashlib import sha256

def measure(n):
    home=Path('results/sikh578-rider')
    folder=home/f'c{n}-shamla';folder.mkdir(exist_ok=True)
    scene=Path('.runtime/factory-native')/f'sikh552-rider-face-turban-c{n}-mounted578-dress'
    raw=json.loads((scene/'patch-evidence.json').read_text())
    matrix=np.asarray(raw['crown_local_to_world'])[:3,:3]
    a,b=(np.asarray(raw['native_render_paths'][k]) for k in ['released','covered'])
    def yarn(q,axis):return np.linalg.norm(np.diff(q@matrix.T,axis=axis),axis=2).sum(axis)*100
    rows=[]
    for amount in (1,.75,.5,.25,0):
        panel=a+(b-a)*amount;width=yarn(panel,1)
        rows.append(dict(covered_fraction=amount,median_breadth_cm=float(np.median(width)),breadth_range_cm=[float(width.min()),float(width.max())],self_intersection_pairs=len(actual_crossings(panel)[0])))
    diff=yarn(b,0)-yarn(a,0);warp=int(np.abs(diff).argmax())
    result=dict(cycle=n,source=dict(path=str(scene/'patch-evidence.json'),sha256=sha256((scene/'patch-evidence.json').read_bytes()).hexdigest()),tested='Static geometry sampled from the existing single, linear tuck control in the frozen ride pose. No performance, hand-contact or motion simulation claim.',wearing_states=rows,max_end_to_end_fiber_difference_cm=float(abs(diff[warp])),material_column=warp,released_length_cm=float(yarn(a,0)[warp]),covered_length_cm=float(yarn(b,0)[warp]),implication='A continuous mesh and individually collision-free endpoints cannot qualify the installed linear route through the untuck.')
    (folder/'reveal-control.json').write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
    print(json.dumps(measure(int(sys.argv[1])),indent=2))
