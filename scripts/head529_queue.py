"""Package main-chat observations; pending Director judgment, never art acceptance."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,standing_authority528 as a
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/head529';O=D/'review625';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,v):
  q=O/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE',n)
  else:q.write_text(t)
  return bind(str(q.relative_to(R)))
 s=C.state(T);assert s['cycle']==625 and s['stage']=='EXECUTING';b=s['brief'];candidate=p.read_json(R,'results/head529/review625/candidate.json');inv=p.read_json(R,'results/head529/review625/inventory-report.json');samples=p.read_json(R,inv['evidence_inventory']['path'])['samples']
 def sample(view,f,width=640):return next(x for x in samples if x['conditions']['view']==view and x['conditions']['frame']==f and x['conditions']['width']==width)['image']
 def portrait(f):return sample('connection519_audit_handles527',f,720)
 def matched(f):return sample('connection519_stage_reference',f)
 def reverse(f):return sample('connection519_stage_reverse',f)
 def ref(f):return bind(f'results/wrist528/media617/reference/ref-{f:04d}.png')
 guard=bind('.runtime/factory-native/head529-c624-headAlign/head529.json');old=p.read_json(R,'results/wrist528/review619/internal-observations.json');prior={(x['criterion'],x['cell']):x for x in old['checks']};criteria={x['id']:x for x in b['production_contract397']['criteria']}
 head='Actual matched/reverse and torso-front276/286/296/301show the face directed with the chest rather than529reopened independent bike-head aim. Nose/eye line, beard and turban follow the same head; neck retains source inclination without a new kink, detached facial owner or visible shoulder distortion. Dense26frame matched/reverse and74frame portrait context show connected pose transitions framewise.140frame guard verifies non-head pose/contact/horse preservation; residual source skin response is explicitly measured rather than called exact skin freeze. Full-speed fluidity remains Director-pending.'
 preservation='624actual140frame guard preserves raw mesh/material/UV, all non-head bone matrices, evaluated accepted hand and protected hand/bridge/shaft world owners and horse.17head owners follow actual head delta. Tiny outside-neck source skin response is bounded at0.153pixel in closest640/.82profile; original111roundoffFAILframes remain documented. Actual revealing views show no new neck/shoulder distortion; numeric checks do not qualify naturalness.'
 ownership='Actual616before/624after readbacks cover body/head attachments, accepted hand, wrist bridge, shaft and horse. Only body/head pose owner changes; all four frozen owners match. Actual job/source/frame/profile evidence is bound per sample. Read-only render aliases do not create accepted masters.'
 checks=[]
 phaseframes={'carry':(276,438),'descent':(286,450),'plant':(296,463),'exit':(301,469)}
 for crit in b['diagnostic_package528']['criteria']:
  for cell in criteria[crit]['cells']:
   phase=next((x for x in phaseframes if cell.endswith('_'+x)),None);f,rf=phaseframes.get(phase,(296,463));ob=head if crit=='head529' or cell=='staging_attention' else preservation if crit=='preservation' else ownership if crit=='ownership455' else prior[(crit,cell)]['observation']+' Current624matched/reverse and real portrait evidence rechecked this approved component under the isolated head correction; no new scoped regression observed.'
   revealing=sample('connection519_headTorso529',f) if crit=='head529' else reverse(f)
   checks.append(dict(criterion=crit,cell=cell,observation=ob,mismatches=[],technical_status='PASS',internal_observation='NO_KNOWN_DEFECT',director_verdict='NOT_RUN',intended=portrait(f),revealing=revealing,reference=ref(rf),technical=guard))
 report=dict(task=T,cycle=625,contract=p.digest(b),package=b['diagnostic_package528']['id'],candidate=candidate,criteria=b['diagnostic_package528']['criteria'],checks=checks,closed_defects=[x['id'] for x in b['output_review485']['blocking_defects'] if x['criterion'] in b['diagnostic_package528']['criteria']],known_scoped_defects=[],deferred_parent_scope=['Later spear hoist/flag permission performance','Whole leader/crowd appearance and performance','Previously tolerated hand surface and upper-arm issues outside head scope','Stand-in protagonist, environment, sound and full sequence approval'],artistic_approved=False,production_approved=False,director_judgment='PENDING',contract_digest=inv['contract_digest'],changes=inv['changes'],evidence_inventory=inv['evidence_inventory'],technical_vetoes528={'head529.json':dict(native=candidate['artifacts']['retained_native'],binding=guard)},observation_source=bind('results/head529/OBSERVATIONS625.md'))
 oldq=p.read_json(R,'results/wrist528/review619/director-queue.json');staging=copy.deepcopy(oldq['handoff527']['comparisons']);motion=copy.deepcopy(oldq['handoff527']['motion_comparisons'])
 for x in staging+motion:
  f,rf=phaseframes.get(x['id'],(296,463));x.update(reference_images=[ref(rf)],intended_images=[portrait(f)],revealing_images=[reverse(f),matched(f)])
  if x['id']=='directed_attention':x.update(candidate_observation=head,largest_mismatch='529explicit head-with-torso direction supersedes527independent head-to-bike aim; exact reference eye tracking is not reconstructed.')
  elif x['id'] in phaseframes:x['candidate_observation']+=' Approved drop action is preserved in624; head now coherently faces the torso. Full-speed judgment pending.'
 motion.append(dict(id='head_facing529',status='PASS',reference_observation='Original mounted reference has coherent head/torso presentation during side lowering;529explicitly requests matching facing.',candidate_observation=head,largest_mismatch='Different identity/body proportions and source camera; no exact eye-direction reconstruction.',projection_limits='Complementary torso-front/reverse checks support the matched view; portrait alone is distant before294. Still-frame judgments do not qualify full-speed fluidity.',reference_images=[ref(463)],intended_images=[portrait(296)],revealing_images=[sample('connection519_headTorso529',296),reverse(296),matched(296)]))
 queue=dict(status='AWAITING_DIRECTOR_WORK_PACKAGE',task=T,cycle=625,candidate=candidate,internal_review528=save('internal-observations.json',report),clips=[candidate['artifacts'][x] for x in ['pair','reverse','portrait']],review_metadata=[bind('results/head529/media625/'+x+'-review.metadata.json') for x in ['pair','reverse','portrait']],open_visible_defects=[],pending_human_judgments=['Head/torso facing and naturalness through approved drop','Full-speed continuity and timing','Director acceptance of exact head-facing derivative'],handoff527=dict(purpose='candidate_review',comparisons=staging,motion_comparisons=motion),artistic_acceptance=False,production_acceptance=False)
 qb=save('director-queue.json',queue)
 with C.connect() as con:a.validate_queue(R,con,s,queue)
 save('handoff-receipt.json',C.handoff438(T,'director_review',dict(queue=qb),'head529-director-review625'));print('Evidence-complete pending Director head-facing review registered; no art or production acceptance.')
