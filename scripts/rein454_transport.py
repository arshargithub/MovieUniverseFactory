"""Technical/component transport only; never infer artistic acceptance."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume/recovery1';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);step=sys.argv[1];run=B.runs(s)[step];assert run['status']=='RETURNED';assert not pk.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects')
note='Native derivative returned through admitted bridge; technical transport only. Actual complete right grasp/contact remains unqualified until all revealing views are inspected.'
if step=='right_target441':
 p=Path(run['artifacts']['native']['path']).parent/'rein441.json';g=pk.read_json(R,str(p));assert all(x['value']<=x['threshold'] for x in g['guard'].values());assert len(g['frames'])==140
 note+=' Actual441guards: pose/frozen/pole at unchanged1e-5, horse exact, rein prefix at1e-5meters across140frames; right wrist and accepted left hand are frozen. No anatomy from these metrics.'
v=dict(verdict='PASS',observation=note,comparison='Actual returned technical outputs versus admitted frozen guards; no shape/contact/AV pass.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Transport and preserved context only; actual art review separate.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,step,v);(D/f'c{s["cycle"]}-{step}-review.json').write_text(json.dumps(v,indent=2)+'\n');print(step,'transport recorded')
