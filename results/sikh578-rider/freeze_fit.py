"""Freeze a reproducible cloth fit, the source simulation, and exact triangulation checks."""
from pathlib import Path
import json, hashlib,sys
import numpy as np
from fit_textile import fit
from fabric_proof import actual_crossings
from movie_factory.adapters.blender.rider_fabric578 import subdivide
D=Path('results/sikh578-rider')
n=int(sys.argv[1]) if len(sys.argv)>1 else 374
from bias_pleat import released_target,softened_cover
src=Path('.runtime/factory-native/sikh552-rider-face-turban-c373-mounted578-dress')
def read(p):return json.loads(p.read_text())
def bind(p):return dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
r=read(src/'patch-evidence.json');chart=read(src/'contact-chart.json')
s=np.array(r['native_paths']['released'])
v=fit(np.array(r['native_render_paths']['released']),subdivide(s,3),(chart['x'],chart['z'],chart['y']),placement=released_target if n>=375 else None)
covered=subdivide(np.array(r['native_paths']['covered']),3)
if n>=375:
    covered=softened_cover(np.array(r['native_paths']['covered']))
cross={k:len(actual_crossings(a)[0]) for k,a in [('released',v),('covered',covered)]}
fitpath=D/f'seated-cut-{n}.npz';assert not fitpath.exists(), 'preserve the frozen trial'
np.savez_compressed(fitpath,released=v.astype('f'),covered=covered.astype('f'))
report=dict(physical_input=bind(src/'patch-evidence.json'),collision_chart=bind(src/'contact-chart.json'),pattern=bind(fitpath),solver=bind(D/'fit_textile.py'),crossings=cross,coarse_control_sha256=hashlib.sha256(np.asarray(s,dtype='<f4').tobytes()).hexdigest(),approved_parent=r['source_native'],hidden_gather='First 17 material courses keep their original 11 knots. Exact triangle checks use those faces and the triangular transition to the denser cloth.',static_only=True)
if n>=375:report['bias_layout']=bind(D/'bias_pleat.py')
(D/f'seated-cut-{n}.json').write_text(json.dumps(report,indent=2)+'\n')
print(report['pattern'],cross)
