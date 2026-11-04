"""Record actual490screen, preserving native state and the frozen pre-call packet."""
import json
from datetime import datetime, timezone
from pathlib import Path
from movie_factory import production_knowledge as pk, production_workflow as wf, output_review485 as review
from movie_factory.experiment_ledger import Ledger

R=Path.cwd(); D=R/'results/grip490-reference-led'
def write(p,value):
    p.write_text(json.dumps(value,indent=2)+'\n')
def bind(p):
    return dict(path=p,sha256=pk.file_hash(R/p))
response=json.loads((D/'screen-response.json').read_text())
oracle=json.loads((D/'screen-oracle.json').read_text())
cases={x['id']:x for x in response['result']['cases']}
assert set(cases)==set(oracle)
rows=[dict(id=k,source_case=v['source_case'],expected=v['expected'],actual=cases[k]['verdict'],matches=v['expected']==cases[k]['verdict']) for k,v in oracle.items()]
assert cases['Q73']['verdict']=='PASS' and oracle['Q73']['expected']=='FAIL'
C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
with C.connect() as con:
    state=C._state(con,'sikh335-supporting-appearance')
    events=[e for e in review.events(con) if 'review490' in str(e)]
assert (state['cycle'],state['max_corrections'])==(453,455)
assert sum(e['kind']=='call_reserved' for e in events)==1
assert sum(e['kind']=='call_closed' for e in events)==1
write(D/'assessment.json',dict(rows=rows,critical_false_pass=True,reviewer_qualified=False,usage=response['runtime'].get('usage'),response=bind('results/grip490-reference-led/screen-response.json'),oracle=bind('results/grip490-reference-led/screen-oracle.json'),limits='Known-negative regressions and two new positive anatomy controls; not a general accuracy estimate or production acceptance.'))
write(D/'call-events.json',events)
old=next(x['criterion'] for x in state['brief']['requirements'] if x['id']=='grasp_form475')
new='A natural enclosing spear grip with four fingers curling from their native knuckles, a naturally flexed/opposed thumb above the finger stack, distinct thumb/index forms and a rounded web. No erect thumb, backwards curl, crushed digits, flattened hooks or abrupt triangular web. Preserve supported wrist and cuff. Canonical276revealing opposing views first;303/333and moving contact remain downstream unqualified checks.'
write(D/'requirement-amendment.json',dict(status='PREPARED_NOT_APPLIED',task=state['task'],inherited_cycle=453,criterion_id='grasp_form475',old=old,new=new,authority=bind('results/spear478-micro/AUTHORITY.md'),continuation=bind('results/grip490-reference-led/DIRECTOR490.md')))
write(D/'local-checks.json',dict(current_cycle=453,current_ceiling=455,new_grip_cycles_used=0,additional_cycles_authorized=10,additional_cycles_applied=0,external_calls=1,native_changes=0,requirement_patch='PREPARED_NOT_APPLIED',native_engine_migration='NOT_APPLIED',artistic_acceptance=False))

# New post-call packet, not a rewrite of the pre-call evidence.
kt=json.loads((D/'knowledge-task.json').read_text())
kt['id']='grip490-postscreen'; kt['phase']='execution'
kt['execution_authority']=dict(source='results/grip490-reference-led/DIRECTOR491.md',scope='Exact completed490diagnostic and relevant-media transfer policy; no automatic Astra or native acceptance.')
for p in ['AGENTS.md','scripts/review490_screen.py','results/grip490-reference-led/DIRECTOR491.md','results/grip490-reference-led/SCREEN_RESULT.md','results/grip490-reference-led/assessment.json']:
    kt['inputs'][p]=pk.file_hash(R/p)
kt['open_decisions']=['Narrow Astra diagnostic escalation pending; no native acceptance profile qualified.']
write(D/'knowledge-task-postscreen.json',kt)
packet=pk.task_packet(R,kt);write(D/'knowledge-packet-postscreen.json',packet)
observations={
 'reuse_envelope':'Reused exact existing references and tool-free runtime. No donor or qualified production reuse.',
 'authority':'491approved this transfer; one490call completed. Narrow Astra escalation requested separately under360; no further call.',
 'strategy':'Diagnostic before more grip construction failed on the production defect. Preserve result rather than tune familiar controls.',
 'visual_gate':'Current rejectedC17again receivedPASS. No reliable scoped acceptance profile; no new grip candidate.',
 'anticipation':'Predicted false pass persisted despite positive references. Hidden-view control was correctly withheld.',
 'stopping':'Native453/max455 and historical stop intact; ten additional cycles unused. Escalation is a Director-owned model decision.',
 'versioning':'Original487/489labels, frozen490prompt/oracle and raw response preserved; no assets overwritten.',
 'economics':'One separate call used20711tokens; no native render/new spending. Main-chat usage unknown.',
 'retrieval':'Fresh post-call packet reconciles490/491authority with485review limitations and478thumb clarification; native grounding remains separate.',
 'current_state':'Grip remains rejected; both new anatomy positives accepted by runtime only for visible local shape. No motion/release pass.',
 'au_reuse':'Exact source/media hashes and tested scope retained. Local records are not remote backup.',
 'au_review':'Three Sol screens now miss current rejected grip. Four other matches in490do not compensate for the severe false pass.'}
