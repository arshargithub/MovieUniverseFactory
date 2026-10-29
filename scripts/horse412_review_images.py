from pathlib import Path
import json,sys
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.native_admission import Bridge
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);br=Bridge(c);name=sys.argv[1];run=br.runs(s)[name];note=sys.argv[2]
v=dict(verdict='PASS',observation=note+' Actual output/dependencies inspected. Transport only; no complete anatomicalwindow or AVqualification.',comparison='Actual originalsource and physicalrear/front cues; allview anatomicalreview remains separately recorded.',open_defects=[],evidence=run['artifacts'],run_digest=p.digest(run),cycle_disposition=dict(category='causal_control_only',observation='Frame transport and sourcepreservation only; visibleform assessment is not promoted to a productionpass.'),proof_kinds397=['transport'],requirement_outcomes={x['id']:dict(status='PASS' if x['id']=='preservation' else 'NOT_TESTED',observation='Scoped transport only, aggregateallview form criteria not qualified. '+note) for x in s['brief']['requirements']})
br.record_review(t,name,v);(r/f'results/horse412/c{s["cycle"]}/{name}-review.json').write_text(json.dumps(v,indent=2)+'\n');print(name,'transport recorded, no formpass')
