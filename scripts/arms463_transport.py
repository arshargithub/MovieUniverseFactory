"""Source/numeric transport only. No art verdict from a worker success."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/workflow463-outcome-review';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);name=sys.argv[1];B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';assert not pk.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects')
note='Actual returned outputs/source verified, no anatomical/functional/reference/AVqualification.'
if name=='author463':
 p=Path(run['artifacts']['native']['path']).parent/'arms463.json';x=pk.read_json(R,str(p));assert all(v['value']<=v['threshold'] for v in x['guard'].values())
 if x.get('clearance'):assert all(row['consistent_inside_over_3mm']==0 for row in x['clearance']['rows'])
 note+=' Actual arm length/localfist/frozen/horse/pole/tip/reinprefix guards pass. Body/skin/pose remains unjudged.'
if name=='flag463':
 x=pk.read_json(R,str(Path(run['artifacts']['native']['path']).parent/'flag457.json'));assert all(v['value']<=v['threshold'] for v in x['metrics'].values());assert x['new_provenance']['pole_matrix_sha256']!=x['old_provenance']['pole_matrix_sha256'];note+=' Original solver numerical limits and current-input digest pass; actual flag/face/AV unjudged.'
if name=='source463':
 with C.connect() as con:records=[json.loads(row[0]) for row in con.execute('SELECT record FROM native_runs WHERE task=? AND id!=?',(T,run['id']))]
 owners=[r for r in records if r.get('artifacts',{}).get('native')==run['parent']];assert len(owners)==1;old=owners[0];B.qualified(old);assert pk.read_json(R,old['artifacts']['snapshot']['path'])==pk.read_json(R,run['artifacts']['snapshot']['path']);assert old['dependencies']==run['dependencies'];note+=' Read-only save matches actual qualified parent selected snapshot/dependencies.'
v=dict(verdict='PASS',observation=note,comparison='Actual source-bound numerical guard and saved-output controls only.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']});B.record_review(T,name,v);(D/f'c{s["cycle"]}-{name}-transport.json').write_text(json.dumps(v,indent=2)+'\n');print(name,'transport only recorded')
