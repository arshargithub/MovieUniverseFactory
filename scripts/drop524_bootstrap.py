"""Exact524authority, source reconciliation and first read-only drop inspection."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep,production_allowance as a,production_governance as g
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/drop523-initial-side';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):
  f=D/n;f.write_text(json.dumps(x,indent=2)+'\n');return bind(str(f.relative_to(R)))
 auth=bind('results/drop523-initial-side/DIRECTOR523_524.md');s=C.state(T);assert s['cycle']==571 and s['max_corrections']==576
 prior=p.read_json(R,'results/grip521-connection-interface/FINAL_STATE.json')
 acceptance=save('ACCEPTANCE523.json',dict(decision='DIRECTOR_ACCEPTED_EXACT_CONNECTION_PROOF',human_source=auth,native=prior['native'],clip=prior['clip'],images=[prior['close']],reference=prior['reference'],prior_static=bind('results/review509-reference-audit/ACCEPTANCE.json'),frames=[276,300],scope='Exact571controlled small arc and unchanged509local form only; not new drop, hoist, whole leader or reviewer qualification.',excludes=['drop','hoist','whole_leader','reviewer_qualification']))
 b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);changes=[]
 method='Read exact accepted571 source chain, spear/butt, ground bounds and weld graph first. Then derive a reference-led forearm side-drop, preserving local fist and natural wrist. No native construction in this first inspection.'
 early='Export source276/281/288/294/300/303/306 joints and spear/ground bounds, restore frame and geometry exactly. Reference438..456 governs forearm-led lowering beside rider; ground contact and both wrist joins must be feasible before larger motion.'
 strategy='results/drop523-initial-side/STRATEGY.md';(R/strategy).write_text('# Initial side-drop523/524\n\n'+method+'\n\n'+early+'\n\n20total slots572..591; no new calls/spend. Hoist separate. Future motion must preserve accepted local fist, other arm/horse/tail/shot, inspect every intermediate frame, intended/reverse and ground contact. Larger pole movement invalidates flag cache; explicitly excluded in early arm-only diagnostics, not qualified as current. First source readback is causal evidence, not motion/artistic acceptance.\n')
 for k,v in list(b['source_bindings'].items()):
  q=bind(v['path'])
  if q!=v:changes.append(dict(before=v,after=q,reason='Reviewed522closure/status, accepted523connection and closed524read-only handler. No historical acceptance rewritten.'))
  b['source_bindings'][k]=q
 for row in src:row['binding']=bind(row['binding']['path'])
 next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
 b.update(strategy=method,early_proof=early,scope='Initial side-drop source/ground/ownership inspection before larger motion; preserve accepted grip.')
 u=b['work_unit'];u.update(phase='initial_side_drop524',cycle_window=[572,591],allowed_domains=['Read-only exact571 joints, spear/ground ownership and graph inspection; restore frame. Subsequent separately admitted forearm-led side-drop may alter support keys/rigid hand-prop transforms, never local grip form.'],frozen_domains=['All source geometry/materials, pose keys, object transforms, horse/rear/tail/other arm/camera/audio and masters. Read-only first child; no flag adoption or hoist.'])
 u['scope_decision'].update(allowance_binding=auth,rationale=method,worst_proof=early,integration_proof='Subsequent entire initial side-drop, forearm-led hand path beside body, ground strike, both joins and natural support in intended/reverse full chain; no hoist.',current_child='source_inspection',independent_judgment=early)
 u['causal_experiment'].update(unknown='What actual source chain, spear length/butt clearance and live weld ownership constrain the reference-led side-drop?',hypothesis='Exact readback separates physical reach/prop length from joint posing before authoring, preventing blind elbow rotation or underground spear.',discriminator=early,success_prediction='Native chain/prop/ground evidence permits a physically consistent bounded drop design; source untouched.',failure_prediction='Missing ownership, wrong source or changed geometry/frame rejects inspection.',failure_response='Repair exact inspection/schema inside original grant, no art or motion claim.')
 for row in b['expert_plan']['realizations'].values():row.update(method=method,early_proof=early,failure_condition='Missing source chain/ground/prop interface, changed source, or inspection treated as motion acceptance.')
 oldops={x['recipe']['path'] for x in b['production_contract397']['operations']};required={x['binding']['path'] for x in src}
 for path in oldops-required:b['source_bindings'].pop(path,None)
 recipe=save('inspectSource-recipe.json',dict(operation='nihang_patch',frame=276,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='inspect_drop524')]))
 steps=[dict(id='inspectSource',kind='proof',depends_on=[],requirements=[x['id'] for x in b['requirements']],native_recipe=recipe,native_parent=prior['native'],acceptance=early)]
 d=b['production_contract397'];d['operations']=[dict(id='inspectSource',recipe=recipe,requires=[],produces=['transport'],prerequisite_steps=[],**{'class':'control'})];d['input_proofs']=[]
 d['scope'].update(question=u['causal_experiment']['unknown'],first_operation='inspectSource',discriminator=early,changes=[dict(domain='Read-only source readback',control='No geometry/key/transform changes; prior frame restored')],success_next='Construct reference-led side-drop only after source evidence and preserved-grip prerequisite.',failure_next='Reject missing readback, correct inspection only.',evidence=dict(authority=auth,acceptance=acceptance))
 b['output_review485']={'evidence_steps':{}}
 for v in [auth,acceptance,recipe,bind(strategy),bind('src/movie_factory/adapters/blender/nihang_connection519.py'),bind('tests/test_connection519.py')]:b['source_bindings'][v['path']]=v
 rec=save('SOURCE_RECONCILIATION.json',dict(changes=changes,authority=auth,acceptance=acceptance,scope='Exact524new scope and523scoped acceptance. No stale pending field overwritten or historic method stop reset.'))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='drop524-source';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/drop523-initial-side/knowledge-task.json';save('knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief.json',b);save('steps.json',steps)
 C.revise(T,b,auth,'Director523accepts exact571connection and starts initial side-drop;524adds15to remaining5. Read-only source/ground feasibility first; original counters/history preserved.','drop524-revise572',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,reconciliation=rec,acceptance=acceptance)))
 s=C.state(T);assert s['cycle']==572 and not s['planning_artifacts']
 approval=save('ALLOWANCE.json',dict(decision='approve_additional_corrections',task=T,additional_corrections=15,prior_cycle=572,prior_max_corrections=576,director_reply='actually - approving additional 15 cycles on top of the remaining 5',question='Same original task initial side-drop,20remaining slots572..591, no new spending/calls/models.',human_source=auth,logical_window=[572,591]))
 C.route_request('drop524-allowance-entry',dict(text='Apply exact524fifteen additional slots to original initial-drop task, retaining existingfive.',operations=['code','document'],amendment_task=T,authority=approval,rationale='Finite untouched-plan allowance amendment only.'))
 a.extend(C,T,'drop524-allowance-entry',approval,'drop524-extend-fifteen')
 for node in ['release01','trailer01','nihang-form','leader-finish429']:
  with C.connect() as con:z=g.snapshot(con)
  old=z['nodes'][node]['limit'];ap=save('allocation-'+node+'.json',dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=old+15,human_source=auth,reason='524adds15, original existing5preserved.'))
  C.governance(T,'allocation',dict(node=node,limit=old+15,authority=ap),'drop524-cap-'+node)
 C.route_request('drop524-entry',p.read_json(R,'results/drop523-initial-side/request.json'),T)
 save('ENTRY_STATE.json',dict(cycle=C.state(T)['cycle'],max_corrections=C.state(T)['max_corrections'],task_allocation_pending='Add15after firstGroundingreservation; first572uses existingfive.',native_run=False))
 print('572read-only source plan; max591; full production continuation registered; no native work yet.')
