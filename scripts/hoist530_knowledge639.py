"""Explicit actual learning applications; never a perceptual oracle."""
import copy,json
from pathlib import Path
from movie_factory import production_knowledge as p
R=Path.cwd();O=R/'results/hoist530/review639';b=p.read_json(R,'results/hoist530/c639/brief.json')
bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
ev={k:bind(v) for k,v in dict(obs='results/hoist530/OBSERVATIONS639.md',guard='.runtime/factory-native/hoist530-c637-flag/flag530.json',pose='.runtime/factory-native/hoist530-c634-motion/hoist530.json',inventory='results/hoist530/review639/inventory-report.json',review='results/hoist530/review639/internal-observations.json',queue='results/hoist530/review639/director-queue.json',authority='results/hoist530/DIRECTOR530.md',acceptance='results/hoist530/ACCEPTANCE530.json',clock='results/hoist530/c634/actual-clock.json',media='results/hoist530/media638/portrait-review.metadata.json',pair='results/hoist530/media638/pair-phase-review.metadata.json',tests='results/hoist530/TEST638-tool-result.json',learning='results/hoist530/LEARNINGS530.md',baseline='results/hoist530/BASELINE_WRIST_RECONCILIATION633.md',method='results/hoist530/EVIDENCE_METHOD_REVIEW638.md',arm='results/hoist530/media639/arm-review.metadata.json').items()}
rows={
 'construction_interfaces':('Actual arm/hand/bridge/carrier/pole ownership and current cloth inputs are checked; inventory captures seven owners at affected330.','inventory','guard'),
 'reuse_envelope':('Accepted grip/drop/head/rearing/tail preserved;637is a per-shot derivative, not a new universal rig/master.','acceptance','guard'),
 'vehicle_response':('Bike is unchanged continuity context; stand-in protagonist and bike/contact readiness are outside this review.','queue','media'),
 'animal_coordination':('Original accepted horse/rearing preserved through140frames and actual330before/current ownership; no horse anatomy revision.','pose','inventory'),
 'crowd_support':('Crowd remains unchanged and unqualified; no crowd readiness implied by the handles.','queue','obs'),
 'drainage_use':('No ditch/field/terrain revision or environment acceptance in this hoist unit.','queue','obs'),
 'authority':('530finite50cycle grant retained on original task;528owns nonretired methods, no calls/spending/model escalation/upload.','authority','queue'),
 'strategy':('Source study, fixed poses, current-interface correction, continuous hoist, actual-pole cloth and integrated proof were sequenced; retained failures are not renamed away.','learning','method'),
 'visual_gate':('Actual intended, opposing cloth and hand evidence plus every intended and clear reverse frame reviewed; tests and source hashes do not pass art.','review','obs'),
 'anticipation':('Probe wrist/cuff, shelf/dip, pole/face, cache/ties, phase boundaries and actual330blast zone; source head-visibility hypothesis was checked before a speculative geometry change.','review','learning'),
 'stopping':('Stop at an evidence-complete scoped Director queue rather than use all50cycles; whole leader fidelity and human AVremain separate.','queue','obs'),
 'versioning':('Retain accepted624, moving634, physical637, failed635and637view, preflight drafts and actual638before/current reports.','inventory','learning'),
 'economics':('Local short-window renders only; existing Pashtun/rest-Sikh footage untouched, no paid calls/cloud or invented savings percentage.','obs','authority'),
 'representation':('Actual prop frame differs from wrist-bone representation; source posed wrist support differs from a rigid hand mesh assumption.','learning','pose'),
 'anatomy':('Preserve accepted fist; inspect opposing current317/330/352wrist views and actual shoulder/elbow/forearm path rather than force an angle.','review','pose'),
 'motion':('Native24fps, original30fpsreference and actual phase clocks retained; no still/numeric fluidity PASS or artificial retiming.','clock','pair','arm'),
 'secondary':('Current-input physical flag is rebuilt and inspected; horse tail/mane remain accepted source, not resimulated.','guard','review'),
 'look':('Existing cloth/metal identity and palette retained; no principal redesign, accepted Pashtun change or hidden costume fix.','guard','obs'),
 'render_profile':('Actual EEVEE720x1280film,640hand/flag and512moving reverse diagnostics have job/frame/native provenance; review metadata is encoded and decoded.','inventory','media'),
 'cache_safety':('Actual final pole drives physical cache; closed native phases, current-cache view guards and canonical serial worker stay enforced.','guard','tests'),
 'rights':('Existing admitted local native and supplied reference only; no new model/donor/generation provider or transfer.','authority','obs'),
 'current_state':('529head acceptance retained;530hoist grant and latest Continue do not confer production acceptance or renew model/call authority.','acceptance','queue'),
 'au_reference':('Original video governs gesture mechanics; accepted native controls govern frozen identity/interfaces, not old bad later-arm motion.','review','acceptance'),
 'au_deformation':('Actual posed interface and raw-data preservation are separate; inherited accepted wrist crease is not a new defect to sculpt away.','baseline','pose'),
 'au_performance':('Inspect side rise, near-eye crest and recovery as one current signal; face-overlap limits of the preserved camera are declared.','review','pair'),
 'au_contact':('Shaft stays inside accepted fist; opposing views supplement physical enclosure/posed-source guards.','review','guard'),
 'au_surface':('Raw hand/body materials and UVpreserved; tolerated palm texture remains explicit, not called a new surface improvement.','guard','baseline'),
 'au_staging':('Mirrored original is analysis only; actual body/attention registration and accepted425camera/geography remain.','review','pair'),
 'au_reuse':('Per-shot clip bounds and current physical inputs are explicit; local results are not remote protection or general-purpose rig qualification.','learning','queue'),
 'sikh_scope':('Only mounted leader hoist/flag and interfaces; no Sikh principal/Gurkha/crowd/whole-sequence completion claim.','queue','authority'),
 'sikh_cloth':('Flag uses actual Blender CLOTHwith original pin/stretch limits, current cache and ties; clothing/turban untouched.','guard','review'),
 'sikh_motion':('Accepted drop/rearing preserved and joined to new hoist; no new skid/uncover/greeting or audio claim.','pose','queue'),
 'sikh_geography':('Original route/camera/leader-bike geography unchanged; temporary revealing views do not alter film staging.','method','media'),
 'standing_ops528':('Explicit unaccepted same-package chaining and pending Director queue retain counters/history; no automated artist qualification inferred.','queue','tests'),
 'posed_interface528':('Actual posed carpal source controls, carrier/prejoin seam, hand/pole and current moving cache are distinguished and checked.','pose','guard'),
 'native_precision528':('Preservation is source/space-specific; quantitative timing and geometry guards retain their limits and actual visual vetoes.','clock','learning')}
