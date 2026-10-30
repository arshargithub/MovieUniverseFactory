"""Actual inspected view transport; no whole-region/artistic proof or AV claim."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang429-leader';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state(T);br=Bridge(c);name=sys.argv[1];note=sys.argv[2];run=br.runs(s)[name];a=run['artifacts'];assert not json.loads((R/a['scripts']['path']).read_text()).get('known_source_defects')
v=dict(verdict='PASS',observation=note,comparison='Actual returned rendered source under current scoped proof; transport retained for next revealing view. No uninspected full-speed AV or whole-child art pass.',open_defects=[],evidence=a,run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Intermediate diagnostic/view retained; remaining scope proof required.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
br.record_review(T,name,v);(D/f'c{s["cycle"]}'/(name+'-review.json')).write_text(json.dumps(v,indent=2));print('Reviewed',name,'transport only')
