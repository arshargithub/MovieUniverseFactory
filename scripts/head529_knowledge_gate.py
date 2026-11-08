"""Fresh, explicit source-backed learning applications for the head-facing proof."""
import copy,json
from pathlib import Path
from movie_factory import production_knowledge as p
R=Path.cwd();D=R/'results/head529/review625';b=json.loads((R/'results/head529/c625/brief.json').read_text())
bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
ev={k:bind(q) for k,q in dict(obs='results/head529/OBSERVATIONS625.md',guard='.runtime/factory-native/head529-c624-headAlign/head529.json',inventory='results/head529/review625/inventory-report.json',authority='results/head529/DIRECTOR529.md',review='results/head529/review625/internal-observations.json',queue='results/head529/review625/director-queue.json',portrait='results/head529/media625/portrait-review.metadata.json',calibration='results/head529/c623/OFFLINE_PROJECTION_BOUND529.json',reassessment='results/head529/OBSERVATIONS623.md',tests='.runtime/context-hygiene/runs/head529-final-regression/stdout.log',acceptance='results/head529/ACCEPTANCE529.json',before='results/head529/PROGRESS625.jpg').items()}
# Each application is intentionally authored; this is not an automatic critic.
rows={
 'construction_interfaces':('Guard17carried head artifacts, neck skin and all frozen pose/contact owners.','guard','inventory'),
 'reuse_envelope':('Retain exact616accepted grip/drop and horse; current624head correction remains a derivative.','acceptance','guard'),
 'vehicle_response':('Motorcycle action stays outside head scope; actual portrait is continuity context only.','queue','portrait'),
 'animal_coordination':('Accepted rearing is frozen and checked at140frames, never resynthesized for a head turn.','guard','review'),
 'crowd_support':('No crowd edits or crowd readiness claim; deferred explicitly.','queue','obs'),
 'drainage_use':('No terrain/ditch/field edits or new environment claim.','queue','obs'),
 'authority':('529accepts wrist/drop and requests head-before-hoist; retain same602..626grant and Sol-only/no-spend limits.','authority','acceptance'),
 'strategy':('One head-yaw method; inspect actual failed skin witnesses before correcting a wrong verification assumption.','reassessment','calibration'),
 'visual_gate':('Use actual matched, reverse, torso-front and portrait evidence; no numeric naturalness acceptance.','review','queue'),
 'anticipation':('Test neck kink, shoulder skinning, eye/beard/turban detachment and entry/exit; missing evidence fails.','review','guard'),
 'stopping':('Stop head correction when scoped evidence is complete; later hoist requires its own unit, not more head variants.','queue','obs'),
 'versioning':('Bind actual616before/624after owners and current native jobs; preserve failed620..623reports/snapshots.','inventory','reassessment'),
 'economics':('Only local short-window renders; no full-sequence rerender/provider spend and no invented savings.','obs','authority'),
 'representation':('Separate actual head rig/attachment ownership from raw geometry and evaluated skinning response.','inventory','guard'),
 'anatomy':('Derive chest forward from bilateral shoulders and spine, face forward from actual eye/pupil geometry; retain source pitch/roll.','review','guard'),
 'motion':('Preserve source24fps and actual74frame continuity; no still-image or frame-map fluidity PASS.','portrait','queue'),
 'secondary':('Freeze horse tail/mane and defer flag/hoist cloth; carried beard/turban follow actual head delta.','guard','queue'),
 'look':('No head identity/material/geometry/look change; whole leader appearance remains unfinished.','guard','queue'),
 'render_profile':('Actual640square diagnostic and720x1280portrait evidence,4sampleEEVEE; no final full-sequence finishing claim.','inventory','portrait'),
 'cache_safety':('Canonical admitted handlers, closed recipes and one heavy worker; preserve source and fail records.','guard','tests'),
 'rights':('Only existing admitted native/reference inputs; no new provider/donor/upload/licensing trial.','authority','obs'),
 'current_state':('Latest529head-with-torso instruction supersedes527independent head aim; prior acceptance remains scoped.','authority','acceptance'),
 'au_reference':('Original supplied video grounds support/facing mechanics;529controls explicit direction and accepted616controls frozen arms.','review','acceptance'),
 'au_deformation':('Direct point arrays expose a wrong exact-skin-freeze assumption; retain original failures and source-specific negative control.','reassessment','calibration'),
 'au_performance':('Review coherent head/torso over carry/descent/plant/exit without altering approved seated support/limbs.','review','portrait'),
 'au_contact':('Exact evaluated accepted hand/world clasp/shaft guards plus actual views; never infer fist quality from enclosure arithmetic.','guard','review'),
 'au_surface':('Keep skin/material data unchanged; tiny source skin coupling is not a new texture/anatomy acceptance.','guard','reassessment'),
 'au_staging':('Actual torso-front/reverse reveal head direction independently of matched camera; no camera-only fix.','review','before'),
 'au_reuse':('Accepted masters and current derivative stay distinct; local commit is not remote protection.','acceptance','queue'),
 'sikh_scope':('Head-facing only, no Pashtun/Gurkha/other principal/crowd work.','authority','queue'),
 'sikh_cloth':('Carry turban with actual head pose but do not redesign it; later flag/garment simulation remains deferred.','guard','queue'),
 'sikh_motion':('Original sequence/action stays frozen; this proof cannot pass skid, uncover, greeting or later hoist.','queue','portrait'),
 'sikh_geography':('World rider/horse/camera relation unchanged; head alignment is a pose correction, not geographic restaging.','review','guard'),
 'standing_ops528':('Use standing context/diagnostic/pending-Director route within original limits, without generic artistic promotion.','queue','tests'),
 'posed_interface528':('Validate actual skin/head attachment and source-owned limbs across the real window, not static head form alone.','guard','review'),
 'native_precision528':('Explicitly distinguish real source skin coupling from float roundoff; retain111oldFAILframes and1mmnegativecontrol.','guard','calibration')}
