"""Reviewed source/feature reconciliation438; no native dispatch or new allowance."""
import json,sqlite3
from pathlib import Path
from movie_factory import production_workflow as wf,production_governance as gov,production_knowledge as pk
R=Path.cwd();D=R/'results/workflow438-recovery';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');state=C.state(T)
assert state['cycle']==350 and state['max_corrections']==355
with C.connect() as con:
 assert not con.execute('SELECT 1 FROM heavy_job').fetchone()
 before=gov.snapshot(con,full=True)
assert 'scope438' not in before['tasks'][T]
backup=R/'.runtime/workflow438-before.sqlite3'
assert not backup.exists()
with sqlite3.connect(backup) as target, C.connect() as source:source.backup(target)
(D/'governance-before.json').write_text(json.dumps(before,indent=2))
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
task=before['tasks'][T];cap=next(n for n in gov.ancestors(before,task['node']) if before['nodes'][n]['kind']=='capability')
peers={k for k,v in before['tasks'].items() if cap in gov.ancestors(before,v['node'])};cycles={k:v for k,v in before['cycles'].items() if v['task'] in peers}
classification={};evidence={}
for k,v in cycles.items():
 n=v['cycle'];selected=v['task']==T and 341<=n<=350
 classification[k]=['leader-grasp-anatomy'] if selected else []
 p=R/f'results/nihang429-leader/c{n}-brief.json'
 evidence[k]=dict(binding=bind(p if p.exists() and n>=331 else D/'governance-before.json'),reason=(
  'Current Director431..433bilateral anatomical correspondence, wrist support and grasp-unit tests, including all planning/technical failures.' if selected else
  'Retained earlier domain/staging investment; frozen for current anatomical-grasp unit. All charges/failures stay canonical; no assertion that historical hand effort was zero.'))
assignment=dict(task=T,governance_digest=pk.digest(before),old_features=task['features'],features=['leader-grasp-anatomy'],historical_floor={'leader-grasp-anatomy':0},
 cycle_features=classification,cycle_evidence=evidence,unknowns=['Project-wide and pre341hand-effort census remains incomplete. Ten known current-unit cycles are a measured lower bound, not total historical hand effort. Zero floor refers only to unreserved current-unit cycles before its first evidenced admission, not zero project investment.'],
 protected_domains=['All original horse/rear80/tail430/camera425/music','Original broad feature history/proofs/retirements','Original cycle/ancestor allocations and expired434exception'],
 scope_reason='Current independently reviewable bilateral grasp anatomy unit first explicitly admitted341 after Director431false-grip rejection. Earlier horse/tail/camera and leader plant/hoist staging remain archived under original scope and cannot reset or pass this grasp.',
 conservation=dict(original_limit=355,remaining_allocation=task['remaining_allocation'],cycles_digest=pk.digest(before['cycles']),proofs_digest=pk.digest(before['proofs']),retirements_digest=pk.digest(before['retirements'])))
a=dict(decision='approve_feature_scope_reconciliation',assignment=assignment,human_source=bind(D/'DIRECTOR.md'))
(D/'SCOPE_APPROVAL.json').write_text(json.dumps(a,indent=2))
first=gov.task_progress(before,T)
C.governance(T,'feature_scope438',dict(authority=bind(D/'SCOPE_APPROVAL.json'),assignment=assignment),'director438-feature-scope-reconciliation')
with C.connect() as con:after=gov.snapshot(con,full=True)
second=gov.task_progress(after,T)
for field in ['cycles','proofs','retirements','exceptions']:assert before[field]==after[field],field
for field in ['spent','remaining','ancestor_spent']:assert first[field]==second[field],field
assert second['remaining']==5 and second['feature_age']=={'leader-grasp-anatomy':10}
(D/'SCOPE_RECONCILIATION.json').write_text(json.dumps(dict(before=first,after=second,original_records_conserved=True,original_limit=355,backup=bind(backup),no_new_artistic_proof=True,unknowns=assignment['unknowns']),indent=2))
(D/'SCOPE_RECONCILIATION.md').write_text('''#438 scope reconciliation — measured current unit, conserved history

All86canonical reservations remain charged, with261baseline historical slots and all earlier original counter history retained. Current leader family20of25slots331..350; five remain351..355. All cycle payloads, valid/invalid proofs, explicit retirement records and exceptions are byte-digest equal before/after.434exact exception remains historical and expired. Backup is a consistent local SQLite copy, not remote protection.

Old broad continuous-forequarter-form age136is archived, not rewritten into136hand failures. Current leader-grasp-anatomy projection includes every current-unit341..350cycle, including planning errors and technical failures: measured age10.331..340plant/hoist/body/staging and all earlier domains stay in original records and total investment. The projection cannot promote346support into whole-grasp acceptance. Actual project/pre341hand effort is incomplete and remains unknown; the current-unit ten is a known lower bound, not a complete all-history hand census or a claim of zero earlier effort.

This is a source/reasoned applicability judgment authorized by Director438adoption, not an automated discovery of semantic truth. Exact per-cycle evidence, original broad history and conservation tests are retained. Current10cycle investment review is now due and must be applied internally before further construction. No new native allowance, inherited horse reopening or artistic acceptance follows.
''')
print('Conserved all effort/proofs/retirements/exceptions. Current grasp-unit age10, existing remaining5; internal investment review due.')
