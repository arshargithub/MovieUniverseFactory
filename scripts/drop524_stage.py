"""Main-chat authored staged inspection plan; no model calls."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,production_contracts as pc,production_governance as gov,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/drop523-initial-side';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
 s=C.state(T);N=s['cycle'];b=p.read_json(R,'results/drop523-initial-side/'+(f'brief{N}.json' if N>=575 else 'brief.json'));steps=p.read_json(R,'results/drop523-initial-side/'+(f'steps{N}.json' if N>=575 else 'steps.json'));first=steps[0]['id'];auth=bind('results/drop523-initial-side/DIRECTOR523_524.md')
 with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);old=z['reviews'].get(T,{})
 C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=b['production_contract397']['scope'],effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=first,next_operation_binding=b['production_contract397']['operations'][0]),f'drop524-scope{N}')
 ex=p.read_json(R,'results/grip521-connection-interface/c571/EXCEPTION571.json');ex['assignment'].update(limit=1,expiry='End572read-only accepted571source inspection; no anatomy or automatic variants.',recipes=[p.digest(p.read_json(R,x['native_recipe']['path'])) for x in steps],scope='Exact523approved connection source ownership, spear and ground inspection for new524side-drop.',reason='New explicit Director initial side-drop work, preserving broad-grasp failures and history.',evidence=dict(authority=auth,acceptance=bind('results/drop523-initial-side/ACCEPTANCE523.json')));
 if N>=575:ex['assignment'].update(expiry=f'End{N}exact initial side-drop trial and dependent diagnostics; no automatic variants.',scope='524reference initial side-drop only; exact accepted523local hand, all other motion frozen.',reason='Director523/524explicit initial-drop grant. Actual574source readback grounds bridge endpoint posing and larger forearm descent; no generic broad anatomy restart.')
 save(f'EXCEPTION{N}.json',ex);C.governance(T,'exception',dict(authority=bind(f'results/drop523-initial-side/EXCEPTION{N}.json'),assignment=ex['assignment']),f'drop524-exact{N}')
 load=lambda name:copy.deepcopy(p.read_json(R,'results/grip508-wrist-alignment/c556/'+name+'.json')['artifact'])
 g,der,st=[load(n) for n in ['grounding','deriving','strategizing']];sources={x['id']:x for x in s['direction']['context_sources']}
 g['uses']={i:dict(disposition='apply' if x['required'] else 'context_only',reason='Preserve original source role/status; new524scoped drop authority supersedes old current-scope messages.',implication='Exact571human-approved small connection form retained; no old broad grasp fitting, motion or art declaration renewed.') for i,x in sources.items()}
 g['reconciliation']='523accepted exact571small connection and local509form;524adds15to existing5(572..591). First read actual chain/pole/ground before a reference-led elbow drop beside rider. Reference governs motion, not exact3Dangles or identity/style. Inspect both joins and normal/flag dependency before larger trajectory. No new calls/spend/escalation.'
 g['reference_readiness']=b['reference_readiness'];packet=p.task_packet(R,p.read_json(R,b['knowledge_task']));g['knowledge_uses']={o['id']:'Apply original obligation to frozen grip, reference-led arm drop, actual physical interfaces, source preservation and no false artistic acceptance. Source readback is not motion.' for o in packet['obligations']}
 der.update(requirements=b['requirements'],beats=b['expert_plan']['beats'],derivations={i:{k:v[k] for k in __import__('movie_factory.planning_pipeline',fromlist=['DERIVATION_FIELDS']).DERIVATION_FIELDS} for i,v in b['expert_plan']['realizations'].items()},reference_readiness=b['reference_readiness'],reference_mapping=b['reference_mapping'],knowledge_mapping=b['knowledge_mapping'])
 der['context_mapping']={i:dict(requirements=[x['id'] for x in b['requirements']],reason='Retained source constraints and failed joint templates govern source/physical-interface inspection before new drop.') for i in sources}
 st.update(brief=b,steps=steps,method_choice=dict(chosen=b['strategy'],alternatives='Blind large elbow rotation can drive the pole through ground, reopen a spatial seam or retain wrist twist. New digit fitting destroys accepted form.',evidence_status='hypothesis',discriminating_test=b['early_proof']),resource_scope='20total524slots572..591, source inspection572first, one worker, no spend/calls/models.',replan_triggers='Unexpected shaft reach, wrong ownership or nonrestored source: repair diagnosis before motion. Two ineffective interventions trigger causal reassessment.')
 if N>=575:
  g['reconciliation']='523accepted exact571connection input form;52420remaining slots572..591. Actual574readback grounds first side-drop: forearm-led descent beside rider, preserved fist/prop relation, posed proximal/distal wrist bridge and moving weld selection. Reference438..462motion only; no exact3Dangle inference. Low pose/ground/contact first, full31frames intended/reverse afterward. Hoist/flag finish separate; no calls/spend/models.'
  for x in g['uses'].values():x['implication']='Apply original scope/failures to actual initial-drop animation; exact local hand preserved, both wrist joins and natural whole arm must survive larger motion. Historical small arc/transport is not drop acceptance.'
  st['resource_scope']=f'Original52420slot grant through591, current{N}initial-drop proof. One native worker, no calls/spend/model escalation.'
  st['method_choice'].update(alternatives='Rigid bridge would crack at the forearm when wrist compensates; broad digit fitting would discard accepted form. Actual proximal/donor interpolation handles the affected interface. If pole/ground or support fails, diagnose actual endpoint instead of accepting it.')
 for stage,artifact in [('GROUNDING',g),('DERIVING',der),('STRATEGIZING',st)]:
  s=C.state(T)
  if s['stage']!='BRIEFING' or s.get('planning_step')!=stage:continue
  q=pc.expand_packet402(C.packet(T));response=dict(input_digest=q['planning_input_digest'],outcome='complete',artifact=artifact);save(stage.lower()+'.json',response);C.submit(T,q['actor'],q['ticket'],response,f'drop524-{N}-'+stage.lower())
  if stage=='GROUNDING' and N==572:
   with C.connect() as con:z=gov.snapshot(con)
   old=z['tasks'][T]['remaining_allocation'];assert old==299
   ap=dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=314,human_source=auth,reason='After572reservation:295spent+19remaining=314.524adds15to existing5, no slot refund/reset.');save('task-allocation.json',ap);C.governance(T,'task_allocation',dict(task=T,allocation=314,authority=bind('results/drop523-initial-side/task-allocation.json')),'drop524-task-allocation')
 print(C.state(T)['stage'],C.state(T).get('planning_step'),C.governance_status(T)['remaining'])
