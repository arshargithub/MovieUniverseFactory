"""Fresh retrieval/evidence check for the grant-end progress audit; no construction."""
from pathlib import Path
import copy,json
from movie_factory import production_knowledge as p,production_workflow as w,production_governance as g
r=Path(__file__).resolve().parents[1];o=r/'results/horse417/closure';old=p.read_json(r,'results/horse416/c315/knowledge-packet.json');task=copy.deepcopy(old['task']);changes=[]
for q,h in list(task['inputs'].items()):
 actual=p.file_hash(r/q)
 if actual!=h:
  assert q in ['docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json','tests/test_manual412.py'],('UNREVIEWED_SOURCE_CHANGE',q)
  archive='release-status-before417.json' if 'RELEASE_' in q else 'test-manual-before-portability.py' if q=='tests/test_manual412.py' else 'engineering-events-before-outcome.json';assert p.file_hash(o/archive)==h,('HISTORY_MISSING',q)
  changes.append(dict(path=q,before=h,after=actual,old_content='results/horse417/closure/'+archive,reason='Reviewedclosure update:315allocationexhaustion, retained336..338scope, corrected417status andappend-onlyengineeringoutcome. No newauthority orartacceptance.'));task['inputs'][q]=actual
for q in ['results/horse417/closure/GRANT_SUMMARY.md','results/horse417/closure/protected-check.json','results/horse417/STATE.md','results/horse417/latest-proof.json']:task['inputs'][q]=p.file_hash(r/q)
task.update(id='horse417-grant315-progress-audit',phase='execution',intent='Auditonly: showretainedscoped336–338geometryatgrantend. Fullhorse/continuousmotion/productionreadiness remainblocked. Samecanonicaltask, no newcycle orconstruction.',execution_authority=dict(source='results/horse416/ADDITIONAL_25.md',scope='Existing315grant exhausted; thisisread-onlyprogress/evidenceclosure, notnewnativeauthority.'))
packet=p.task_packet(r,task);assert packet['dispatch_ready'],packet['blockers'];(o/'source-reconciliation.json').write_text(json.dumps(changes,indent=2)+'\n');(o/'knowledge-task.json').write_text(json.dumps(task,indent=2)+'\n');(o/'knowledge-packet.json').write_text(json.dumps(packet,indent=2)+'\n')
bind=lambda q:dict(path=q,sha256=p.file_hash(r/q));base=bind('results/horse417/closure/GRANT_SUMMARY.md');proof=bind('results/horse416/c315/scoped-proof-review.json');preserve=bind('results/horse416/c315/surface-checks.json')
performed={
 'authority':'Finitegrant ended315; currentremaining0, no newprovider/cloud/model/asset/spend orupload.',
 'strategy':'Exactprimarycontour/currentframe andnegativecontrols bound; wronglocalization andwrongspace rejected, smallerownedpatch tested.',
 'construction_interfaces':'Actualcamera/model-space calibration andbreast/forelegownership applied; rig/world/source andprefix fixed.',
 'visual_gate':'Threeactualangles andold/newcontrols inspected forlocalcentraloutline. Wholehorse/AVhandoff withheld; progressaudit only.',
 'anticipation':'Predictedboundaryridge, wrongsilhouetteownership, wrongdirections andprefixregressions tested;313boundaryrejected and314faired.',
 'stopping':'Stop at explicit315ceiling withscope/openfailures disclosed; no arbitrarytimer orloweredqualitypass.',
 'versioning':'ExactcaseJSON/nativeproofs and9hash-matchinghandler snapshots retained;6protectedbindingsverified. No remoteprotectionclaim.',
 'economics':'Nativejobtime captured; exactnettime/engineeringtokens/costUNKNOWN duelegacycapturegaps. No savings/efficiencyratio asserted.',
 'representation':'Observedactualrenderoutline response required, not merelyinteriorvertexmotion, transportor0crossings.',
 'render_profile':'Matched960square8sample source/current profiles; originalclaydiagnostic is notproductionlookqualification.',
 'cache_safety':'Onlyclosedboundedadditivefields, no densecache orarbitraryruntimecode; actual183sample response/outside/prefix controls.',
 'current_state':'Canonical315andremaining0readfresh; globalstatus updated417withbeforeversionpreserved. Nativeauthority metadataoriginreconciled explicitly.',
 'sikh_scope':'Onlyoriginalhorse nano-formwork; Sikhprincipal/crowd/audio/Pashtun/Gurkha untouched. No publication orpaidcalls.'}
checks=[]
for x in packet['obligations']:
 done=x['id'] in performed;checks.append(dict(id=x['id'],kind=x['check_kind'],status='PASS' if done else 'NOT_RUN',observation=performed.get(x['id'],'Fulluse validation for thisdomain was not performed in thislocalgeometrytrial. Wholehorse/AV/finish remainsunqualified.'),action_taken='Appliedwithinclaimedlocalgeometryscope; originalsource andlimits retained.' if done else 'Withheldcompleteproductionqualification; preservependingdomain forlaterproof.',evidence=[base,proof,preserve]))
review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Localinteriorvertexchange mayleaveactualsilhouetteunchanged.',observation='310actualoutline unchanged; actualmedialsternum found and312corrected it.',response='Rejected310, changedactualvisibleowners andcalibratedcamera-space direction.',result='resolved'),dict(prediction='Nextframe may sharpenpatchboundary despite0crossings.',observation='313oppositeangle revealedridge;314fairing and315profilecarryinspected.',response='Rejected313, preserved336andcarriedonlyqualifiedprofile.',result='resolved'),dict(prediction='Completehorse/late-descentandcontinuousmotionare productionready.',observation='339onward/lateraljunction/coat/fullspeedAVnotqualified.',response='Withheldcompletehandoff; finitegrant exhausted, next339controlrequiresnewauthority.',result='unresolved')],adjacent_regressions='Localactual183sampleprefix/outside/rig controls andthreeviewchecks recorded. Broaderrootform/lateposesremainopen, no universalanatomicalpass.',stopping_reason='Explicit315grant exhausted; Directorrequestedgrant-endprogressaudit. ThisisNOTa completeproductionreview handoff.')
(o/'knowledge-review.json').write_text(json.dumps(review,indent=2)+'\n');receipt=p.check_review(r,packet,review);receipt['handoff_scope']='Explicitgrant-endprogressaudit only; completeproductionhandoff remainsblocked.';(o/'knowledge-gate.json').write_text(json.dumps(receipt,indent=2)+'\n');assert not receipt['ready_for_review'],'Must not certifywholehorse frompartialproof';print('Freshpacket',packet['dispatch_ready'],'complete-productiongate',receipt['ready_for_review'],'pendingchecks',len(receipt['failures']))