evidence=[bind('results/grip490-reference-led/SCREEN_RESULT.md'),bind('results/grip490-reference-led/assessment.json'),bind('results/grip490-reference-led/local-checks.json')]
checks=[dict(id=x['id'],kind=x['check_kind'],status='FAIL' if x['id'] in {'visual_gate','au_review'} else 'PASS',action_taken='Review bounded diagnostic, retaining all limitations and the native stop.',observation=observations[x['id']],evidence=evidence) for x in packet['obligations']]
rv=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Sol may again pass current malformed grip.',observation='Q73PASScontradicts retainedFAIL.',response='Do not qualify it; seek bounded model escalation.',result='unresolved')],adjacent_regressions='No native edits or accepted-media changes.',stopping_reason='Await model-escalation decision; no native acceptance or completed grip deliverable.')
write(D/'knowledge-review.json',rv);gate=pk.check_review(R,packet,rv);assert not gate['ready_for_review'];write(D/'knowledge-gate.json',gate)

p=R/'docs/planning/RELEASE_01_STATUS.json';status=json.loads(p.read_text())
status.update(substantive_exchange_count=491,current_process='490Sol diagnostic failed current-grip discrimination;491standing relevant-media transfer authority adopted.',current_next_action='One narrow Astra High diagnostic proposed; explicit model approval pending.490ten additional grip cycles authorized but unused/unapplied. Native453/max455 and historical stop retained. Exact485known false passes,486result and489anatomy labels preserved. See results/grip490-reference-led/SCREEN_RESULT.md. No production approval; AWS/S3parked.')
status['review490']=dict(status='DIAGNOSTIC_FAILED_WAITING_MODEL_DECISION',report='results/grip490-reference-led/SCREEN_RESULT.md',assessment='results/grip490-reference-led/assessment.json',calls=1,actual_model='gpt-6.1-sol',actual_effort='high',reviewer_qualified=False,new_native_cycles=0,authorized_additional_cycles=10,transfer_authority='results/grip490-reference-led/DIRECTOR491.md')
write(p,status)
p=R/'docs/engineering-intelligence/events.json';ei=json.loads(p.read_text());eid='director490-sol-anatomy-screen'
if not any(x['event_id']==eid for x in ei['events']):
    ei['events'].append(dict(event_id=eid,event_type='engineering_outcome',recorded_date='2026-11-04',reported_model='gpt-6.1-sol',reported_reasoning_effort='high',runtime_verified=True,scope='One tool-free frozen five-image reviewer diagnostic; no native construction.',outcome='False pass on current rejectedC17; both positives accepted, old negative rejected and occluded withheld. Unqualified.',usage_tokens=20711,evidence=['results/grip490-reference-led/screen-response.json','results/grip490-reference-led/assessment.json']))
    write(p,ei)
L=Ledger(R/'.runtime/experiment-ops.sqlite3'); now=datetime.now(timezone.utc).isoformat(); base=dict(experiment_id='GRIP-490',episode_id='reference-led',utc=now,phase='awaiting-model-decision',task_id='sikh335-supporting-appearance'); ids={e['event_id'] for e in L.events()}
if 'grip490-usage' not in ids:L.append(dict(base,event_id='grip490-usage',event_type='usage_observed',tokens=20711,evidence_ref='results/grip490-reference-led/screen-response.json',reason='Exact separate-call total; main-chat unknown.'))
if 'grip490-work-end' not in ids:L.append(dict(base,event_id='grip490-work-end',event_type='work_ended',activity_id='grip490-active',reason='Diagnostic failed; awaiting narrow model escalation.'))
if 'grip490-model-wait' not in ids:L.append(dict(base,event_id='grip490-model-wait',event_type='wait_started',wait_id='grip490-model-decision',reason='director_response'))
write(D/'operating-events.json',[e for e in L.events() if e['experiment_id']=='GRIP-490'])
print(json.dumps(dict(recorded=True,calls=1,critical_false_pass=True,native_cycles=0,knowledge_ready=gate['ready_for_review'])))
