"""Freeze a geometry report taken from the saved native, including the negative control."""
import json,sys
from pathlib import Path
import numpy as np
from pattern_proof import D,measure
from fit_distance import form_hits
from material_fit import cloth_metric

n=int(sys.argv[1]);run=json.loads(Path(f'results/sikh552-head/shamla574-c{n}-dress-run.json').read_text())
native=Path(run['artifacts']['native']['path'])
record=json.loads((native.parent/'patch-evidence.json').read_text())
panels={k:np.array(v) for k,v in record['native_paths'].items()}
nr,nc=panels['released'].shape[:2]
u,v=np.meshgrid(np.linspace(-1.025,1.025,nc),np.linspace(0,4.17,nr));rest=np.stack((u,v,0*u),axis=-1)
m={k:measure(rest,p,p) for k,p in panels.items()}
m['shared_edge_error']=float(np.max(abs(panels['released'][0]-panels['covered'][0])))
m['native_shared_vertices']=len(record['seam_vertices'])
m['stand_intersections']=len(form_hits(panels['released'],json.loads(Path('results/sikh573-shamla/tailoring-form.json').read_text())))
m['straight_blend']={str(t):cloth_metric(rest,(1-t)*panels['covered']+t*panels['released'])['area_ratio'] for t in (.25,.5,.75)}
folder=D/f'c{n}-pattern';folder.mkdir(exist_ok=True)
(folder/'material-check.json').write_text(json.dumps(m,indent=2)+'\n')
print(m['shared_edge_error'],m['stand_intersections'],m['straight_blend'])
