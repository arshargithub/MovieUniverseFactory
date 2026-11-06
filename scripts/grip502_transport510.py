"""Record verified source/contact transport only; never a visual art verdict."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,review_control as rc
from movie_factory.native_admission import Bridge
R=Path.cwd();T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==510
B=Bridge(C);name=sys.argv[1];run=B.runs(s)[name];assert run['status']=='RETURNED'
assert set(next(o for o in s['brief']['production_contract397']['operations'] if o['id']==name)['produces'])=={'transport'}
for v in run['artifacts'].values():rc.binding(R,v)
assert not pk.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects')
folder=R/Path(run['artifacts'].get('native',run['parent'])['path']).parent
note='Actual returned artifact bindings and safe script diagnostics verified. Transport only; all anatomical and performance assertions remain unqualified.'
if name=='inspectGrip':
    x=json.loads((folder/'anatomy502.json').read_text());guard=json.loads((folder/'guard-receipt438.json').read_text());assert not guard['failed']
    assert x['frame']==276 and x['pose_restore_error']<=1e-5 and x['skin_restore_error']<=1e-5
    assert x['posed']['vertices'] and len(x['posed']['vertices'])==len(x['neutral']['vertices'])
    assert [q['index'] for q in x['posed']['vertices']]==[q['index'] for q in x['neutral']['vertices']]
    assert all(f'finger{i}-{j}.L' in x['neutral_bones'] for i in [1,2] for j in [1,2,3])
    note+=' Exact retained482source, index/thumb neutral-versus-posed vertex correspondence and complete pose/skin restoration checked. No contact or anatomy success inferred.'
if name=='gripTarget':
    x=json.loads((folder/'donor502.json').read_text());assert x['frame']==276 and x['unbound'] and not x['artistic_acceptance'] and x['frozen_bone_error']<=1e-5
    assert x['asset']['sha256']=='28675dcd6b20bbb5ddf1c950078e2d7497422505e176289f79747c5a52959c91'
    note+=' Source/rig and unbound-static target status verified; wrist/cylinder/fist images NOT_RUN.'
v=dict(verdict='PASS',observation=note,comparison='Source/guard measurements only, not human anatomy.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,name,v);(R/'results/grip502-fist/c510'/f'{name}-transport.json').write_text(json.dumps(v,indent=2)+'\n');print(name,'transport recorded; no anatomy approval')
