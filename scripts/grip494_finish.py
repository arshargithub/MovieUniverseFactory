"""Preserve progress and withheld review honestly; request only Director visual judgment."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip494-native';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
with scope():
 s=C.state(T);assert s['cycle']==460
 B=Bridge(C);runs=B.runs(s)
 assert all(r['status']=='RETURNED' and B.review(r['id'])['verdict']=='PASS' for r in runs.values())
 source='.runtime/factory-native/grip494-c459-gripTarget/'
 saved='.runtime/factory-native/grip494-c460-sourceSave/'
 assert pk.read_json(R,source+'snapshot.json')==pk.read_json(R,saved+'snapshot.json')
 fit=pk.read_json(R,source+'power482.json')
 assert all(fit['quality'][k]<=v for k,v in fit['quality_thresholds'].items())
 assert all(x['value']<=x['threshold'] for x in fit['guard'].values())
 response=pk.read_json(R,'results/grip494-native/c460/critic/response.json')
 assert all(x['status']=='PASS' for x in response['result']['cells'])
 note='459thumb cap is visible progress over455/458protruding-thumb failures.460no-edit save has identical snapshot and clearer elevated thumb view. Fresh Astra call2 judged enclosure/thumb/wrist PASS, but observe rejected UNSEEN_CANNOT_PASS because intended context readiness is partial. Do not alter that response, relax the guard, spend a third call or claim a qualified receipt. Candidate awaits a Director visual decision; no motion/drop/hoist acceptance.'
 ev=dict(native=bind(saved+'scene.blend'),guards=bind(source+'power482.json'),snapshot=bind(saved+'snapshot.json'),critic=bind('results/grip494-native/c460/critic/response.json'),gallery=bind('results/grip494-native/review/manifest.json'))
 write('FINAL_STATE.json',dict(task=T,cycle=460,status='DIRECTOR_VISUAL_DECISION_REQUESTED',native_preservation=True,contact_checks=True,automated_review_accepted=False,automated_review_blocker='REVIEW485_UNSEEN_CANNOT_PASS',director_approved=False,production_approved=False,logical_slots_used=7,logical_slots_remaining=3,critic_calls_used=2,critic_calls_remaining=0,observation=note,evidence=ev))
 ev['assessment']=bind('results/grip494-native/FINAL_STATE.json')
 with C.connect() as con:z=rt.snapshot(con,T)
 pending={k:v for k,v in z['gates'].items() if v['status']=='TESTING' and v['plan']==pk.digest(s['brief'])}
 eid='grip494-c460-pending-director'
 if pending:
  C.retrospective(T,'outcome',dict(role='production',attempt='460:'+s['fingerprint'],observations=[dict(requirement=k,status='NOT_TESTED',observation=note) for k in pending],evidence=ev),eid)
  for k,v in pending.items():C.retrospective(T,'evaluate',dict(key=k,evaluation=dict(admission_event=v['admitted_event'],outcome_event=eid,result='inconclusive',observation=note,evidence=ev)),eid+'-'+k)
 # Immutable database reviews remain authoritative. Old generated sidecar paths
 # were reused by template scripts; export exact per-run records without erasing them.
 with C.connect() as con:
  rows=con.execute('SELECT n.id,n.cycle,r.record FROM native_runs n JOIN native_reviews r ON n.id=r.run WHERE n.task=? AND n.cycle BETWEEN 454 AND 460 ORDER BY n.cycle,n.id',(T,)).fetchall()
 write('CANONICAL_TRANSPORT_EXPORT.json',dict(note='Per-run immutable DB receipts. Some generated scripts wrote convenience copies into c455; those convenience paths are not historical authority.',records=[dict(run=i,cycle=c,review=json.loads(v)) for i,c,v in rows]))
 packet=pk.task_packet(R,pk.read_json(R,s['brief']['knowledge_task']))
 observations={
  'authority':'494Astra default and490ten corrections preserved. Both authorized critic calls used; no new spend, media beyond491scope, or additional inference.',
  'strategy':'Native thumb-rest control, contact correction and positive thumb-cap target tested separately; actual457/458failures retained.',
  'visual_gate':'BLOCKED: second critic all-cellPASS cannot produce receipt because intended view is partial. No qualified artistic or production pass claimed.',
  'anticipation':'Protruding thumb escaped contact metrics but was rejected in actual images; occluding cloth was identified and camera-only evidence repaired.',
  'reuse_envelope':'459pose retained exactly in460snapshot. No qualified motion, other-hand, horse or whole-leader reuse claimed.'}
 review=dict(packet_digest=packet['packet_digest'],checks=[dict(id=x['id'],kind=x['check_kind'],status='NOT_RUN' if x['id']=='visual_gate' else 'PASS',action_taken='Preserve exact bounded work and withhold unsupported promotion.',observation=observations.get(x['id'],'Applied within static thumb-only scope; accepted motion/horse/tail/camera protected, source-bound evidence and remaining limitations retained.'),evidence=list(ev.values())) for x in packet['obligations']],hypotheses=[dict(prediction='Contact metrics could pass an unnatural thumb.',observation='457/458visible failure retained;459positive target changed the actual silhouette.',response='Used revealing views and frozen controls.',result='resolved'),dict(prediction='A model PASS could exceed visibility evidence.',observation='460all-cellPASS blocked because intended context is partial.',response='Keep boundary closed; ask Director to judge actual static candidate without automatic promotion.',result='resolved')],adjacent_regressions='459source guards pass;460snapshot identical. No moving contact or dropped/raised spear inference.',stopping_reason='No fresh critic calls remain; Director owns acceptance of the actual static grip. Three construction slots retained, not consumed to repair a review-format problem.')
 write('knowledge-review.json',review);write('knowledge-gate.json',pk.check_review(R,packet,review))
 card=dict(owner='director',consequence='Decide whether this exact static grip is visually acceptable before committing it to drop and hoist motion. No automatic production qualification; future motion tests remain required.',alternatives=[dict(id='accept_static',description='Accept the visible canonical grip; next work tests its preservation during the initial side drop.'),dict(id='reject_static',description='Identify the visible objection and use remaining authorized construction scope to address it.')],recommendation='Judge this concrete improved grip now. Do not spend a third model review merely to reconcile its wider-view readiness label.',evidence=ev,automatic_review_blocked=True)
 write('DIRECTOR_DECISION.json',card)
 handoff=C.handoff438(T,'material_decision',dict(decision=bind('results/grip494-native/DIRECTOR_DECISION.json'),state=ev['assessment'],knowledge=bind('results/grip494-native/knowledge-gate.json')),'grip494-static-visual-decision')
 write('HANDOFF.json',handoff)
 print(json.dumps(dict(handoff=handoff,remaining_slots=3,automatic_acceptance=False)))
