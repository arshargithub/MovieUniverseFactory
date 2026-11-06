"""Failed-progress audit, never a production-readiness waiver."""
from pathlib import Path
import copy,json
from movie_factory import production_knowledge as p
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip504-surface';write=lambda n,v:(D/n).write_text(json.dumps(v,indent=2)+'\n');bind=lambda x:dict(path=x,sha256=p.file_hash(R/x))
with scope():
 task=copy.deepcopy(p.read_json(R,'results/grip504-surface/c534/knowledge-task.json'));changes=[]
 allowed={'docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json','results/grip494-native/review/index.html','src/movie_factory/adapters/blender/nihang_grip_join503.py'}
 for path,old in task['inputs'].items():
  h=p.file_hash(R/path)
  if h!=old:
   assert path in allowed,('UNREVIEWED',path);changes.append(dict(path=path,before=old,after=h,reason='Reviewed504status/events/gallery reflect actual534progress and surface failure. No code rollback;534helper remains active. Original failed sources/logs preserved. No new native/art authority.'));task['inputs'][path]=h
 task.update(id='grip504-failed-progress-audit',phase='planning',intent='Close exhausted530..534grant; show534static wrist progress and actual remaining lighter surface patch. No production admission.',open_decisions=['Any native work beyond534requires a new scoped Director grant.'],execution_authority=dict(source='results/grip504-surface/DIRECTOR504.md',scope='Exhausted at534; no new native authoring.'))
 for path in ['results/grip504-surface/FINAL_STATE.json','results/grip504-surface/C534_CLOSURE_REVIEW.md','results/grip504-surface/LEARNINGS.md','results/grip504-surface/PROTECTED504.json','results/grip504-surface/GALLERY_HTTP_VERIFIED.json']:
  task['inputs'][path]=p.file_hash(R/path)
 write('CLOSURE_SOURCE_RECONCILIATION.json',changes);write('closure-knowledge-task.json',task);packet=p.task_packet(R,task);write('closure-knowledge-packet.json',packet)
 observations={'authority':'Director504five logical slots530..534exhausted; no extra native work. Original task/history unchanged.',
 'stopping':'Actual native534outcome is in review. No free retries, automatic renewal or use of backend535slack.',
 'versioning':'Seven protected originals hash-match. Failures and actual renders retained, no overwrite or art promotion.',
 'economics':'Actual canonical job envelopes/worker elapsed retained. No new spend or model calls. Root tokens/neteffort and initial capture gap unknown.',
 'representation':'Actual physical-source compact fist preserved. Static frame276wrist trial does not qualify animation.',
 'reuse_envelope':'No motion/drop/hoist binding. Frozen horse/rear/otherarm unchanged.',
 'rights':'Existing institutionalCC0source with exact hash, no new external source/provider/upload.',
 'current_state':'504actual outcome and best render retained. SolHigh unchanged; no new hand-reviewer qualification.',
 'strategy':'ActualUVrole report falsified531hypothesis;532/533foldguards withheld bridge;534angular ruled proof follows saved geometry diagnosis.',
 'anticipation':'Reverse wrist view veto retained. Tests never replace actual render or hand-art qualification.',
 'au_reference':'Anatomical positive roles retained, no identity/style copying or motion-reference qualification inferred.',
 'sikh_scope':'Leader static spear hand/wrist only; horse/tail/rear/world/camera/audio frozen.'}
 failures={'construction_interfaces':'Static wrist outcome remains unaccepted; exact final defect/native failure in C534_REVIEW.',
 'visual_gate':'No qualified autonomous hand reviewer or Director acceptance; no production readiness.',
 'anatomy':'Static grip/wrist is not artistically qualified by technical guards.',
 'look':'Exact rendered surface outcome requires Director acceptance; no art PASS.',
 'au_surface':'Actual final review, not tests, governs surface finding.'}
 ev=[bind('results/grip504-surface/FINAL_STATE.json'),bind('results/grip504-surface/C534_CLOSURE_REVIEW.md')]
 checks=[]
 for o in packet['obligations']:
  i=o['id'];checks.append(dict(id=i,kind=o['check_kind'],status='PASS' if i in observations else 'FAIL' if i in failures else 'NOT_RUN',observation=observations.get(i,failures.get(i,'Frozen/outside static progress scope or unqualified; no new whole-scene, motion or humanAV judgment.')),action_taken='Retain exact scope and history, stop native work, display failed progress and concrete finite proposal only.',evidence=ev))
 review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Wrist bridge is natural and continuous.',observation='See exact534review; automated art reviewer remains unqualified.',response='Retain best actual render and explicit failures, no native renewal or art promotion.',result='unresolved')],adjacent_regressions='Protected originals hash-match; actual per-trial guards retained, no moving qualification.',stopping_reason='Five-slot grant boundary. No artist acceptance or free retry.')
 write('closure-knowledge-review.json',review);gate=p.check_review(R,packet,review);write('closure-knowledge-gate.json',gate);assert not gate['ready_for_review'];print('Production readiness remains BLOCKED; explicit failed progress only.')
