from pathlib import Path
import json,sys,numpy as np
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.native_admission import Bridge
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);name=sys.argv[1];note=sys.argv[2];br=Bridge(c);run=br.runs(s)[name];out=r/'.runtime/factory-native'/run['id'];extra={}
if name in ['zero','apply']:
 d=json.loads((out/'pivot416.json').read_text());assert d['original_shapes_weights_preserved'] and d['body_bone_error']<3e-5 and d['world_error']<3e-6 and d['prefix_error']<3e-6
 if name=='zero':assert d['max_skin_delta_m']<3e-6
 extra={k:dict(path=str((out/f).relative_to(r)),sha256=p.file_hash(out/f)) for k,f in [('pivot_report','pivot416.json'),('actual_pose_skin','pivot416.npz')]}
v=dict(verdict='PASS',observation=note,comparison='Actual80source, closedFKcase/control and source-preservation data; actualallview anatomicalreview remains separate.',open_defects=[],evidence=dict(run['artifacts'],**extra),run_digest=p.digest(run),cycle_disposition=dict(category='causal_control_only',observation='Transport/controlonly; no form or motionpass from numericalsuccess.'),proof_kinds397=['transport'],requirement_outcomes={x['id']:dict(status='PASS' if x['id']=='preservation' else 'NOT_TESTED',observation='Nativecontrolpreservation only; knownartfailures/pendingviews not promoted. '+note) for x in s['brief']['requirements']})
br.record_review(t,name,v);o=r/f'results/horse416/c{s["cycle"]}';(o/(name+'-review.json')).write_text(json.dumps(v,indent=2)+'\n');print('recorded',name,'transportonly')
