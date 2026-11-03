"""Record source/transport only, never a generic artistic positive."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/grip475-enclosing';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);name=sys.argv[1];run=B.runs(s)[name];assert run['status']=='RETURNED';assert not pk.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects')
note='Actual returned source/output bindings verified; transport only, not anatomical credibility, motion or AVapproval.'
if name in ['static475','thumb']:
 p=Path(run['artifacts']['native']['path']).parent/('thumb475.json' if name=='thumb' else 'grip475.json');x=pk.read_json(R,str(p));assert all(v['value']<=v['threshold'] for v in x['guard'].values());assert all(x['quality'][k]<=v for k,v in x['quality_thresholds'].items());note+=' Actual frozen/source/length/source and actual distal cylinder-skin metrics pass their limited numerical thresholds. Images retain veto.'
v=dict(verdict='PASS',observation=note,comparison='Actual returned source/guard checks only.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']});B.record_review(T,name,v);(D/f'c{s["cycle"]}-{name}-transport.json').write_text(json.dumps(v,indent=2)+'\n');print(name,'transport recorded; art remains unqualified')
