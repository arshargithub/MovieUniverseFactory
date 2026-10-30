import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
R=Path.cwd();D=R/'results/nihang431-grip';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state(T);assert s['cycle']==345
f=D/'NEUTRAL_SHAFT_FINDINGS_345.md';f.write_text('''# Independent spear-hand findings

Actual345left native neutral A/B/edge controls are saved and fresh-open rendered after diagnostic isolation repair. They provide the real thumb/MCP/precurve geometry; shading/mesh detail alone does not establish a robust anatomical recognizer. Edge native precurve is toward geometricB, and current left proximal phalanges bend toward that side. This differs from the Director-rejected right hand, whose native rest precurve isA but current proximal segments point-B. Do not flip both sides.

Current left still fails. Actual shaft radius is18mm. Before neutral edits, evaluated finger-region vertices penetrate its fitted cylindrical surface in all294/303/314/333/350/367samples, reaching about18mm in the index group. This radial vertex test is not an exact volume/end-cap or thumb-to-index collision solver, but such deep axial-region penetration is a blocker. Director433also identifies compressed thumb/index contact.

At333the source wrist matrix matches332source to1.5e-7;333is outside the276..314M1edited interval, so its forearm is unchanged. Wrist-to-middle-MCP axis is62.53degrees from the forearm, compared with5.72degrees in the actual native rest geometry. This vector comparison is not clinical flexion/deviation decomposition. Both Director433defects are substantiated.

Smallest next repair: HL1changes the elbow/forearm support to align with the existing hand direction while keeping wrist, every finger, shaft and horse exact. A two-link sphere-intersection control predicts approximately10degrees at333with preserved lengths, by raising/repositioning the elbow, not by bending fingers. Actual clothing/shoulder and phase pictures must test it. Then HL2corrects thumb and full shaft closure; it must recheck HL1because moving the grasp can affect support. Right rein HRremains independently failed. Body/flag/look work remains withheld until hand units qualify.
''')
ev=dict(findings=dict(path=str(f.relative_to(R)),sha256=pk.file_hash(f)),source=dict(path='.runtime/factory-native/leader429-c345-L_rest/hand433.json',sha256=pk.file_hash(R/'.runtime/factory-native/leader429-c345-L_rest/hand433.json')),wrist=dict(path='results/nihang431-grip/WRIST_AXIS_CONTROL.json',sha256=pk.file_hash(D/'WRIST_AXIS_CONTROL.json')))
obs=[dict(requirement=q['id'],status='FAIL' if q['id'] in {'leader','performance429'} else 'NOT_TESTED',observation='Independent left source diagnosis completed; thumb/shaft and wrist fail. No repaired grip or actor acceptance. Exact current findings bound.') for q in s['brief']['requirements']]+[dict(requirement=k,status='NOT_TESTED',observation='Diagnostic only, no repaired result or new authority; original355cap/history retained.') for k in ['__requirements__','__allowance__']]+[dict(requirement='__worker__',status='PASS',observation='Four declared neutral/source operations returned and actual images inspected.')]
eid='grip433-neutral345-outcome';c.retrospective(T,'outcome',dict(role='diagnostic',attempt='grip433-neutral345',observations=obs,evidence=ev),eid)
with c.connect() as con:v=rt.snapshot(con,T)
for key,x in v['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x:c.retrospective(T,'evaluate',dict(key=x['key'],evaluation=dict(admission_event=key,outcome_event=eid,result='inconclusive',observation='345was technical source/reference diagnosis, not a grip repair. Existing defects substantiated and next micro-unit narrowed; no art progress inferred.',evidence=ev)),'grip433-neutral345-eval-'+x['key'])
print('345actual diagnostic closed; left thumb/shaft/wrist fail, repair next')
