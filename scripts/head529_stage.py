"""Main-chat serial plan stages for the existing finite head-facing package."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,production_contracts as pc,production_governance as gov,planning_pipeline as pp
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/head529';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 s=C.state(T);N=s['cycle'];E=D/f'c{N}';b=p.read_json(R,str((E/'brief.json').relative_to(R)));steps=p.read_json(R,str((E/'steps.json').relative_to(R)));bind=lambda q:dict(path=q,sha256=p.file_hash(R/q));auth=bind('results/head529/DIRECTOR529.md')
 def save(n,v):
  q=E/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE_STAGE',n)
  else:q.write_text(t)
 with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);old=z['reviews'].get(T,{})
 C.governance(T,'scope_review',dict(task=T,decision=b['production_contract397']['scope']['decision'],diagnostic=b['production_contract397']['scope'],effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=steps[0]['id'],next_operation_binding=b['production_contract397']['operations'][0]),f'head529-scope{N}')
 ex=copy.deepcopy(p.read_json(R,'results/grip521-connection-interface/c571/EXCEPTION571.json'));ex['human_source']=auth;ex['assignment'].update(limit=1,expiry=f'End{N}exact head-facing proof; no automatic variants or retired hand fitting.',recipes=[p.digest(p.read_json(R,x['native_recipe']['path'])) for x in steps],scope='529head-to-torso facing, necessary carried head artifacts and actual bounded evidence only. Approved616grip/drop/horse and all non-head work frozen.',reason='529explicit head-facing correction before hoist, inside original602..626grant. Not a generic renewal of failed anatomical hand/chest crafting.',evidence=dict(authority=auth,acceptance=bind('results/head529/ACCEPTANCE529.json'),strategy=bind('results/head529/STRATEGY529.md')))
 save('EXCEPTION.json',ex);C.governance(T,'exception',dict(authority=bind(str((E/'EXCEPTION.json').relative_to(R))),assignment=ex['assignment']),f'head529-exact{N}')
 load=lambda n:copy.deepcopy(p.read_json(R,'results/wrist528/619-'+n+'.json')['artifact'])
 g,der,st=[load(x) for x in ['grounding','deriving','strategizing']];sources={x['id']:x for x in s['direction']['context_sources']}
 g.update(reconciliation='529acceptance preserves exact528grip/drop/rearing and supersedes independent527head-to-bike aim. Same task/finite authority; head yaw, neck skin and17owners are the only current change. Whole leader/hoist/flag remain unfinished.',reference_readiness=b['reference_readiness'],reference_staging527={k:b['reference_staging527'][k] for k in ['references','body_frame','motion_phases']})
 g['uses']={i:dict(disposition='apply' if x['required'] else 'context_only',reason='Current529explicit head-facing change controls this scope; earlier source roles/statuses remain with their exact exclusions.',implication='Freeze accepted616components; original video grounds facing/support and actual three-view/native controls must reject head/neck/attachment regressions.') for i,x in sources.items()}
 packet=p.task_packet(R,p.read_json(R,b['knowledge_task']));g['knowledge_uses']={o['id']:'Apply source-backed obligation within the head/neck-facing micro-task; preserve approved grip/drop/rearing and pending whole-leader/AVscope. Actual source-bound views/guards, not generic acceptance.' for o in packet['obligations']}
 for name in ['anatomy','motion','au_deformation','au_performance','posed_interface528','native_precision528']:
  g['knowledge_uses'][name]='Check actual anatomical head/shoulder axes, neck skin,17carried head owners, full evaluated non-head blast radius and real entry/exit. Separate numeric/roundoff transport from reference-grounded naturalness and Director AV.'
 der.update(requirements=b['requirements'],beats=b['expert_plan']['beats'],derivations={i:{k:v[k] for k in pp.DERIVATION_FIELDS} for i,v in b['expert_plan']['realizations'].items()},reference_readiness=b['reference_readiness'],reference_mapping=b['reference_mapping'],knowledge_mapping=b['knowledge_mapping'],reference_staging527=b['reference_staging527'])
 der['context_mapping']={i:dict(requirements=[x['id'] for x in b['requirements']],reason='Apply retained source boundaries plus529head-facing supersession; no previous accepted component or known parent failure is silently dropped.') for i in sources}
 st.update(brief=b,steps=steps,method_choice=dict(chosen=b['strategy'],alternatives='Camera-only change hides the mismatch; rotating torso would disturb accepted arm/drop contacts; clearing head/neck keys destroys existing inclination/performance. A bounded head-yaw plus true carried-head delta is the first discriminating method.',evidence_status='hypothesis',discriminating_test=b['early_proof']),resource_scope=f'Same task and602..626finite grant, current{N}; one worker, Sol6.1High, no added calls/spend. Early four-pose proof before dense renders.',replan_triggers='Wrong shoulder/face axis sign, neck shape failure, any frozen owner/arm/hand/horse change or detached face/turban stops this target and returns to causal head/neck scope.')
 for stage,artifact in [('GROUNDING',g),('DERIVING',der),('STRATEGIZING',st)]:
  s=C.state(T)
  if s['stage']!='BRIEFING' or s.get('planning_step')!=stage:continue
  q=pc.expand_packet402(C.packet(T));response=dict(input_digest=q['planning_input_digest'],outcome='complete',artifact=artifact);save(stage.lower()+'.json',response);C.submit(T,q['actor'],q['ticket'],response,f'head529-{N}-'+stage.lower())
 print(C.state(T)['stage'],C.state(T).get('planning_step'),'remaining',C.governance_status(T)['remaining'])
