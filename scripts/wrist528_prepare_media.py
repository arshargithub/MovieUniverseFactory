"""Same-task read-only dense initial-drop/reference and real-handle proof."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();D=R/'results/wrist528';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 def bind(q):return dict(path=q,sha256=p.file_hash(R/q))
 def save(n,v):
  q=E/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t,('IMMUTABLE_OUTPUT',n)
  else:q.write_text(t)
  return bind(str(q.relative_to(R)))
 s=C.state(T);N=s['cycle']+1;assert N<=626;E=D/f'c{N}-media';E.mkdir(exist_ok=True)
 b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/standing528/DIRECTOR528.md');parent=bind('.runtime/factory-native/wrist528-c616-boundaryOwner/scene.blend')
 b['strategy']='Acquire exact616dense initial-drop and real252..325handles at24fps after actual616boundary inspection. Same native parent for every camera; no authoring or source promotion. Compare original mirrored motion authority at declared phase landmarks, raw accepted hand form and actual film/revealing views. Later hoist/flag performance remains unqualified.'
 b['early_proof']='All26matched/reverse drop frames, actual74frame film and matched handles, existing clasp camera controls276/288/300plus301and elevated low-wrist controls. Inspect whole scope, all known defects and neighboring interfaces before any pending Director work-package queue. No static-image motion PASS.'
 b['work_unit'].update(id='wrist528-initial-drop-evidence',primary_outcome=b['intent'],operations=['nihang_save','nihang_frames'])
 b['work_unit']['allowed_domains']=['Read-only bounded evidence cameras, saved source616and media assembly only.']
 b['work_unit']['frozen_domains']=['Every native pose, geometry, material, contact/cloth/prop and camera source key, accepted masters and horse/rearing/tail.']
 b['work_unit']['causal_experiment'].update(unknown='Do actual616wrist/drop and phase interfaces satisfy original positive targets in revealing and intended views?',hypothesis='Source-bound dense evidence can distinguish the retained attachment/pose repairs from a contact-only false pass.',discriminator=b['early_proof'],success_prediction='No known scoped wrist/grip/arm/owner/temporal failure in paired phase evidence; actual AVand Director acceptance remain pending.',failure_prediction='Any hidden or mismatched phase, new artifact or interface break withholds readiness.',failure_response='Repair the exact affected phase under remaining original grant; never promote technical preservation alone.')
 b['work_unit']['scope_decision'].update(rationale=b['strategy'],worst_proof='Plant/exit and real boundaries first, then all chronological frames.',integration_proof=b['early_proof'],independent_judgment='Original reference and accepted source form, not the last rejected candidate.')
 b['reference_staging527']['staging']['stage']='preservation_only'
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])
 specs=[]
 for prefix,view,lo,hi in [('dense','connection519_audit_reference527',252,326),('film','connection519_audit_handles527',252,326),('reverse','connection519_stage_reverse',276,302)]:
  for i,start in enumerate(range(lo,hi,16)):specs.append((prefix+str(i),view,list(range(start,min(start+16,hi)))))
 for name,view in [('palmar','connection519_palmar'),('dorsal','connection519_dorsal'),('axial','connection519_axial'),('shotMedium','connection519_shotMedium')]:specs.append((name,view,[276,288,300,301]))
 for name,view in [('palmHigh','connection519_palm_high528'),('palmQuarter','connection519_palm_quarter528')]:specs.append((name,view,[276,286,296,301]))
 rb=save(f'source-recipe{N}.json',dict(operation='nihang_save',frame=276,width=640,height=640,samples=4))
 steps=[dict(id='sourceRead',kind='proof',depends_on=[],requirements=[r['id'] for r in b['requirements']],native_recipe=rb,native_parent=parent,acceptance='Exact source616read-only save/reopen, no art or motion qualification.')]
 for name,view,frames in specs:
  rb=save(f'{name}-recipe{N}.json',dict(operation='nihang_frames',frame=frames[0],frames=frames,view=view,width=640,height=640,samples=4))
  steps.append(dict(id=name,kind='proof',depends_on=['sourceRead'],requirements=[r['id'] for r in b['requirements']],native_recipe=rb,acceptance=b['early_proof']))
 d=b['production_contract397'];d.update(input_proofs=[],operations=[dict(id=x['id'],recipe=x['native_recipe'],requires=[] if i==0 else ['transport'],produces=['transport'],prerequisite_steps=[] if i==0 else ['sourceRead'],**{'class':'control'}) for i,x in enumerate(steps)])
 d['scope'].update(decision='change_method',first_operation=steps[0]['id'],question=b['work_unit']['causal_experiment']['unknown'],discriminator=b['early_proof'],changes=[dict(domain='Read-only actual scoped evidence',control='Exact616source for all views; no pose, mesh or source changes.')],smaller_proof='Actual616boundary images already inspected before this dense proof.',success_next='Pending Director queue only after complete actual internal scoped comparisons.',failure_next='Repair exact failed phase; no false art/motion acceptance.')
 b['output_review485']={'evidence_steps':{x['id']:dict(criteria=['leader','grasp_form475'],role='progress') for x in steps}}
 for q in [parent,bind('.runtime/factory-native/wrist528-c616-boundaryOwner/ownership528.json'),bind('results/wrist528/OBSERVATIONS616.md')]+[x['native_recipe'] for x in steps]:b['source_bindings'][q['path']]=q
 for v in b['source_bindings'].values():assert p.file_hash(R/v['path'])==v['sha256'],('UNREVIEWED_DRIFT',v['path'])
 kt=copy.deepcopy(p.read_json(R,b['knowledge_task']));kt['id']=f'wrist528-c{N}';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp=save(f'knowledge-task{N}.json',kt)['path'];packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save(f'knowledge-packet{N}.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 cap=p.read_json(R,s['direction']['context_expansion528']['path']);cap['sources_digest']=p.digest(src);cap['selection_review']='Original required excerpts and statuses preserved; control task binding only.';capb=save(f'CONTEXT{N}.json',cap)
 pp.source_context(R,dict(context_sources=src,context_expansion528=capb));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save(f'brief{N}.json',b);save(f'steps{N}.json',steps)
 for name,value in [(f'brief{N}.json',b),(f'steps{N}.json',steps)]:
  target=D/name;text=json.dumps(value,indent=2)+'\n'
  if target.exists():assert target.read_text()==text,('IMMUTABLE_PLAN',name)
  else:target.write_text(text)
 C.revise(T,b,auth,b['strategy'],f'wrist528-revise{N}',grounding=dict(context_sources=src,context_expansion528=capb,reason=b['strategy'],evidence=dict(authority=auth,parent=parent)))
 print('Prepared dense evidence',N,len(steps),'steps; unchanged616source.')