task=copy.deepcopy(p.read_json(R,b['knowledge_task']));task.update(id='hoist530-handoff639',phase='execution',query='Complete reference-faithful hoist and current-pole physical pennant; actual affected-frame inventory, preserved accepted grasp/drop/head/horse and pending Director motion.');task['inputs'].update({v['path']:v['sha256'] for v in ev.values()});packet=p.task_packet(R,task);assert packet['dispatch_ready'],packet['blockers'];assert set(rows)=={x['id'] for x in packet['obligations']}
checks=[dict(id=x['id'],kind=x['check_kind'],status='PASS',action_taken=rows[x['id']][0],observation=rows[x['id']][0]+' Application evidence only; no artistic qualification.',evidence=[ev[k] for k in rows[x['id']][1:]]) for x in packet['obligations']]
review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Good posed controls and valid clocks may still join robotically or break a wrist/cuff.',observation='Actual634/638/639framewise motion, opposing current hand and intended/reference phases inspected; full-speed Director verdict pending.',response='Keep exact frame-numbered scoped queue; no fabricated AVPASS.',result='not_observed'),dict(prediction='Apparently missing spearhead may be an owner defect.',observation='636actual geometry/visibility stable; opposite638metal head visible.',response='Preserve geometry/material; do not introduce speculative pose/shape fixes.',result='resolved'),dict(prediction='Settled-end owner inventory may hide an edited action or omit new cloth.',observation='638actual330seven-owner captures distinguish body/hand/pole/point/flag changes and unchanged horse.',response='Bind affected-frame evidence plus full source/preservation span.',result='resolved')],adjacent_regressions='Actual source and current140frame guards,11posed surfaces, seven-owner330capture and full intended/revealing/reference views. Known accepted palm/upper-arm limitations remain outside scoped correction.',stopping_reason='Complete scoped Director work-package queue, not whole character or production acceptance.')
for name,value in [('knowledge-task.json',task),('knowledge-packet.json',packet),('knowledge-review.json',review)]:
 q=O/name;t=json.dumps(value,indent=2)+'\n'
 if q.exists():assert q.read_text()==t
 else:q.write_text(t)
gate=p.check_review(R,packet,review);(O/'knowledge-gate.json').write_text(json.dumps(gate,indent=2)+'\n');assert gate['ready_for_review'],gate;print('Fresh knowledge gate:',len(checks),'explicit applications; no artistic acceptance.')
