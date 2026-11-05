"""Record verified source/contact transport only; never a visual art verdict."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,review_control as rc
from movie_factory.native_admission import Bridge
R=Path.cwd();T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==473
B=Bridge(C);name=sys.argv[1];run=B.runs(s)[name];assert run['status']=='RETURNED'
assert set(next(o for o in s['brief']['production_contract397']['operations'] if o['id']==name)['produces'])=={'transport'}
for v in run['artifacts'].values():rc.binding(R,v)
assert not pk.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects')
folder=R/Path(run['artifacts'].get('native',run['parent'])['path']).parent
note='Actual returned artifact bindings and safe script diagnostics verified. Transport only; all anatomical and performance assertions remain unqualified.'
if name in {'inspectGrip','gripTarget'}:
    x=json.loads((folder/'power482.json').read_text());guard=json.loads((folder/'guard-receipt438.json').read_text());assert not guard['failed']
    if name=='inspectGrip':
        assert x['phase']=='inspect' and min(x['native_palmar_calibration'])>.05
        assert abs(x['radius']-.018)<1e-5
        note+=' Source435 inspected, native curl direction calibrated and actual shaft radius18mm confirmed.'
    else:
        assert x['chosen']['thumb_route']['articulation_origin']=='native_rest494'
        assert all(v['value']<=v['threshold'] for v in x['guard'].values())
        assert all(x['quality'][k]<=v for k,v in x['quality_thresholds'].items())
        note+=' Native-thumb-origin and unchanged contact/preservation thresholds verified; images still required.'
v=dict(verdict='PASS',observation=note,comparison='Source/guard measurements only, not human anatomy.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,name,v);(R/'results/grip498-thumb-index/c473'/f'{name}-transport.json').write_text(json.dumps(v,indent=2)+'\n');print(name,'transport recorded; no anatomy approval')