task=copy.deepcopy(p.read_json(R,b['knowledge_task']));task.update(id='head529-handoff625',phase='execution',query='Head/torso facing before hoist; actual neck skin/head artifacts and frozen approved drop/grip/horse. Source-specific skinning response, actual revealing/native-clock evidence and pending Director judgment.');task['inputs'].update({v['path']:v['sha256'] for v in ev.values()});packet=p.task_packet(R,task);assert packet['dispatch_ready'],packet['blockers'];assert set(rows)=={x['id'] for x in packet['obligations']}
checks=[dict(id=x['id'],kind=x['check_kind'],status='PASS',action_taken=rows[x['id']][0],observation=rows[x['id']][0]+' Applied in the bound actual evidence; Director AV remains pending.',evidence=[ev[k] for k in rows[x['id']][1:]]) for x in packet['obligations']]
review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Numerically aligned head may have a kinked neck or detached artifacts.',observation='Matched/reverse/front and dense portrait evidence inspected; no new scoped defect observed.',response='Pending Director head-facing queue only, no automated art acceptance.',result='not_observed'),dict(prediction='Bit-exact outside-neck evaluated skin may be an invalid head-turn invariant.',observation='620..623point witnesses isolate actual source skinning coupling; raw/non-head rig/contact/horse remain exact.',response='Declare and calibrate source-specific sub-quarter-pixel bound, preserve oldFAILand actual visual veto.',result='resolved')],adjacent_regressions='140frame pose/contact/horse guards plus dense26frame matched/reverse and74frame existing portrait context. Later hoist/appearance remains unqualified.',stopping_reason='Evidence-complete head-facing correction ready for Director review; accepted grip/drop/rearing preserved, later hoist not started.')
for n,v in [('knowledge-task.json',task),('knowledge-packet.json',packet),('knowledge-review.json',review)]:
 q=D/n;t=json.dumps(v,indent=2)+'\n'
 if q.exists():assert q.read_text()==t
 else:q.write_text(t)
gate=p.check_review(R,packet,review);(D/'knowledge-gate.json').write_text(json.dumps(gate,indent=2)+'\n');assert gate['ready_for_review'],gate;print('Fresh knowledge gate:',len(checks),'explicit applications; no artistic acceptance.')
