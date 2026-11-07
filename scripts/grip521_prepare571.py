"""One localized weld correction; no source geometry/sculpt changes."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,expert_planning as ep,planning_pipeline as pp,director_acceptance519 as accepted
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();T='sikh335-supporting-appearance';D=R/'results/grip521-connection-interface/c571';D.mkdir(exist_ok=True);C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):
  f=D/n;f.write_text(json.dumps(x,indent=2)+'\n');return bind(str(f.relative_to(R)))
 s=C.state(T);assert s['cycle']==570;b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/grip521-connection-interface/DIRECTOR521.md');source=bind('.runtime/factory-native/grip508-c556-gripTarget/scene.blend')
 method='Preserve the original broad1e-5weld. Add a second3e-5merge selected only by source-proven proximal forearm/bridge rim tags selected in the actual evaluated prejoin domain with per-frame topology/UV identity checks. Keep hand geometry and all source coordinates fixed. Retain zero-open-edge and final-fist/outside-wrist counterfactual guards at all25frames.'
 early='All25frames must have zero local open edges, exact hand/bridge/body source coordinates, unchanged other bones, final-fist nearest-surface and bidirectional outside-wrist differences<=1e-5m. Check300reverse/palm/back before dense intended/reverse playback; matched static276source remains form authority. No whole drop/hoist or flag qualification.'
 strategy='results/grip521-connection-interface/c571/STRATEGY.md';(R/strategy).write_text('#568 local weld trial\n\n'+method+'\n\n'+early+'\n')
 changes=[]
 for key,old in list(b['source_bindings'].items()):
  new=bind(old['path'])
  if old!=new:changes.append(dict(before=old,after=new,reason='Reviewed521single weld-setting handler and frozen-surface guards; actual567cause evidence now available.'))
  b['source_bindings'][key]=new
 for row in src:row['binding']=bind(row['binding']['path'])
 next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
 b.update(strategy=method,early_proof=early,scope='Complete small moving-grip connection276..300with a localized post-deformation weld correction only.')
 u=b['work_unit'];u.update(phase='connection521_weld',allowed_domains=['Five left support-bone proof keys and accepted hand/bridge/shaft/collar transforms within276..300; add only source-proven proximal rim selection tags on body/bridge and a second localized3e-5merge. Original broad weld remains unchanged. No source coordinates, materials, hand attributes or other actor domains change.'])
 u['scope_decision'].update(rationale=method,worst_proof=early,integration_proof='Actual full25frame intended/reverse connection proof with frame metadata; no source pre-roll or full gesture/flag adoption.')
 u['causal_experiment'].update(unknown='Will a bounded local weld tolerance restore exact moving connectivity while final fist and frozen surfaces remain unchanged?',hypothesis='568proved a broad larger-distance weld closes the seam but violates fist preservation. Source-proven proximal rim tags should isolate the repair from all finger geometry while retaining the original broad join.',discriminator=early,success_prediction='All25frame strict guards pass and revealing/intended images retain the accepted form and credible support.',failure_prediction='Any open local edge, source change or measured final fist/outside-wrist error>1e-5m rejects the trial.',failure_response='Inspect the actual failed interface/guard before another bounded variant; no blind tolerance escalation or sculpting.')
 for row in b['expert_plan']['realizations'].values():row.update(method=method,early_proof=early,failure_condition='Open seam or visible deformation; changed source form/other bones/frozen surfaces; missed intermediate frame; numerical transport presented as artistic acceptance.')
 oldops={x['recipe']['path'] for x in b['production_contract397']['operations']};required={x['binding']['path'] for x in src}
 for path in oldops-required:b['source_bindings'].pop(path,None)
 cases=[('carryConnection',None,[276]),('endpoint','connection519_chain_reverse',[300]),('palm','connection519_palmar',[276,300]),('back','connection519_dorsal',[276,300]),('reverseA','connection519_chain_reverse',list(range(276,292))),('reverseB','connection519_chain_reverse',list(range(292,301))),('filmA','connection519_shotMedium',list(range(276,292))),('filmB','connection519_shotMedium',list(range(292,301)))]
 steps=[];ops=[]
 for name,view,frames in cases:
  dep=[] if name=='carryConnection' else ['carryConnection'];recipe=dict(operation='nihang_patch' if not dep else 'nihang_frames',frame=frames[0],width=640,height=640,samples=4)
  if not dep:recipe['edits']=[dict(kind='mounted_connection519',target='mounted leader',phase='carry_rim521')]
  else:recipe.update(view=view,frames=frames)
  rb=save(name+'-recipe.json',recipe);step=dict(id=name,kind='proof',depends_on=dep,requirements=[r['id'] for r in b['requirements']],native_recipe=rb,acceptance=early)
  if not dep:step['native_parent']=source
  steps.append(step);ops.append(dict(id=name,recipe=rb,requires=['transport'] if dep else ['target_form'],produces=['transport'],prerequisite_steps=dep,**{'class':'control' if dep else 'binding'}));b['source_bindings'][rb['path']]=rb
 d=b['production_contract397'];d['operations']=ops;d['input_proofs']=[dict(id=accepted.ID,kind='target_form',conditions=accepted.CONDITIONS,artifact=source,director_acceptance519=bind(accepted.RECORD),consumer_steps=['carryConnection'])];d['scope'].update(question=u['causal_experiment']['unknown'],first_operation='carryConnection',discriminator=early,changes=[dict(domain='Existing localized wrist weld only',control='Only proximal forearm/bridge rim tags feed second3e-5merge; original broad1e-5weld unchanged, zero-edge/frozen-surface guards unchanged')],success_next='Exact bounded connection Director review; initial drop/hoist remains separate.',failure_next='Reject actual failed guard/view, inspect causal interface within remaining521grant.')
 b['output_review485']={'evidence_steps':{x['id']:dict(criteria=['leader','grasp_form475'],role='intended' if x['id'].startswith('film') else 'revealing') for x in steps if x['id']!='carryConnection'}}
 extras=[strategy,'results/grip521-connection-interface/c567/DIAGNOSIS.md','results/grip521-connection-interface/EVALUATED_RIM_REVIEW.md','results/grip521-connection-interface/evaluated-rim-tests.log','src/movie_factory/adapters/blender/nihang_connection519.py','tests/test_connection519.py','results/grip521-connection-interface/c568/TRIAL_RESULT.md','results/grip521-connection-interface/c569/MAPPING_FAILURE.md','results/grip521-connection-interface/c570/PREDISPATCH_REJECTION.json','.runtime/factory-native/grip521-c567-diagnoseConnection/connection521-diagnostic.json']
 for path in extras:b['source_bindings'][path]=bind(path)
 rec=save('SOURCE_RECONCILIATION.json',dict(changes=changes,scope='Source/criteria preserved. Remove only unused preceding diagnostic recipe duplicates from new flat binding list; original567plan/evidence retained. Add exact weld trial and actual cause controls.'))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='grip521-c571';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp=str(D.relative_to(R)/'knowledge-task.json');save('knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief.json',b);save('steps.json',steps)
 C.revise(T,b,auth,'567actual geometry/images localize300failure to near-coincident forearm/bridge endpoints. Proximal-rim-only local-weld trial retains strict connectivity and adds final-surface blast-radius controls; no source mesh/hand edits.','grip521-revise571',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,reconciliation=rec,diagnosis=bind('results/grip521-connection-interface/c567/DIAGNOSIS.md'))))
 with C.connect() as con:z=g.snapshot(con);pr=g.task_progress(z,T);old=z['reviews'].get(T,{})
 C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=d['scope'],effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='carryConnection',next_operation_binding=ops[0]),'grip521-scope571')
 a=p.read_json(R,'results/grip521-connection-interface/c570/EXCEPTION570.json');a['assignment'].update(limit=1,expiry='End571exact proximal-rim-selected trial and proof views; no automatic variants.',recipes=[p.digest(p.read_json(R,x['native_recipe']['path'])) for x in steps],scope='521bounded moving wrist-connection repair only; source hand remains unchanged.',reason='Director521specifically authorizes first-failing-frame300connection repair. Actual567evidence chooses local-weld robustness; broad anatomy stop remains.',evidence=dict(authority=auth,diagnosis=bind('results/grip521-connection-interface/c567/DIAGNOSIS.md'),handler=bind('results/grip521-connection-interface/EVALUATED_RIM_REVIEW.md')))
 ex=save('EXCEPTION571.json',a);C.governance(T,'exception',dict(authority=ex,assignment=a['assignment']),'grip521-exact571')
 print('568proximal-rim-only local-weld trial admitted for staged planning; original grant/history retained.')
