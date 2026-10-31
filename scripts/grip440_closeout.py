"""Close scoped evidence work and queue exact grip-only Director playback."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
from movie_factory.experiment_ledger import Ledger
from movie_factory.telemetry import utc_now
R=Path.cwd();D=R/'results/nihang440-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==365;B=Bridge(C);runs=B.runs(s)
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
for run in runs.values():B.qualified(run)
with C.connect() as con:
 assert not con.execute('SELECT 1 FROM heavy_job').fetchone()
 allruns=[json.loads(x[0]) for x in con.execute('SELECT record FROM native_runs WHERE task=? AND cycle BETWEEN ? AND ?',(T,362,365))]
manifest=pk.read_json(R,'results/nihang440-grip/PREVIEW_MANIFEST.json');assert manifest['frame_count']==74 and manifest['fps']==24
assert all(x['max_rgb_difference']==0 for x in manifest['duplicate333_pixel_comparison'])
note='Actual74native contact frames294..367assembled at original24fpswithout interpolation/retime,3.083seconds,silent. All unique hand-region frames inspected across five grids; contact/thumb/finger/cuff remain consistent with362/364positive form/poses. Five extra333anchors are RGBpixel-identical across batches. Encoder/decode/frame-count checks pass. No actual full-speed audiovisual judgment is self-passed; Director313queue below is scoped to the grip only. Elbow90degree/right rein/whole leader remain pending.'
ev={'manifest':bind(D/'PREVIEW_MANIFEST.json'),'poses':bind(D/'POSE_REVIEW.md'),'contact':bind(D/'phase-contact.jpg')}
eid='grip440-c365-evidence-outcome';obs=[dict(requirement=q['id'],status='PASS' if q['id'] in {'preservation','performance429','grip_transfer440'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']]
obs.append(dict(requirement='__worker__',status='PASS',observation='All six365native steps returned and were reviewed; not a new artistic motion pass.'))
with C.connect() as con:retro=rt.snapshot(con,T)
covered={x['requirement'] for x in obs}
for item in retro['interventions'].values():
 if item['plan']==pk.digest(s['brief']) and 'result' not in item and item['key'] not in covered:obs.append(dict(requirement=item['key'],status='NOT_TESTED',observation='No whole-task/procedural outcome inferred from this scoped preview.'));covered.add(item['key'])
batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='grip440-c365',observations=obs,evidence=ev))];lookup={x['requirement']:x['status'] for x in obs}
for ident,item in retro['interventions'].items():
 if item['plan']!=pk.digest(s['brief']) or 'result' in item:continue
 v=lookup.get(item['key'],'NOT_TESTED');batch.append(dict(id=eid+'-'+item['key'],action='evaluate',data=dict(key=item['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if v=='PASS' else 'ineffective' if v=='FAIL' else 'inconclusive',observation=note,evidence=ev))))
with C.connect() as con:already=con.execute('SELECT 1 FROM retrospective_events WHERE task=? AND event_id=?',(T,eid)).fetchone()
if not already:C.retrospective_batch(T,batch,eid+'-batch')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS','grip440-c365-readonly-evidence-complete')
progress=C.governance_status(T);assert progress['spent']-96==4
timings=[];L=Ledger(R/'.runtime/experiment-ops.sqlite3');recorded={e['event_id']:e for e in L.events()}
for run in allruns:
 folder=R/Path(run['artifacts']['snapshot']['path']).parent;receipt=pk.read_json(R,str((folder/'runner-status.json').relative_to(R)));row=dict(run=run['id'],native_status=run['status'],runner_exit=receipt['exit_code'],runner_elapsed_seconds=receipt['elapsed'],worker_total_seconds=receipt.get('timings',{}).get('worker_total_seconds'),receipt=bind(folder/'runner-status.json'));timings.append(row)
 event='grip440-native-duration-'+run['id']
 if event not in recorded:L.append(dict(event_id=event,experiment_id='SERIES01-NIHANG',episode_id='leader429',event_type='proxy_observed',phase='construction',utc=utc_now(),task_id=T,run_id=run['id'],name='native_runner_elapsed_seconds',count=receipt['elapsed'],reason='Actual monotonic runner duration, not CPUcoreseconds, net effort or a reconstructed wall interval.',evidence_ref=row['receipt']))
images={v['path'] for run in allruns for k,v in run['artifacts'].items() if k=='frame' or k.startswith('frame_')}
account=dict(task=T,scope='Director440spear grip only',grant=5,start_spent=96,spent_now=progress['spent'],new_charged_cycles=4,unused_scoped_cycles=1,cycles=[dict(cycle=362,result='Static positive whole-grasp proof'),dict(cycle=363,result='Transfer retained; subsequent diagnostic source-persistence failure charged'),dict(cycle=364,result='Read-only evidence repair and scoped moving-pose proof'),dict(cycle=365,result='Read-only actual-speed preview; Director AV pending')],original_max_corrections=375,remaining_numbered_slots=375-365,canonical_remaining=progress['remaining'],count_discrepancy='One retained historic unreserved planning slot; do not invent/refund it.',native_jobs=len(allruns),failed_native_jobs=sum(x['status']!='RETURNED' for x in allruns),native_render_images=len(images),construction_trials=2,runner_elapsed_sum_seconds=sum(x['runner_elapsed_seconds'] for x in timings),native_timings=timings,usage_tokens=None,scope_limits='Measured jobs/current four charged cycles only; no complete historical/all-project cycle or token census. Runner durations overlap the active work interval and must not be added to it. No provider tools, uploads or new spending used.')
(D/'ACCOUNTING.json').write_text(json.dumps(account,indent=2)+'\n')
queue=dict(status='AWAITING_DIRECTOR_AV',owner='director',scope='Only corrected spear-grip at actual action speed; diagnostic close camera, not a proposed film shot or whole leader delivery.',candidate=dict(clip=manifest['candidate'],native=manifest['native_source'],manifest=bind(D/'PREVIEW_MANIFEST.json')),agent_checks=dict(static_source_form='PASS scoped362',sampled_moving_poses='PASS scoped364',all_native_preview_frame_regions='PASS inspected',source_persistence='PASS',encoding_frame_order_count_rate_decode='PASS',continuous_AV='NOT_RUN pending Director'),pending_human_judgments=['Does the spear-hand clasp remain believable during actual-speed playback?'],open_visible_defects=[],outside_scope_known_unresolved=[dict(item='Raised spear elbow target',status='PENDING90degreeDirector440',evidence=bind(D/'ELBOW_PENDING.json')),dict(item='Opposite rein hand',status='FAIL_UNRESOLVED',evidence=dict(path='results/nihang429-leader/m3-source-right340.jpg',sha256=pk.file_hash(R/'results/nihang429-leader/m3-source-right340.jpg'))),dict(item='Whole leader appearance/performance/flag',status='NOT_QUALIFIED; prior failures retained')],technical_limits=['Radial vertex contact approximation and six skin samples, not exact collision-volume certification','Diagnostic320square4sampleCPUprofile; no release-profile or general rig promotion','Strict legacy307delivery/replay remains unchanged; this is313manual scoped review, not a successful strict deliver receipt'],production_approved=False,remaining_scope_authority='One unused440cycle; original task/history/375ceiling unchanged. No automatic budget reset or new resources.')
(D/'AV_QUEUE.json').write_text(json.dumps(queue,indent=2)+'\n')
packet=pk.task_packet(R,pk.read_json(R,s['brief']['knowledge_task']));(D/'knowledge-packet.json').write_text(json.dumps(packet,indent=2)+'\n')
application={}
for line in (D/'KNOWLEDGE_APPLICATION.md').read_text().splitlines():
 if line.startswith('| '):
  cols=[x.strip() for x in line.split('|')];application[cols[1]]=cols[2]
checks=[]
for o in packet['obligations']:
 assert o['id'] in application,o['id'];checks.append(dict(id=o['id'],kind=o['check_kind'],status='PASS',action_taken=application[o['id']],observation='Scoped instruction application only. Actual source/control/frame checks are bound; unaffected domains remain frozen/deferred and full-speed artistic judgment stays Director-pending.',evidence=[bind(D/'KNOWLEDGE_APPLICATION.md'),bind(D/'POSE_REVIEW.md'),bind(D/'PREVIEW_MANIFEST.json'),bind(D/'AV_QUEUE.json')]))
review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Closed silhouette may hide reversed fingers or crushed thumb.',observation='Actual rest/palm/dorsal/edge plus every preview hand region retain inward enclosure and whole-thumb opposition.',response='Retained revealing controls and known-bad hand quarantine; no clearance-only acceptance.',result='resolved'),dict(prediction='Static hand may fail contact in moving poses.',observation='Native140frame source guards, six sampled digit skin controls and actual complete phase/contact images support this scoped grasp; collision-volume and AV limits remain explicit.',response='Qualified static form before transfer; frame-region review and Director playback queue.',result='resolved'),dict(prediction='Diagnostic control may fail saved-source persistence.',observation='363selected303failed;364/365select333andinclude333. Current snapshots pass and five333renders are pixel-identical.',response='Preserved failed record and charged363; new no-edit evidence cycle, no replay or relaxed check.',result='resolved')],adjacent_regressions='Original source/horse/tail/camera/Pashtun masters retained;140frozen/pole/horse checks and actual cuff/arm controls. Ninety-degree elbow, opposite rein and whole leader are explicitly still open, not newly passed.',stopping_reason='Static and moving-pose grip targets reached. Four of five scoped cycles used; stop cosmetic shape iteration and queue exact actual-speed grip playback for Director313. No whole-leader or release approval.')
(D/'knowledge-review.json').write_text(json.dumps(review,indent=2)+'\n');gate=pk.check_review(R,packet,review);(D/'knowledge-gate.json').write_text(json.dumps(gate,indent=2)+'\n');assert gate['ready_for_review'],gate
report=f'''#440 spear-grip result

Residual finger/shaft contact corrected while retaining361's whole-hand shape. The visible change from361is small.362qualified complete static form;363transferred it across140frames;364qualified sampled moving grasp;365renders an actual74-frame24fpsgrip-only preview. All74unique hand-region frames were inspected. Full-speed artistic judgment remains the Director's.

Four of five approved scoped cycles used; one unused. The363diagnostic source-persistence failure is charged and preserved. No repeated shape variants after362success. {len(allruns)}native jobs, {len(images)}native rendered images; one source-validation failure. Actual runner durations and timing/usage limitations are in ACCOUNTING.json.89native/contract tests and two launcher-interface tests passed. No new provider tools, spending, model switch, upload or remote compute.

## Included and excluded

Included: complete spear-hand form, shaft contact, supported wrist/cuff and actual phase/source checks, silent diagnostic playback. Accepted horse/rearing, tail, production camera, music and Pashtun remain unchanged. This is not a finished Nihang or a new production close-up.

The raised spear elbow is currently about119.62degrees and the Director's approximately90-degree goal remains pending;303is about86.66degrees. These are native target-joint measurements, not screen-angle acceptance. The opposite rein grip remains rejected/unqualified, as do remaining whole leader appearance/performance/flag tasks.

## Evidence and next package

See AV_QUEUE.json for the exact clip/native hashes and pending Director playback judgment, STATIC_REVIEW.md and POSE_REVIEW.md for scoped checks, PREVIEW_MANIFEST.json for all actual frame bindings and encoder verification, and FORWARD_LEARNINGS.md for technical/process reuse limits. The five duplicate333images are RGBpixel-identical in this narrow profile; this does not clear the old whole-film strict-replay failure.

Next package: verified anatomical rein-hand clasp on the retained source, with inward finger flexion, correct thumb/rein routing and actual palm/dorsal/edge/contact controls. Then supported arm/body work must include the90-degree raised spear elbow and preserve the complete qualified spear grip. Exit each micro-unit only on positive actual form/contact/phase evidence, not a controller schema PASS.

Protection: local files/commits only in this scope. No new remote push or S3backup/restore is claimed. Original task/counters/failures and unused authority remain intact. Source440whole-action restoration is restricted to exact362/339inputs; do not apply it to a later changed torso/elbow action.
'''
(D/'README.md').write_text(report)
handoff=C.handoff438(T,'director_review',dict(queue=bind(D/'AV_QUEUE.json'),report=bind(D/'README.md'),accounting=bind(D/'ACCOUNTING.json'),knowledge=bind(D/'knowledge-gate.json')),'grip440-scoped-director-handoff')
(D/'HANDOFF.json').write_text(json.dumps(handoff,indent=2)+'\n')
print(json.dumps(dict(cycles_used=4,unused=1,native_jobs=len(allruns),rendered_images=len(images),knowledge_gate=gate['ready_for_review'],handoff=handoff.get('reason'),candidate=manifest['candidate']),indent=2))
