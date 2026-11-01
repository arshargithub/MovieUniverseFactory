"""Scoped manual-AV handoff after actual chronological frame inspection."""
raise SystemExit("OBSOLETE_UNEXECUTED_PROPOSAL:374confirmed collision and invalidated371pose proof. Use actual375evidence/closure only.")
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume';O=D/'preview373';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==373 and s['max_corrections']==375;B=Bridge(C);runs=B.runs(s);bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
inspection=json.loads((O/'FRAME_REVIEW454.json').read_text());assert inspection['inspected_frames']==list(range(294,368)) and not inspection['open_visible_defects']
for p in inspection['evidence']:assert pk.file_hash(R/p['path'])==p['sha256']
source=pk.read_json(R,'.runtime/factory-native/leader454-c371-transfer-transfer454/snapshot.json')
for step,r in runs.items():
 assert r['status']=='RETURNED';assert pk.read_json(R,r['artifacts']['snapshot']['path'])==source;assert not pk.read_json(R,r['artifacts']['scripts']['path']).get('known_source_defects')
 if step in {'preview_source454r2','preview454r2_probe'}:B.qualified(r);continue
 note='Actual373read-only preview frames inspected in chronological contact sheets after source333probe. Selected333snapshot equals qualified371source; no artist edits. Actual image coverage supports current grasp/arm/contact only, not direct AV or whole-leader acceptance.'
 v=dict(verdict='PASS',observation=note,comparison='Actual bound native frames versus371source/phase controls and370static hand, unchanged333source snapshot; inspection record binds every294..367frame.',open_defects=[],evidence={**r['artifacts'],'inspection':bind(O/'FRAME_REVIEW454.json')},run_digest=pk.digest(r),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Read-only frame/source evidence; no new artist pose/continuous proof credit.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']});B.record_review(T,step,v);(O/(step+'-review.json')).write_text(json.dumps(v,indent=2)+'\n')
encoding=json.loads((O/'encoding454.json').read_text());index=json.loads((O/'native-frame-index454.json').read_text());assert len(index['frames'])==74 and index['fps']==24
queue=dict(status='AWAITING_DIRECTOR_AV',owner='director',scope='Corrected right rein hand/support at actual rear speed,294..367in a silent diagnostic contact camera; not a proposed film shot, whole leader or final sequence.',candidate=dict(clip=encoding['candidate'],native=bind(R/'.runtime/factory-native/leader454-c371-transfer-transfer454/scene.blend'),manifest=bind(O/'native-frame-index454.json')),agent_checks=dict(static_supported_form='PASS scoped370',sampled_moving_form='PASS scoped371',every_preview_frame='PASS actual source/timed-image inspection',selected_source333='PASS exact snapshot',encoding='PASS74nativeframes24fpsH264full decode',fullspeed_AV='NOT_RUN Director313pending'),pending_human_judgments=['Does the right rein clasp and its supported arm remain believable at the original action speed?'],open_visible_defects=[],optional_polish=[dict(item='Angular distal rein geometry in diagnostic closeups',disposition='No additional shape/simulation finish claimed. Existing425framing hides/reduces it; reopen if closer film coverage or visible nonphysical rein motion breaks the shot.',evidence=bind(D/'transfer371/POSE_REVIEW.md'))],outside_scope_known_unresolved=['Raised left spear elbow approximately90degrees','Remaining whole-leader appearance/performance/flag finish','Crowd and principal Sikh'],technical_limits=['Six-pose evaluated vertex/ray clearance is not continuous triangle collision certification','320square4samplediagnostic review profile is not a release master','Strict307delivery/replay remains unchanged;313manual queue is not strict deliver or production approval'],production_approved=False,original_max_corrections=375)
(D/'AV_QUEUE.json').write_text(json.dumps(queue,indent=2)+'\n')
note='Read-only373preview completed with correct333selection/membership and successful first two-frame probe. All74native294..367frames inspected and encoded at24fps; qualified371native unchanged. Source/timed-frame only; Director AVpending.372selected-state failure is preserved/charged, not a startup retry or artistic failure.'
with C.connect() as con:retro=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='PASS' if q['id'] in {'preservation','rein_transfer454'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='PASS',observation=note)];covered={x['requirement'] for x in obs}
for item in retro['interventions'].values():
 if item['plan']==pk.digest(s['brief']) and 'result' not in item and item['key'] not in covered:obs.append(dict(requirement=item['key'],status='NOT_TESTED',observation=note));covered.add(item['key'])
