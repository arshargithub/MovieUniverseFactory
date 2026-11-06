"""Fresh source-reconciled progress gate; no artificial production PASS."""
import copy,json
from pathlib import Path
from movie_factory import production_knowledge as p,production_workflow as w
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip505-surface';write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n');b=lambda x:dict(path=x,sha256=p.file_hash(R/x))
with scope():
 task=copy.deepcopy(p.read_json(R,'results/grip505-surface/c542/knowledge-task.json'));changes=[]
 allowed={'docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json','results/grip494-native/review/index.html','docs/knowledge/CHARACTER_ASSET_LEARNINGS.md'}
 for path,old in task['inputs'].items():
  actual=p.file_hash(R/path)
  if actual!=old:
   assert path in allowed,('UNREVIEWED',path);changes.append(dict(path=path,before=old,after=actual,reason='Actually reviewed505closure:542static improvement, eight slots used, six persistence controls; no moving/artistic acceptance. Canonical505learning appended from actual source-bound outcomes, no new global policy.'));task['inputs'][path]=actual
 task.update(id='grip505-static-progress-closure',phase='planning',intent='Retain542static wrist improvement; Director acceptance pending. Do not promote art or admit moving work.',open_decisions=['Director static visual acceptance remains pending.'],execution_authority=dict(source='results/grip505-surface/DIRECTOR505.md',scope='Eight535..542slots used;543–544unused static surface slots. No new edits or motion admitted by closure.'))
 for name in ['FINAL_STATE.json','C542_REVIEW.md','LEARNINGS.md','PROTECTED505.json','GALLERY_HTTP_VERIFIED.json','FRESH542_VERIFIED.json']:
  path='results/grip505-surface/'+name;task['inputs'][path]=p.file_hash(R/path)
 write('CLOSURE_SOURCE_RECONCILIATION.json',changes);write('closure-knowledge-task.json',task);packet=p.task_packet(R,task);write('closure-knowledge-packet.json',packet)
 observations={'authority':'Director505up to ten logical535..544static surface slots; eight used,543–544unused; no automatic call/spend/motion authority.',
 'stopping':'Matched542views retain scoped improvement; stop static variants early. Human static acceptance and separate moving qualification remain pending.',
 'versioning':'Seven protected originals match hashes. Source534and failures retained;542is a derivative, no accepted-master overwrite.',
 'economics':'Twenty actual native leases retained, no continuing jobs. Root tokens/neteffort and initial capture gap unknown. No new spend or separate calls.',
 'representation':'Endpoint-matched normal field on original534geometry/material; no new anatomy. Actual contact/fist reviewed statically only.',
 'reuse_envelope':'Static276only; accepted horse/rear/tail/other arm frozen; no drop/hoist binding.',
 'rights':'Existing boundedCC0source/provenance; no new procurement, uploads or provider route.',
 'current_state':'542static progress retained, Director acceptance pending; all-stageSol501unchanged; no new automatic reviewer qualification.',
 'strategy':'No-effect and actual-effect controls separated.540blur and541pigment rejected.542uses exact source endpoints, not another strength variant.',
 'anticipation':'Revealing reverse/palm/thumb/axial plus both shot controls inspected; preservation is not artistic qualification.',
 'au_reference':'Approved physical fist references retain anatomical role/limits. No new identity/style or motion-reference claim.',
 'sikh_scope':'Only spear-hand/wrist static surface. Horse/rear/tail/other arm/world/camera/audio unchanged.'}
 failures={'construction_interfaces':'Moving hand/shaft/arm interface is NOT_RUN; static progress cannot qualify it.',
 'visual_gate':'Qualified autonomous hand-art receipt and Director acceptance absent. No production PASS.',
 'anatomy':'Actual static fist geometry preserved; artistic and moving anatomical acceptance remain unqualified.',
 'look':'Agent static observations retain improvement; exact candidate still awaits Director visual acceptance.',
 'au_surface':'Scoped static surface observed improved; whole-film/moving surface acceptance absent.'}
 evidence=[b('results/grip505-surface/FINAL_STATE.json'),b('results/grip505-surface/C542_REVIEW.md')];checks=[]
 for item in packet['obligations']:
  key=item['id'];checks.append(dict(id=key,kind=item['check_kind'],status='PASS' if key in observations else 'FAIL' if key in failures else 'NOT_RUN',observation=observations.get(key,failures.get(key,'Frozen/outside static progress scope or unqualified; no new whole-scene/motion/DirectorAV judgment.')),action_taken='Retain static improvement and exact evidence; stop variants, keep remaining allowance unused; no artistic promotion.',evidence=evidence))
 review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Exact endpoint matching removes the rectangular wrist highlight without geometry/material changes.',observation='Actually observed in matched four target views and six fresh saved-scene controls; details in C542_REVIEW.',response='Retain542, stop variants, preserve Director acceptance boundary and separately qualify moving binding.',result='supported_static_only')],adjacent_regressions='Actual positions/material/rig preserved and seven original masters hash-match. No moving qualification.',stopping_reason='Scoped static improvement retained; no qualified automatic art receipt. Director visual acceptance pending, two surface slots unused.')
 write('closure-knowledge-review.json',review);gate=p.check_review(R,packet,review);write('closure-knowledge-gate.json',gate);assert not gate['ready_for_review'];print('Production readiness remains BLOCKED; exact requested static progress may be displayed.')
 proposal=dict(status='PROGRESS_ONLY_NOT_ART_PROMOTION',scope='542static wrist correction',remaining_blocker='Director static acceptance, then separate moving qualification.',next_package='Initial-drop hand/shaft moving binding; preserve upper arm reference relationship, then handle hoist separately.',exit_criteria=['Continuous fist/shaft contact through initial drop.','Natural wrist and forearm direction in reference-paired full/revealing views.','No surface snap, moving join failure or regression to accepted horse/rear/tail/rein arm.'],not_admitted=True)
 write('NEXT_DROP_PACKAGE.json',proposal);C=w.Controller(R,'.runtime/factory-entry.sqlite3');receipt=C.handoff438('sikh335-supporting-appearance','method_stop',dict(outcome=b('results/grip505-surface/FINAL_STATE.json'),proposal=b('results/grip505-surface/NEXT_DROP_PACKAGE.json'),review=b('results/grip505-surface/closure-knowledge-gate.json')),'grip505-static-progress-handoff');write('HANDOFF542.json',receipt);print('Supported progress handoff retained; no production/art acceptance.')
