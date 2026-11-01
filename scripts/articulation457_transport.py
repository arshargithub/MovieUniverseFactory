"""Return/guard verification only; never qualifies native art or AV."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
if sys.argv[1] in {'form455','pose455','integration455'}:print('Final form review reserved for actual visual assessment.');raise SystemExit(0)
R=Path.cwd();D=R/'results/nihang457-articulation';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);name=sys.argv[1];run=B.runs(s)[name];assert run['status']=='RETURNED';assert not pk.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects');note='Actual admitted native output transport only; no anatomy/wholeleader/AVpass.'
if name in {'target457','transfer457'}:
 import math
 folder=Path(run['artifacts']['native']['path']).parent
 label='wrist457.json' if (R/folder/'wrist457.json').exists() else 'lift457.json'
 data=pk.read_json(R,folder/label);assert len(data['frames'])==140 and all(x['value']<=x['threshold'] for x in data['guard'].values())
 if label=='wrist457.json':
  assert data.get('clearance') and all(x['consistent_inside_over_3mm']==0 for x in data['clearance']['rows'])
 note+=' Actual source/pose/frozen/localgrasp/horse/contact guards pass. Skin/art/AVnot inferred.'
if name=='flag457':
 folder=Path(run['artifacts']['native']['path']).parent;data=pk.read_json(R,folder/'flag457.json');assert all(x['value']<=x['threshold'] for x in data['metrics'].values());note+=' Actual current-input flag cache and original solver guards pass; no visual cloth/AVinference.'
v=dict(verdict='PASS',observation=note,comparison='Actual admitted outputs and closed source/preservation guards; artistic criterion not tested here.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Transport only, actual visual proof separate.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']});B.record_review(T,name,v);(D/f'c{s["cycle"]}-{name}-review.json').write_text(json.dumps(v,indent=2)+'\n');print(name,'transport recorded')
