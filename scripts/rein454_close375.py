"""Close only actual scoped375frame evidence; Director AV remains pending."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume';O=D/'repair375';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==375 and s['max_corrections']==375;B=Bridge(C);runs=B.runs(s);bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
inspection=json.loads((O/'FRAME_REVIEW454.json').read_text());assert inspection['inspected_frames']==list(range(294,368)) and not inspection['open_visible_defects']
for p in inspection['evidence']:assert pk.file_hash(R/p['path'])==p['sha256']
for name,r in runs.items():assert r['status']=='RETURNED';B.qualified(r)
source=pk.read_json(R,'.runtime/factory-native/leader454-c375-repair-repair375/snapshot.json')
for name,r in runs.items():
 if name!='repair375':assert pk.read_json(R,r['artifacts']['snapshot']['path'])==source
 assert not pk.read_json(R,r['artifacts']['scripts']['path']).get('known_source_defects')
encoding=json.loads((O/'encoding454.json').read_text());index=json.loads((O/'native-frame-index454.json').read_text());duplicates=json.loads((O/'duplicate-controls454.json').read_text());assert len(index['frames'])==74 and index['fps']==24 and all(x['max_rgb']==0 for x in duplicates)
queue=dict(status='AWAITING_DIRECTOR_AV',owner='director',scope='Current375right rein-grasp/contact and supported arm across accepted rear294..367, actual74frames at24fps, silent diagnostic contact view. Not a film camera or complete leader/sequence pass.',candidate=dict(clip=encoding['candidate'],native=runs['repair375']['artifacts']['native'],manifest=bind(O/'native-frame-index454.json')),protected=dict(left_grip='Accepted440/441unchanged by140frameguards',horse_rear='Accepted original80unchanged by exact140framehorse signatures',tail='Accepted430unchanged',camera='425unchanged',Pashtun='Accepted20s/audio unchanged'),agent_checks=dict(static_target='Valid370333source consumed',scoped_pose='PASS375current contact/edge/reverse/intended evidence',changed_window_geometry='PASS52actual301..352vertex/ray samples; minimum25.234mmclearance',all_preview_frames='PASS source/timed-image review only',source_state='PASS333snapshotand duplicateRGBcontrols',encoding='PASS74actual24fpsframes H264full decode',fullspeed_AV='NOT_RUN Director313pending'),pending_human_judgments=['Does the right clasp/support remain believable at original action speed?'],open_visible_defects=[],outside_scope_known_unresolved=['Raised left spear elbow approximately90degrees','Whole leader costume/face/flag finish outside current right-contact unit','Crowd and principal Sikh'],optional_polish=[dict(item='Angular distal rein polyline at diagnostic-close scale',visibility='Not separately legible in inspected intended425frames',reopening='Closer coverage or a physical-response failure visible at final speed')],technical_limits=['Vertex samples are not continuous triangle-collision certification','320square4samplediagnostic is not a release master','Legacy307capsule remains STALE_OR_BLOCKED_KNOWLEDGE and strict replay/AVdeliver not passed; no repin or fabricated modality','Same-agent visual review is fallible; former371pose proof was explicitly invalidated after374collision'],production_approved=False,original_max_corrections=375)
protected_paths={'.runtime/art-direction/series01-finish248/delivery01/pashtun-20s.mp4','.runtime/factory-native/sikh373-motion-c80-contact/scene.blend','.runtime/factory-native/leader429-c364-source440/scene.blend','results/tail430-approval/ACCEPTANCE.json','results/shot425/outputs.json','results/shot425/camera-case.json'}
queue['protected_bindings']={v['path']:v for v in s['brief']['source_bindings'].values() if v['path'] in protected_paths};assert set(queue['protected_bindings'])==protected_paths
for path,binding in queue['protected_bindings'].items():assert pk.file_hash(R/path)==binding['sha256']
queue['consumed_source']=dict(path='.runtime/factory-native/leader454-c370-support-support454/scene.blend',sha256='05a1b30e2814aab0ca3d5036ffa2b019fe54b4e22a9e1496c696bcf72739b238')
(D/'AV_QUEUE.json').write_text(json.dumps(queue,indent=2)+'\n')
note='375fixed earlier-support difference consumes valid370static form;374real21.337mmrise penetration corrected with52clear actual mesh frames and original140frameguards. Actualcontact/edge/reverse/intended poses and all74native preview images inspected; source333snapshots andduplicateRGBcontrols match.371moving proof remains invalidated,373preview rejected, all failed history retained. Current right-grasp sampled/image evidence only; fullspeed DirectorAVpending, left elbow/wholeleader/crowd open.'
with C.connect() as con:retro=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='PASS' if q['id'] in {'preservation','rein_transfer454'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='PASS',observation=note)];covered={x['requirement'] for x in obs}
for item in retro['interventions'].values():
 if item['plan']==pk.digest(s['brief']) and 'result' not in item and item['key'] not in covered:obs.append(dict(requirement=item['key'],status='NOT_TESTED',observation=note));covered.add(item['key'])
eid='rein454-c375-repaired-contact-outcome';evidence=dict(inspection=bind(O/'FRAME_REVIEW454.json'),pose=bind(O/'POSE_ASSESSMENT.json'),geometry=bind(O/'GEOMETRY_FINDING.json'),encoding=bind(O/'encoding454.json'),queue=bind(D/'AV_QUEUE.json'));batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='rein454-c375',observations=obs,evidence=evidence))];lookup={x['requirement']:x['status'] for x in obs}
for ident,item in retro['interventions'].items():
 if item['plan']!=pk.digest(s['brief']) or 'result' in item:continue
 batch.append(dict(id=eid+'-'+item['key'],action='evaluate',data=dict(key=item['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if lookup.get(item['key'])=='PASS' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS','rein454-c375-scoped-contact-complete')
progress=C.governance_status(T);(D/'ACCOUNTING.json').write_text(json.dumps(dict(task=T,start_spent=101,spent_now=progress['spent'],charged_this_continuation=progress['spent']-101,canonical_remaining=progress['remaining'],numbered_remaining=[],original_max_corrections=375,technical_startup_recoveries=dict(approved_additional=2,used_additional=1,current_count=s['technical_recoveries'],unused_scope='Unused approval stays exact367recipe/cycle bound, not a new375retry grant.'),historical_gap='Canonical residual historical unreserved slot retained, cannot create a new376numbered cycle. Further corrections require explicit finite authority.',native_jobs='native-job-accounting454.json',provider_calls=0,new_spending=0,token_usage=None,exact_net_work_time=None,implementation_commits=['c3a30103','d33241eb']),indent=2)+'\n')
packet=pk.task_packet(R,pk.read_json(R,s['brief']['knowledge_task']));assert packet['dispatch_ready'];(D/'knowledge-packet.json').write_text(json.dumps(packet,indent=2)+'\n');application={}
for line in (D/'KNOWLEDGE_APPLICATION.md').read_text().splitlines():
 if line.startswith('| '):
  cols=[x.strip() for x in line.split('|')];application[cols[1]]=cols[2]
checks=[]
for o in packet['obligations']:
 assert o['id'] in application;checks.append(dict(id=o['id'],kind=o['check_kind'],status='PASS',action_taken=application[o['id']],observation='Applied to exact right-contact scope with actual source/geometry/pose/frame evidence. Unchanged/deferred domains are not artistically passed. Director313AVpending. This checks policy application, not universal critic accuracy.',evidence=[bind(D/'KNOWLEDGE_APPLICATION.md'),bind(O/'POSE_ASSESSMENT.json'),bind(O/'FRAME_REVIEW454.json'),bind(D/'AV_QUEUE.json'),bind(D/'FORWARD_LEARNINGS.md')]))
review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Apex and six poses can conceal real transition penetration.',observation='374confirmed21.337mm at318..321; former371pose proof invalidated,370static retained.375earlier support yields52clear geometry frames and actual revealing images.',response='Sample entire changedfield/interfaces before moving proof; consume valid static source rather than rejected moving result.',result='resolved'),dict(prediction='A fixed support difference can alter qualified333fist or accepted adjacent performance.',observation='Original140frameguards pass and same333form is retained; actual arm/cuff/contact/reverse views inspected. Accepted left grip/horse/pole protected.',response='Guard exact source, arm lengths, local form, frozen matrices and reins; inspect actual skin as well as numbers.',result='resolved'),dict(prediction='Selected source clock can invalidate dense read-only preview.',observation='372failed wrong252selection;375selects/includes333, actual probe and repeated333RGBcontrols match.',response='Use explicitsourceclock/membershippreflight and firstprobe; retain failed372history.',result='resolved'),dict(prediction='Sampled positive poses may fail in real-time motion.',observation='All74actual images inspected and encoded at24fps. Direct fullspeed judgment remains pending Director313.',response='Bound manual AVqueue to exact current candidate; no synthetic in-betweens or self-passed motion/audio.',result='not_observed')],adjacent_regressions='No current scoped hand/arm/cuff/horse-interface frame-visible blocker observed. Rein polyline angularity remains diagnostic-close polish, subject to final-speed visibility trigger; no rein solver qualification. Raised left elbow, wholeleader/crowd outside this unit remain open.',stopping_reason='Final original375slot used; current right-contact pose/image target reached, Directorfullspeedjudgment is pending. No automatic variant or376cycle. Next raised spear-arm unit needs finite Directorauthority.')
(D/'knowledge-review.json').write_text(json.dumps(review,indent=2)+'\n');gate=pk.check_review(R,packet,review);(D/'knowledge-gate.json').write_text(json.dumps(gate,indent=2)+'\n');assert gate['ready_for_review'],gate
report='''# Native rein contact — scoped review

The rein hand curls inward rather than backwards. Its support now keeps it clear
of the horse through the rise. All 52 checked frames (301–352) have no deep-inside
or ambiguous vertices; minimum sampled clearance is 25.234 mm. Actual contact,
edge, reverse-arm and film views were inspected separately from numeric guards.
The accepted horse, rearing, tail, left grip, camera and audio remain fixed.

The silent 74-frame, 24 fps contact clip is a close diagnostic view, not a new film
shot. Full-speed credibility remains AWAITING_DIRECTOR_AV. The raised left spear
elbow, remaining leader appearance/flag and crowd are unfinished. Angular distal
rein segments show in close diagnosis but are not separately legible in the
inspected film framing. Closer coverage or a visible motion failure reopens them.
This is not a whole-leader, whole-sequence or release pass.

Cycle 374 found actual transition penetration after 371 had received a sampled
pose proof. That moving proof was invalidated and the 373 preview rejected.
Cycle 375 consumed the retained 370 static form, brought existing arm support in
earlier, then transferred the same fist. The entire changed-window test grounds
this result. Failed sources and attempts remain. See FORWARD_LEARNINGS.md.

One of the two approved extra startup recoveries was used for the exact 367 plan.
No further startup recovery was inferred for later plans. The original numbered
correction ceiling, 375, is now used. The historical residual allocation is not a
new cycle 376 grant. All 87 focused tests pass. Actual job envelopes are recorded
separately from worker elapsed; exact net effort and tokens remain unknown.
There were no paid calls, installations, model escalations, cloud work, uploads,
pushes or new remote backups. Implementation commits c3a30103 and d33241eb are
local only.

Next: a supported, approximately 90-degree raised spear arm, preserving both
qualified local grasps and the accepted horse. Begin with source ownership and
one complete raised-arm contact proof. Transfer only after that passes. Moving
the shaft invalidates dependent flag-pin/cache reuse. NEXT_WORK_PACKAGE.json
contains the scope, early proof and exit. A fresh finite correction grant is
required.
'''
(D/'README.md').write_text(report)
next_work=json.loads((D/'NEXT_WORK_PACKAGE.json').read_text());next_work['prerequisite']='Current375right-contact pose/image evidence retained; Director313actual-speed judgment pending. Accepted440/441left spear grasp retained.';next_work['authority']='Original375numbered ceiling exhausted. A new finite grant is required; residual historical canonical allocation cannot create376. No new spend/model/retirement exception.';(D/'NEXT_WORK_PACKAGE.json').write_text(json.dumps(next_work,indent=2)+'\n')
receipt=C.handoff438(T,'director_review',dict(queue=bind(D/'AV_QUEUE.json'),report=bind(D/'README.md'),knowledge=bind(D/'knowledge-gate.json'),accounting=bind(D/'ACCOUNTING.json')),'rein454-c375-right-contact-director-handoff');(D/'HANDOFF.json').write_text(json.dumps(receipt,indent=2)+'\n');print('375scoped handoff recorded; DirectorAVpending; numbered correction ceiling exhausted.')
