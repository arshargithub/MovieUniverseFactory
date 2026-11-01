"""Current425camera and actual333repeat control; not an art verdict."""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
from render_repeat455 import metrics,accepted
R=Path.cwd();D=R/'results/workflow463-outcome-review';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');runs=Bridge(C).runs(s);a,b=runs['profile463'],runs['full463_0'];source=runs['source463']['artifacts']['native'];assert a['status']==b['status']=='RETURNED' and a['parent']==b['parent']==source
assert pk.read_json(R,a['artifacts']['snapshot']['path'])==pk.read_json(R,b['artifacts']['snapshot']['path'])
items=[]
for run in [a,b]:
 rows=pk.read_json(R,run['artifacts']['frames']['path']);row=next(x for x in rows if x['frame']==333);p=R/Path(run['artifacts']['frames']['path']).parent/row['file'];assert pk.file_hash(p)==row['sha256'];im=Image.open(p).convert('RGB');assert im.size==(432,768);items.append((row,np.asarray(im),dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))))
m=metrics(items[0][1],items[1][1]);delta=float(np.max(abs(np.asarray(items[0][0]['camera_matrix'])-items[1][0]['camera_matrix'])));old=pk.read_json(R,'.runtime/factory-native/leader457-c394-profile457/frames.json')[0];historic=float(np.max(abs(np.asarray(old['camera_matrix'])-np.asarray(items[0][0]['camera_matrix']))));ok=accepted(m,source_exact=True,camera_delta=delta,profile_exact=True) and historic==0
v=dict(status='PASS_CALIBRATED_SOURCE_PROFILE' if ok else 'FAIL',source=source,camera_delta=delta,accepted425_camera_delta=historic,**m,controls=[x[2] for x in items],scope='Exact current source and accepted camera, bounded1LSB64pixelrepeat only; actual controls must be visually checked, not AV/art acceptance.');(D/'PROFILE_MATCH463.json').write_text(json.dumps(v,indent=2)+'\n');assert ok,v;print(v)
