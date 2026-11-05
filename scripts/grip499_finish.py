"""Evidence-backed local-method stop; preserve four unused logical slots."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip499-index-form';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
with scope():
 s=C.state(T);assert s['cycle']==484;g=C.governance_status(T)
 ev={f'cycle{n}':bind(f'results/grip499-index-form/C{n}_REVIEW.json') for n in range(480,485)}
 ev.update(authority=bind('results/grip499-index-form/DIRECTOR499.md'),gallery=bind('results/grip499-index-form/GALLERY.json'),tests=bind('.runtime/context-hygiene/runs/grip499-c484-tests-ok/stdout.log'),learnings=bind('results/grip499-index-form/LEARNINGS.md'),protected=bind('results/grip499-index-form/C482_PROTECTED_CHECK.json'))
 rows=[]
 for n in range(480,485):
  x=pk.read_json(R,f'.runtime/factory-native/grip499-c{n}-gripTarget/power482.json');q=x['quality'];rows.append(dict(cycle=n,artistic_acceptance=False,shaft_penetration_mm=q['shaft_penetration']*1000,thumb_pad_gap_mm=q['thumb_distal_pad_gap']*1000,numeric_contact_pass=all(q[k]<=v for k,v in x['quality_thresholds'].items())))
 note='Six of ten logical slots used479..484: one source repair and five native trials.482retained modest static index progress; full grip not ready.480/481/484contact failure;483negligible visible change. Stop local index-angle tuning now; four slots485..488remain unused, not spent/refunded/renewed. No broader optimizer or downstream motion. No calls/spend/upload/model change.'
 nxt='Changed-method assignment required before broader hand/shaft trial: one reference-led static whole-grip pose with thumb, finger group and pole placement considered together; preserve wrist/arm and accepted motion. Use remaining four slots if assigned, no new cycles. Earliest proof is matched six-view credible enclosure plus actual contact/protection. No automatic broad optimizer, drop or hoist.'
 write('FINAL_STATE.json',dict(task=T,cycle=484,status='METHOD_STOP_PARTIAL_PROGRESS',approved_cycles=[479,488],cycles_used=6,native_trials=5,continuation_repairs=1,logical_remaining=4,unused_cycles=[485,486,487,488],governance_remaining=g['remaining'],historical_counter_ceiling=s['max_corrections'],slack_is_not_authority=True,retained_render_cycle=482,artistic_acceptance=False,motion_acceptance=False,observation=note,trials=rows,evidence=ev,next_package=nxt))
 ev['assessment']=bind('results/grip499-index-form/FINAL_STATE.json');packet=pk.task_packet(R,pk.read_json(R,s['brief']['knowledge_task']))
 process={'authority':note,'strategy':'Causal controls and scope reassessment recorded; stop distal-only after480/481, stop fixed-interface angle tuning after483/484.','stopping':note,'versioning':'Accepted source masters preserved; separate derivatives and rejected evidence retained.','economics':'No provider calls, uploads or spend; operating ledger records actual local jobs, tokens unknown.','rights':'No new asset or provider trial; original source and reference roles retained.','current_state':note,'sikh_scope':'Static spear grip only; no crowd, face, horse, environment or motion construction.'}
 checks=[]
 for o in packet['obligations']:
  ident=o['id'];status='PASS' if ident in process else ('FAIL' if ident in {'visual_gate','anatomy','au_contact'} else 'NOT_RUN')
  obs=process.get(ident,'Full grip form remains unqualified; technical contact passes for482but not final484. No production or moving acceptance.' if status=='FAIL' else 'Not newly qualified in this static method-stop handoff; no wider-scope PASS inferred.')
  checks.append(dict(id=ident,kind=o['check_kind'],status=status,action_taken='Scope-specific evidence disposition; failed production gate retained.',observation=obs,evidence=list(ev.values())))
 review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Index local articulation can remove the visible hook while exact478thumb/shaft stay fixed.',observation='482modest improvement; further local variants ineffective or collide.',response='Stop local tuning; retain partial candidate and unused slots.',result='unresolved')],adjacent_regressions='Actual480/481/484skin penetration rejected.482thumb/other finger paths and shaft centre unchanged; accepted masters preserved. No moving claim.',stopping_reason=note)
 write('knowledge-review.json',review);write('knowledge-gate.json',pk.check_review(R,packet,review));write('HANDOFF.json',C.handoff438(T,'method_stop',dict(state=ev['assessment'],gallery=ev['gallery'],failure=ev['cycle484']),'grip499-local-method-stop'))
 print(json.dumps(dict(cycle=484,retained=482,unused=4,artistic_acceptance=False)))
