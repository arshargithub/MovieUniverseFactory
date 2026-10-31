"""Actual364 contact/edge/support observations before scoped phase proof."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang440-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==364;B=Bridge(C);runs=B.runs(s)
notes={
'contact440':'Actual current303/333/350/367colour contact images inspected individually/combined: inward finger enclosure and opposed thumb retained on shaft, no curled-backwards digits, separated pointing thumb or obvious crushing; cuff connects to wrist. Actual saved-source snapshots pass333persistence. Full-speed motion not judged from these frames.',
'edge440':'Actual current303/333/350isolated edge images inspected: consistent connected C-shaped grip and rounded thumb opposition, no flipped finger arc. Wrist isolation cut is diagnostic, not a newly authored opening. Actual pole/contact established separately; failed363selected303control is not reused as qualified evidence.',
'chain440':'Actual current303/333/350/367wider arm/leader frames inspected. Wrist/cuff/forearm remain connected while supporting the same pole, without a new acute wrist kink or sleeve separation attributable to this grip. Elbow is visibly more open in raised pose and measured119.62degrees; Director440ninety-degree target remains a separate pending arm correction. Existing head/clothes/flag/horse are not requalified.'}
for step,note in notes.items():
 run=runs[step];v=dict(verdict='PASS',observation=note,comparison='Actual362static whole grasp, physical grip reference and original339phase roles; no comparison to rejected355as a quality floor.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Component of scoped moving spear-grip pose proof; no whole leader or AV acceptance.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
 B.record_review(T,step,v);(D/f'c364-{step}-review.json').write_text(json.dumps(v,indent=2)+'\n')
print('Actual contact/edge/arm components retained; intended phase proof next.')
