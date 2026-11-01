"""Current-source camera/render repeat check only; inspect controls before batches."""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
from render_repeat455 import metrics,accepted
R=Path.cwd();D=R/'results/nihang457-articulation';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');B=Bridge(C);runs=B.runs(s);a,b=runs['profile457'],runs['probe457'];source=s['brief']['production_contract397']['input_proofs'][0]['artifact']
assert a['status']==b['status']=='RETURNED' and a['parent']==b['parent']==source
assert pk.read_json(R,a['artifacts']['snapshot']['path'])==pk.read_json(R,b['artifacts']['snapshot']['path'])
items=[]
for run,view in [(a,'shot425_leader'),(b,'leader_fullrear455')]:
 rows=pk.read_json(R,run['artifacts']['frames']['path']);r=next(x for x in rows if x['frame']==333);assert r['view']==view;p=R/Path(run['artifacts']['frames']['path']).parent/r['file'];assert pk.file_hash(p)==r['sha256'];im=Image.open(p).convert('RGB');assert im.size==(432,768);items.append((r,np.asarray(im),dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))))
m=metrics(items[0][1],items[1][1]);delta=float(np.max(abs(np.asarray(items[0][0]['camera_matrix'])-items[1][0]['camera_matrix'])));ok=accepted(m,source_exact=True,camera_delta=delta,profile_exact=True)
record=dict(status='PASS_CALIBRATED_SOURCE_PROFILE' if ok else 'FAIL',source=source,max_camera_entry_delta=delta,**m,strict_equal=m['max_rgb']==0,controls=[x[2] for x in items],profile=dict(engine='BLENDER_EEVEE',width=432,height=768,samples=4),calibration='Retained4551LSB64pixelrepeat allowance; source/camera/profile exact. Raw strict result preserved.',limitations='Technical alias/repeat test only; actual control images must be inspected before full batches. Not an artistic/AV/release pass.')
(D/f'PROFILE_MATCH{s["cycle"]}.json').write_text(json.dumps(record,indent=2)+'\n');(D/'PROFILE_MATCH457.json').write_text(json.dumps(record,indent=2)+'\n');assert ok,record;print(record)
