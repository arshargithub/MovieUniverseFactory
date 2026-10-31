"""Review no-edit transport only, after actual native/source comparisons."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang440-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==365
B=Bridge(C);step=sys.argv[1];assert step in ['preview_source440'];run=B.runs(s)[step]
parent=Path(run['parent']['path']).parent/'snapshot.json';before=pk.read_json(R,str(parent));after=pk.read_json(R,run['artifacts']['snapshot']['path']);assert before==after
note='Actual no-edit save snapshot equals source exactly at333; dependency/selected-state checks passed. '+('Canonical362static source form consumed without new authoring.' if step=='static440' else 'Qualified364moving-grasp pose source saved without re-authoring for actual-speed preview; Director AV remains pending.')+' No new visual/motion/whole-leader acceptance.'
v=dict(verdict='PASS',observation=note,comparison='Actual parent/output full selected snapshots equal; source hashes bound by admitted Bridge.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Read-only source transport, not artistic credit.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,step,v);(D/f'c365-{step}-review.json').write_text(json.dumps(v,indent=2)+'\n');print(step,'exact source save; transport only')