eid='rein454-c373-preview-outcome';evidence=dict(inspection=bind(O/'FRAME_REVIEW454.json'),encoding=bind(O/'encoding454.json'),queue=bind(D/'AV_QUEUE.json'));batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='rein454-c373-readonly-preview',observations=obs,evidence=evidence))];lookup={x['requirement']:x['status'] for x in obs}
for ident,item in retro['interventions'].items():
 if item['plan']!=pk.digest(s['brief']) or 'result' in item:continue
 batch.append(dict(id=eid+'-'+item['key'],action='evaluate',data=dict(key=item['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if lookup.get(item['key'])=='PASS' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS','rein454-c373-readonly-complete')
progress=C.governance_status(T);(D/'ACCOUNTING.json').write_text(json.dumps(dict(task=T,start_spent=101,spent_now=progress['spent'],charged_this_continuation=progress['spent']-101,canonical_remaining=progress['remaining'],numbered_remaining=list(range(374,376)),original_max_corrections=375,technical_startup_recoveries=dict(approved_additional=2,used_additional=1,current_count=s['technical_recoveries'],unused_scope='Unused approval remains bound to original367recipes/cycle; no general retry grant.'),native_jobs='See native-job-accounting454.json; includes all actual successful/failed454jobs.',historical_gap='Original unreserved/historical accounting difference retained, no refunds or invented numbered slot.',provider_calls=0,new_spending_authorized=0,token_usage=None,exact_net_work_time=None),indent=2)+'\n')
packet=pk.task_packet(R,pk.read_json(R,s['brief']['knowledge_task']));assert packet['dispatch_ready'];(D/'knowledge-packet.json').write_text(json.dumps(packet,indent=2)+'\n');application={}
for line in (D/'KNOWLEDGE_APPLICATION.md').read_text().splitlines():
 if line.startswith('| '):
  cols=[x.strip() for x in line.split('|')];application[cols[1]]=cols[2]
checks=[]
for o in packet['obligations']:
 assert o['id'] in application;checks.append(dict(id=o['id'],kind=o['check_kind'],status='PASS',action_taken=application[o['id']],observation='Applied within exact current right-contact unit. Bound actual source/form/pose/frame evidence; unchanged/deferred domains are not artistically passed and direct AV remains pending.',evidence=[bind(D/'KNOWLEDGE_APPLICATION.md'),bind(D/'transfer371/POSE_REVIEW.md'),bind(O/'FRAME_REVIEW454.json'),bind(D/'AV_QUEUE.json'),bind(D/'FORWARD_LEARNINGS.md')]))
review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Isolated fist may conceal hand/horse penetration.',observation='369confirmed62.32mmdeep overlap;370supported form and371transfer eliminate deep-inside points in six checked poses. Actual multiview and phase images supplement bounded query.',response='Preserve local fist, solve arm support, then source-consuming transfer; no horse/left-grip changes.',result='resolved'),dict(prediction='Dense preview may fail source persistence if selected clock differs.',observation='372incorrect252selection failed;373selects/includes333, first probe and all later snapshots match source. Failed372retained.',response='Apply documented440/365source-clock rule prospectively; no replay/reset/relaxed guard.',result='resolved'),dict(prediction='Good phase frames may fail at speed.',observation='Every admitted preview image is inspected; direct fullspeed motion remains Director-pending, not inferred from those images.',response='Exact74-frame24fpsmanual313queue, no synthetic in-betweens or self-passed AV.',result='not_observed')],adjacent_regressions='No current frame-visible hand/support/cuff/horse-interface failure observed under declared controls. Original left grip/horse/tail/camera/Pashtun preserved; left elbow and whole leader/crowd remain open. Angular close rein geometry is optional at intended framing, not a newly qualified dynamic solver.',stopping_reason='Current supported right-grasp source and moving-pose targets reached; scoped actual-speed Director review is the planned material gate. Do not spend unused375slots on repeated cosmetic fist variants.')
(D/'knowledge-review.json').write_text(json.dumps(review,indent=2)+'\n');gate=pk.check_review(R,packet,review);(D/'knowledge-gate.json').write_text(json.dumps(gate,indent=2)+'\n');assert gate['ready_for_review'],gate
report='''#454 supported rein-hand result

The native right fist now closes inward with an opposed thumb and supported
wrist/cuff. The real hand/horse penetration found at the rear peak was removed
by moving its arm support while preserving local hand form. Accepted left spear
grip, horse/rearing, tail, camera and Pashtun/audio masters remain fixed.

370retains the complete static source form;371retains sampled moving-grasp pose
proof.373provides a silent74-frame24fpsdiagnostic contact clip across the rear,
with every native frame inspected and current425whole-shot phase images for
context. It is not a new film camera or a finished whole leader/sequence.
Full-speed grasp credibility remains for Director313judgment in AV_QUEUE.json.

One of the two explicitly approved extra367startup recoveries was used. The
later372preview failure was an avoidable selected-source-frame mistake, not a
startup/geometry failure. It is retained and charged;373uses the earlier
documented333selection/membership rule and a two-frame probe before dense work.
Source/hand/horse and original numerical thresholds were not relaxed. See
ACCOUNTING.json and native-job-accounting454.json for exact bounded counts and
timing limits.83focused tests pass; engineering token totals and exact net time
are unknown. No new provider calls, spending, installation, model escalation,
upload, Git push or S3backup occurred. Implementation commit is c3a30103.

Next package: supported approximately90-degree raised spear elbow with the whole
hand/shaft/cuff interface, preserving the right grasp and accepted horse. A pole
trajectory change requires flag-pin/cache revalidation. NEXT_WORK_PACKAGE.json
states the causal constraint, early proof, frozen domains and exit criteria.
Whole leader appearance/flag and crowd remain separate. Use original375authority
only; no new grant or retirement exception follows from this result.

Actual progress: hand-progress454.jpg, supported-source and phase reviews,
preview373/contact-motion454.mp4 and transfer371/phase-grid371.jpg. All failures
and source masters remain. FORWARD_LEARNINGS.md records technical and process
findings, including the failure to apply the already documented preview rule.
These are scoped observations, not a claim of universal critic accuracy,
economic qualification or future token savings. Current work is local-only.
'''
(D/'README.md').write_text(report);receipt=C.handoff438(T,'director_review',dict(queue=bind(D/'AV_QUEUE.json'),report=bind(D/'README.md'),knowledge=bind(D/'knowledge-gate.json'),accounting=bind(D/'ACCOUNTING.json')),'rein454-right-contact-director-handoff');(D/'HANDOFF.json').write_text(json.dumps(receipt,indent=2)+'\n');print('Scoped right-grasp handoff ready; fullspeed Director AVpending, no whole-leader production pass.')
