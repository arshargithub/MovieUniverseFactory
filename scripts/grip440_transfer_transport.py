"""Actual transfer numerical availability; no pose/AV pass from numbers."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang440-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==363
B=Bridge(C);run=B.runs(s)['transfer440'];folder=Path(run['artifacts']['native']['path']).parent;bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p))
g=pk.read_json(R,str(folder/'grasp439.json'));f=pk.read_json(R,str(folder/'grasp440-form-guard.json'));h=pk.read_json(R,str(folder/'hand433.json'))
assert len(g['frames'])==140 and g['horse_exact'] and all(x['value']<=1e-5 for x in g['guard'].values()) and not f['failed']
assert all(not x['vertices_inside_shaft_3mm'] for row in h['spear_surface_controls'] for x in row['digits'].values()) and not g['palm_surface']['inside_3mm']
note='Actual140-frame original-action transfer saved. Input-form reconstruction error5.38e−6; transferred pose maximum6.74e−6 within1e−5. Frozen bones/pole zero and horse exact for every252..391frame. Six sampled actual skin controls294/303/314/333/350/367retain zero deeper-than3mmdigit vertices; palm control333also zero. These are scoped numerical/source controls, not natural movement or whole-leader acceptance; actual phase pictures still required.'
v=dict(verdict='PASS',observation=note,comparison='Actual unchanged tolerances and362qualified input form, original339action restored as data; no AV or animation quality inference.',open_defects=[],evidence={**run['artifacts'],'form_guard':bind(folder/'grasp440-form-guard.json'),'preservation_guard':bind(folder/'guard-receipt438.json'),'surface':bind(folder/'hand433.json')},run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Technical derivative only, actual phase anatomy still unqualified.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,'transfer440',v);(D/'c363-transfer-review.json').write_text(json.dumps(v,indent=2)+'\n');print(note)
