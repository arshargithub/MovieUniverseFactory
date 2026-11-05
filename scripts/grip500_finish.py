"""Close a failed bounded method without promotion or allowance renewal."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip500-whole-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
with scope():
 s=C.state(T);assert s['cycle']==493;g=C.governance_status(T);ns=[486,487,488,489,490,492,493]
 ev={f'cycle{n}':bind(f'results/grip500-whole-grip/C{n}_REVIEW.json') for n in ns}
 ev.update(authority=bind('results/grip500-whole-grip/DIRECTOR500.md'),gallery=bind('results/grip500-whole-grip/GALLERY.json'),display=bind('results/grip500-whole-grip/GALLERY_VERIFIED.json'),tests=bind('.runtime/context-hygiene/runs/grip500-final-tests/stdout.log'),learnings=bind('results/grip500-whole-grip/LEARNINGS.md'),protected=bind('results/grip500-whole-grip/PROTECTED_MASTERS.json'),next=bind('results/grip500-whole-grip/NEXT_PACKAGE.md'))
 rows=[]
 for n in ns:
  x=pk.read_json(R,f'.runtime/factory-native/grip500-c{n}-gripTarget/power482.json');q=x['quality'];rows.append(dict(cycle=n,artistic_acceptance=False,shaft_penetration_mm=q['shaft_penetration']*1000,palm_gap_mm=q['palm_contact_gap']*1000,enclosure_deficit_mm=q['enclosure_deficit']*1000,thumb_pad_gap_mm=q['thumb_distal_pad_gap']*1000,numeric_contact_pass=all(q[k]<=v for k,v in x['quality_thresholds'].items())))
 note='Nine of ten500slots used485..493:485source recovery,491planning repair, seven native trials. No better usable whole grip retained.482remains prior unqualified control. Preset fist seating and one-way first-contact closure both stopped;493reduces collisions but fails wrap/palm gap and actual images.494remains unused, no new authority or silent refund. No provider calls/spend/upload/motion integration.'
 write('FINAL_STATE.json',dict(task=T,cycle=493,status='METHOD_STOP_NO_NEW_USABLE_PROGRESS',approved_cycles=[485,494],cycles_used=9,native_trials=7,continuation_repairs=2,logical_remaining=1,unused_cycles=[494],governance_remaining=g['remaining'],historical_counter_ceiling=s['max_corrections'],slack_is_not_authority=True,retained_render_cycle=482,new_candidate_retained=False,artistic_acceptance=False,motion_acceptance=False,observation=note,trials=rows,evidence=ev,next_package=ev['next']))
 ev['assessment']=bind('results/grip500-whole-grip/FINAL_STATE.json');packet=pk.task_packet(R,pk.read_json(R,s['brief']['knowledge_task']))
 process={'authority':note,'strategy':'Source-bound discriminating trials, geometric audit, scope reassessment and method stop retained. New corrective method remains proposal.','stopping':note,'versioning':'Accepted native masters verified unchanged; failed derivatives and prior482control preserved.','economics':'No provider calls, uploads or spend; actual local jobs ledger, neteffort/tokens UNKNOWN.','rights':'No new asset or provider trial.','current_state':note,'sikh_scope':'Static spear grip only; no crowd, face, horse, environment or motion construction.'}
 checks=[]
 for o in packet['obligations']:
  ident=o['id'];status='PASS' if ident in process else ('FAIL' if ident in {'visual_gate','anatomy','au_contact'} else 'NOT_RUN')
  obs=process.get(ident,'Current full grip visibly fails and remains unqualified.' if status=='FAIL' else 'Outside newly qualified scope; no wider-scope PASS inferred.')
  checks.append(dict(id=ident,kind=o['check_kind'],status=status,action_taken='Evidence-backed method-stop disposition; production failure retained.',observation=obs,evidence=list(ev.values())))
 review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Whole static hand/pole pose can be recovered using preset-fist seating or first-contact closure.',observation='Seven actual trials yielded no superior usable whole grip;493contact improved but form and palm contact fail.',response='Stop both implemented methods; preserve482and one unused slot. Changed form/weight diagnosis proposed.',result='unresolved')],adjacent_regressions='Rejected derivative collisions, open wrap and palm gap. Original source and accepted motion files verified unchanged. No moving claim.',stopping_reason=note)
 write('knowledge-review.json',review);write('knowledge-gate.json',pk.check_review(R,packet,review));write('HANDOFF.json',C.handoff438(T,'method_stop',dict(state=ev['assessment'],gallery=ev['gallery'],failure=ev['cycle493']),'grip500-method-stop'))
 print(json.dumps(dict(cycle=493,retained=482,new_progress=False,unused=1,artistic_acceptance=False)))
