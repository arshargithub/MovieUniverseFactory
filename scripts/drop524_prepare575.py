"""First large side-drop proof, exact523form prerequisite and explicit interfaces."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep,director_acceptance519 as accepted
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();D=R/'results/drop523-initial-side';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):f=D/n;f.write_text(json.dumps(x,indent=2)+'\n');return bind(str(f.relative_to(R)))
 s=C.state(T);assert s['cycle']==574;b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/drop523-initial-side/DIRECTOR523_524.md');source=bind('.runtime/factory-native/grip521-c571-carryConnection/scene.blend')
 method='Forearm-led45degree downward arc with20degree supported wrist compensation, reference hold then deliberate drop281..300and low hold301..306. Preserve exact fist/shaft relation. Pose existing wrist bridge between actual current prejoin proximal rim and rigid accepted distal hand; move spatial weld mask with hand. No raw mesh/material or other-bone edits.'
 early='Check actual300low pose first: closed wrist seals, exact rigid fist, supported forearm/cuff, upright-enough spear and actual terrain ray contact. Reject bad endpoint before dense intended/reverse276..306. No claim for hoist, stale flag or whole leader.'
 strategy='results/drop523-initial-side/TRIAL_STRATEGY575.md';(R/strategy).write_text('# Reference initial side-drop trial575\n\n'+method+'\n\n'+early+'\n\nOriginal grant572..591; source574actual chain at276: S7.3126,-29.0600,5.1988; E7.3410,-29.0835,4.9181; W7.0652,-29.0282,4.9764. Source butt3.631z; actual ground must be ray-tested, not inferred. Geometry bridge interpolation preserves exact physical rim endpoints; final fist nearest-surface error<=1e-5, raw coordinates unchanged, other-bone world matrices unchanged and zero open wrist edges at every31frame. Actual probe may expose unreachable ground or awkward pole angle: keep failure internal and replan actual constraint, never accept numeric attachment as natural motion. Flag cache invalidated; explicitly excluded in isolated full view. Existing horse/cameras/tail/rein arm unchanged. No extra model calls/spend.\n')
 target='Reference-led initial side-drop: upper arm nearly still, forearm lowers the spear beside the rider into a low ground tap, without forward reaching, a locked elbow, an extreme wrist bend or a snapped transition.'
 for r in b['requirements']:
  if r['id']=='leader':r['criterion']=target
  if r['id']=='director_av':r['criterion']='Director reviews entire initial side-drop276..306with frame/FPS metadata, paired original438..462reference. Hoist remains separate.'
  if r['id']=='ownership455':r['criterion']='Actual574accepted571source chain, pole and spatial weld readback informs drop; current terrain ray and both visible seam owners verified.'
 b.update(strategy=method,early_proof=early,scope='Reference initial side-drop276..306only; accepted fist preserved. Hoist separate.')
 u=b['work_unit'];u.update(id='initial_side_drop524',discipline='motion',primary_outcome=target,reference='leader_reference429',phase='initial_side_drop',cycle_window=[572,591],allowed_domains=['Five left support bone keys and rigid accepted hand/pole/collar transforms276..306; posed bridge shape keys matching actual body/hand endpoints; wrist-local weld selection follows hand. Diagnostic cameras only.'],frozen_domains=['Raw body/hand/bridge source coordinates, all materials and source masters; other arm/bones, accepted horse/rear/tail, production cameras/geography/audio. No hoist or flag finish.'])
 u['positive_criteria']=[dict(id='leader',reference_feature=target,failure='Forward reach, locked shelf, extreme wrist/upper-arm twist, unnatural cuff/closed-fist deformation, pole-ground contradiction or snap.',comparison='Original438..462reference paired with native276..306intended and reverse chain at actual clocks; whole chain and spear-to-ground endpoint, not only hand crop.')]
 u['scope_decision'].update(rationale=method,worst_proof=early,current_child='initial_drop',independent_judgment=target,integration_proof='All31initial-drop frames in intended/revealing views with actual frame metadata, reference beside; no hoist or full flag acceptance.')
 u['causal_experiment'].update(unknown='Can reference-led side-drop preserve the exact accepted fist while wrist bridge and physical pole-ground interface remain credible?',hypothesis='Articulating forearm separately from wrist and posing both bridge endpoints will permit visible downward motion without reopening the accepted hand or cracking either join.',discriminator=early,success_prediction='Every31frame strict preservation/seam guard passes; actual low pose and full-speed intended/reverse evidence match reference side-drop with credible support/contact.',failure_prediction='Any seam, fist error>1e-5m, frozen-bone change, ground penetration/hover, forward reach or awkward wrist/arm rejects.',failure_response='Use actual failing endpoint/reference/interface; no blind angle/geometry variants or generic PASS.')
 for row in b['expert_plan']['realizations'].values():row.update(method=method,early_proof=early,failure_condition='Known endpoint/reference/adjacent interface failure, stale flag adoption or numerical transport substituted for motion judgment.')
 for beat in b['expert_plan']['beats']:beat['audience_read']=target
 # Preserve previous grasp anchors/claims and add explicit new initial-drop authority.
 old=b['outcome_review463']['manifest'];manifest=copy.deepcopy(p.read_json(R,old['path']));manifest['authority']=auth;manifest['anchors'].append(dict(id='drop523',source=auth,source_excerpt='Preserve the accepted grip and follow the reference.',assertion=target))
 cells=['drop_hold','drop_descent','drop_tap'];claims=[]
 for name,refs,frames in [('drop_hold',[438,444],[276,281]),('drop_descent',[450,456],[288,294]),('drop_tap',[462],[300,303,306])]:
  manifest['claims'].append(dict(id=name,criterion='leader',cell=name,anchor='drop523',positive_feature=target,phase=name,subject='Whole spear arm, wrist and pole ground interface',reference='leader_reference429',reference_binding=next(r['binding'] for r in b['references'] if r['id']=='leader_reference429'),reference_role='faithful_motion',reference_frames=refs,candidate_frames=frames,views=['connection519_drop_full','connection519_chain_reverse']))
  claims.append(name)
 mb=save('outcome575.json',manifest);ab=save('outcome575-amendment.json',dict(decision='approve_outcome_amendment463',old=old,new=mb,human_source=auth,reason='523explicitly starts reference side-drop while preserving accepted grip. Existing grip anchors/claims retained, new scope cannot substitute old small arc for drop.'))
 b['outcome_review463']=dict(version=1,manifest=mb,amendment=ab,level='pose',claims=claims)
 b['quality511']['source']=source
 b['quality511']['evidence_conditions']['leader']={name:[dict(engine='BLENDER_EEVEE',frame=f,height=640,width=640,subject='MF coherent Nihang body',view=v) for f in frames for v in ['connection519_drop_full','connection519_chain_reverse']] for name,frames in [('drop_hold',[276,281]),('drop_descent',[288,294]),('drop_tap',[300,303,306])]}
 for c in b['production_contract397']['criteria']:
  if c['id']=='leader':c.update(anchor=target,cells=cells,profile='Initial side-drop276..306, original438..462reference motion authority; intended/reverse and full pole/ground.')
  if c['id']=='director_av':c['anchor']=next(r['criterion'] for r in b['requirements'] if r['id']=='director_av')
 changes=[]
 for k,v in list(b['source_bindings'].items()):
  q=bind(v['path'])
  if q!=v:changes.append(dict(before=v,after=q,reason='Reviewed exact523form adapter and closed bridge-pose/drop/render integrations. Original source/raw hand shape unchanged.'))
  b['source_bindings'][k]=q
 for row in src:row['binding']=bind(row['binding']['path'])
 next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
 oldops={x['recipe']['path'] for x in b['production_contract397']['operations']};required={x['binding']['path'] for x in src}
 for path in oldops-required:b['source_bindings'].pop(path,None)
 cases=[('dropTrial',None,[276]),('lowFull','connection519_drop_full',[300]),('lowReverse','connection519_chain_reverse',[300]),('lowPalm','connection519_palmar',[300]),('fullA','connection519_drop_full',list(range(276,292))),('fullB','connection519_drop_full',list(range(292,307))),('reverseA','connection519_chain_reverse',list(range(276,292))),('reverseB','connection519_chain_reverse',list(range(292,307)))]
 steps=[];ops=[]
 for name,view,frames in cases:
  dep=[] if name=='dropTrial' else ['dropTrial'];recipe=dict(operation='nihang_patch' if not dep else 'nihang_frames',frame=frames[0],width=640,height=640,samples=4)
  if not dep:recipe['edits']=[dict(kind='mounted_connection519',target='mounted leader',phase='drop_trial524')]
  else:recipe.update(view=view,frames=frames)
  rb=save(name+'-recipe575.json',recipe);step=dict(id=name,kind='proof',depends_on=dep,requirements=[r['id'] for r in b['requirements']],native_recipe=rb,acceptance=early)
  if not dep:step['native_parent']=source
  steps.append(step);ops.append(dict(id=name,recipe=rb,requires=['transport'] if dep else ['target_form'],produces=['transport'],prerequisite_steps=dep,**{'class':'control' if dep else 'binding'}));b['source_bindings'][rb['path']]=rb
 d=b['production_contract397'];d['operations']=ops;d['input_proofs']=[dict(id=accepted.ID523,kind='target_form',conditions=accepted.CONDITIONS523,artifact=source,director_acceptance519=bind(accepted.RECORD523),consumer_steps=['dropTrial'])];d['scope'].update(question=u['causal_experiment']['unknown'],first_operation='dropTrial',discriminator=early,changes=[dict(domain='Left side-drop and actual wrist bridge support only',control='Source hand/raw mesh/material and all other bones frozen; both live rim seals and final fist surface checked.')],success_next='Initial-drop Director review only after full reference/neighbor/interface evidence. Hoist next separate.',failure_next='Reject actual endpoint/guard, diagnose inside remaining524grant.',evidence=dict(authority=auth,readback=bind('.runtime/factory-native/drop524-c574-inspectSource/drop524-source.json')))
 b['output_review485']={'evidence_steps':{x['id']:dict(criteria=['leader','grasp_form475'],role='intended' if x['id'].startswith('full') or x['id']=='lowFull' else 'revealing') for x in steps if x['id']!='dropTrial'}}
 extra=[strategy,'src/movie_factory/adapters/blender/nihang_drop524.py','src/movie_factory/director_acceptance519.py','src/movie_factory/adapters/blender/nihang_control.py','src/movie_factory/production_contracts.py','tests/test_drop524.py','results/drop523-initial-side/REFERENCE_PHASES.md','results/drop523-initial-side/HANDLER_REVIEW575.md','.runtime/factory-native/drop524-c574-inspectSource/drop524-source.json']
 for path in extra:b['source_bindings'][path]=bind(path)
 for q in [source,mb,ab,bind(accepted.RECORD523)]:b['source_bindings'][q['path']]=q
 rec=save('SOURCE_RECONCILIATION575.json',dict(changes=changes,authority=auth,scope='New declared initial-drop scope, exact human523input form, readback-driven bridge interface. Old corrections/stops and accepted masters retained.'))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='drop524-c575';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/drop523-initial-side/c575-knowledge-task.json';save('c575-knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('c575-knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 pp.source_context(R,dict(context_sources=src));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief575.json',b);save('steps575.json',steps)
 C.revise(T,b,auth,'574source readback used for first reference-led side-drop. Exact523fist input, new outcome assertions and both physical bridge endpoints explicit; no full-command/flag claim.','drop524-revise575',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,reconciliation=rec)))
 print('575first side-drop plan prepared; original20slot grant retained.')
