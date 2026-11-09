"""Package observed current evidence for pending Director judgment, not acceptance."""
import copy,json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,standing_authority528 as a
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/hoist530';O=D/'review639';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,v):
  q=O/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE',n)
  else:q.write_text(t)
  return bind(str(q.relative_to(R)))
 s=C.state(T);assert s['cycle']==639 and s['stage']=='EXECUTING';b=s['brief'];candidate=p.read_json(R,'results/hoist530/review639/candidate.json');inv=p.read_json(R,'results/hoist530/review639/inventory-report.json');samples=p.read_json(R,inv['evidence_inventory']['path'])['samples']
 assert (D/'OBSERVATIONS639.md').is_file(),'ACTUAL_REVIEW_REQUIRED'
 notes=p.read_json(R,'results/hoist530/review639/visual-notes.json')
 assert notes['all_reverse_frames_inspected']==list(range(301,377)) and notes['known_scoped_defects']==[]
 def sample(view,f,width=None):return next(x for x in samples if x['conditions']['view']==view and x['conditions']['frame']==f and (width is None or x['conditions']['width']==width))['image']
 def portrait(f):return sample('connection519_hoist_context530',f,720)
 def reverse(f):return sample('connection519_hoist_reverse530',f,512)
 def ref(f):return bind(f'results/hoist530/references/ref-{f:04d}.png')
 guard=bind('.runtime/factory-native/hoist530-c637-flag/flag530.json');criteria={x['id']:x for x in b['production_contract397']['criteria']};checks=[]
 for crit in b['diagnostic_package528']['criteria']:
  for cell in criteria[crit]['cells']:
   n=notes['cells'][crit+':'+cell];f=n['candidate_frame'];rf=n['reference_frame'];rv=n['revealing_view'];width=n.get('revealing_width')
   reference=bind(n['reference_path']) if n.get('reference_path') else ref(rf)
   checks.append(dict(criterion=crit,cell=cell,observation=n['observation'],mismatches=[],technical_status='PASS',internal_observation='NO_KNOWN_DEFECT',director_verdict='NOT_RUN',intended=portrait(f),revealing=sample(rv,f,width),reference=reference,technical=guard))
 report=dict(task=T,cycle=639,contract=p.digest(b),package=b['diagnostic_package528']['id'],candidate=candidate,criteria=b['diagnostic_package528']['criteria'],checks=checks,closed_defects=['wrist600','hoist_forward_shelf530','hoist_face_cross530'],known_scoped_defects=[],deferred_parent_scope=notes['deferred_parent_scope'],artistic_approved=False,production_approved=False,director_judgment='PENDING',contract_digest=inv['contract_digest'],changes=inv['changes'],evidence_inventory=inv['evidence_inventory'],technical_vetoes528={'flag530.json':dict(native=candidate['artifacts']['retained_native'],binding=guard)},observation_source=bind('results/hoist530/OBSERVATIONS639.md'))
 oldq=p.read_json(R,'results/head529/review625/director-queue.json');staging=copy.deepcopy(oldq['handoff527']['comparisons'])
 for x in staging:
  x.update(reference_images=[ref(516)],intended_images=[portrait(330)],revealing_images=[reverse(330)],candidate_observation=notes['staging'][x['id']],largest_mismatch='Different identity, proportions and view; no exact 3D reconstruction. Current film camera preserved.',projection_limits='Current clear rear view intentionally reveals the arm from a different side; original front reference remains mechanics authority. Human full-speed judgment is pending.')
 motion=[]
 for x in b['reference_staging527']['motion_phases']['targets']:
  f,rf={'rise':(317,498),'crest':(330,516),'recovery':(348,552),'flag':(330,516)}[x['id']]
  reveal=sample('connection519_hoist_flagReverse530',f) if x['id']=='flag' else reverse(f)
  motion.append(dict(id=x['id'],status='PASS',reference_observation=x['positive_target'],candidate_observation=notes['motion'][x['id']],largest_mismatch='Accepted native horse and original reference have different pacing; constant crest alignment preserves both clocks rather than warping either.',projection_limits='Film arm is partly occluded by horse at high rear; clear moving reverse supplements it. Numerical clocks and framewise observations do not constitute Director AV acceptance.',reference_images=[ref(rf)],intended_images=[portrait(f)],revealing_images=[reveal]))
 media=p.read_json(R,'results/hoist530/MEDIA639.json');queue=dict(status='AWAITING_DIRECTOR_WORK_PACKAGE',task=T,cycle=639,candidate=candidate,internal_review528=save('internal-observations.json',report),clips=list(media['clips'].values()),review_metadata=[bind('results/hoist530/review639/'+name+'-reviewed-metadata.json') for name in media['clips']],open_visible_defects=[],pending_human_judgments=['Reference fidelity and full-speed naturalness of rise, high carry and recovery','Physical flag response and complete command gesture','Director acceptance of exact637derivative'],handoff527=dict(purpose='candidate_review',comparisons=staging,motion_comparisons=motion),artistic_acceptance=False,production_acceptance=False)
 qb=save('director-queue.json',queue)
 with C.connect() as con:a.validate_queue(R,con,s,queue)
 if '--register' in sys.argv:
  gate=p.read_json(R,'results/hoist530/review639/knowledge-gate.json');assert gate['ready_for_review']
  save('handoff-receipt.json',C.handoff438(T,'director_review',dict(queue=qb),'hoist530-director-review639'))
  print('Registered scoped pending Director hoist/flag review; no artistic or production acceptance.')
 else:print('Validated pending Director queue locally; not yet handed off.')
