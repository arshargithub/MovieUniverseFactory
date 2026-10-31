"""Record actual inspected static views; no whole-hand proof until chain review."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang440-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==362
B=Bridge(C);runs=B.runs(s)
notes={
 'contact439':'Actual colour/contact image inspected: all four fingers wrap inward around shaft, proximal knuckles remain on palm boundary, no backwards tip curl, thumb opposes from far side rather than extending as355claw. Cuff and wrist remain continuous in this crop. This view alone cannot reveal hidden palm/shaft collision.',
 'palm439':'Actual isolated B surface inspected with rest landmarks: four rounded pads curl toward palm, thumb base has broad opposed curve, no reversed nail-side joint. Wrist cut edge is diagnostic isolation, not a new mesh wound. Prop is intentionally absent, so no contact inference from this view alone.',
 'dorsal439':'Actual isolated A surface inspected: continuous back of hand and four knuckle humps, no detached digits or inverted MCP hinge. Thumb base does not form the former pointing spur. This view alone does not prove underside clearance.',
 'edge439':'Actual isolated edge inspected: connected wrist/palm, inward successive finger arcs and opposed rounded thumb form a C-shaped grip cavity. No hyperextended thumb or backwards finger fold visible. Actual shaft fits this cavity in the separate contact image; quantitative skin control is separate.'}
for step,note in notes.items():
 run=runs[step]
 v=dict(verdict='PASS',observation=note,comparison='Inspected native362views compared with actual hammer power-grip anatomy, source/rest landmarks and355negative control. Scoped static image component only; elbow90degree requirement deferred, motion/other hand/whole leader unqualified.',open_defects=[],evidence=run['artifacts'],run_digest=pk.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Component of whole static grasp; credit only after all revealing views and unchanged numerical tests.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
 B.record_review(T,step,v);(D/f'c362-{step}-review.json').write_text(json.dumps(v,indent=2)+'\n')
print('Four actual inspected view components retained; no whole grasp proof yet.')
