"""Same-task528grant and exact source600wrist readback; no artistic promotion."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,planning_pipeline as pp,expert_planning as ep,production_allowance as allowance,production_governance as gov,standing_authority528 as standing
from movie_factory.hash_validation479 import scope
from grip520_preflight import validate
R=Path.cwd();D=R/'results/wrist528';D.mkdir(exist_ok=True);T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 def save(n,x):
  q=D/n;q.write_text(json.dumps(x,indent=2)+'\n');return bind(str(q.relative_to(R)))
 auth=bind('results/standing528/DIRECTOR528.md');standing.adopt(C,auth,'standing528-adopt')
 s=C.state(T);assert s['cycle']==601 and s['max_corrections']==601
 b=copy.deepcopy(p.read_json(R,'results/staging527/brief601.json'));sources=copy.deepcopy(s['direction']['context_sources'])
 b['intent']=b['audience_result']='Resolve the sharp low-plant wrist while preserving the accepted closed fist/finger/thumb shape and horse rearing; then establish a reference-faithful initial side drop.'
 b['strategy']='First read actual source600wrist/forearm/palm/bridge geometry and matrices at276/286/296/301. Derive the attachment cause before a bounded palm-heel/wrist correction; no further rigid whole-arm-angle variants. Preserve the accepted finger/thumb contact region and horse. Judge worst low pose before dense motion, then chronological interfaces/phase matching and all revealing views.'
 b['early_proof']='Exact source600readback, no changed vertices or pose, then low296reverse/dorsal/palmar and matched film before26frame drop proof. Actual raw/evaluated geometry distinguishes palm source direction from bone/connector artifacts; no numerical pass substitutes for natural wrist.'
 b['exclusions']='No accepted finger/thumb geometry, horse/rearing/tail, identity, scenery, audio, full hoist/flag, spending, model escalation, uploads or production acceptance.'
 b['expert_plan']['beat_intents']={'exchange':b['intent']}
 for beat in b['expert_plan']['beats']:beat.update(audience_read=b['intent'],framing='Actual shot plus matched mirrored-video perspective and revealing wrist angles; no silhouette-only acceptance.')
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])
 b['work_unit'].update(id='wrist528-initial-drop',primary_outcome=b['intent'],cycle_window=[602,626],operations=['nihang_patch','nihang_frames'])
 b['work_unit']['allowed_domains']=['Source-bound diagnostic views and wrist/forearm/palm-heel interface only. Arm/prop/phase attachments may change only as needed for the original side-drop outcome.']
 b['work_unit']['frozen_domains']=['Accepted finger/thumb clasp topology/coordinates and contact form; horse geometry/local rearing/tail; accepted masters; body identity and film style; scenery/audio.']
 b['work_unit']['causal_experiment'].update(unknown='Does the sharp296wrist come from the donor palm/wrist geometry, the imposed bone frame, or only the bridging surface?',hypothesis='The high-carry rigid fist orientation and short wrist connector are incompatible with the low forearm; local heel articulation is required while fingers remain fixed.',discriminator=b['early_proof'],success_prediction='Measured hand/bridge/arm coordinates isolate a bounded anatomical interface without changing accepted digits or rearing.',failure_prediction='No adequate modifiable wrist region exists without disturbing the accepted digits, or the apparent kink instead lies in the arm frame.',failure_response='Reassess exact causal micro-task and references; no more arm-angle-only variants or technical contact false pass.')
 b['work_unit']['scope_decision'].update(rationale=b['strategy'],worst_proof='Low296wrist and301exit, reverse/palm first.',integration_proof='Source-rate276..301plus real adjacent frames; preserve rearing/grip; no manufactured holds.',independent_judgment='Original low near-extended side plant and natural wrist, compared to the motion reference; geometric closure alone is insufficient.')
 b['knowledge_mapping']['standing_ops528']=dict(requirements=['preservation','leader','director_av'],reason='Apply528bounded diagnostic/review and recovery authority; no promotion from hypothesis/technical preservation, preserve accepted scope and25slot grant.')
 b['diagnostic_package528']=dict(id='wrist-initial-drop528',task=T,end=626,criteria=['leader','grasp_form475','preservation','ownership455','drop_clock527'])
 parent=bind('.runtime/factory-native/staging527-c600-stageBody/scene.blend')
 rb=save('inspect-recipe602.json',dict(operation='nihang_patch',frame=296,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='inspect_wrist528')]))
 steps=[dict(id='inspectWrist',kind='proof',depends_on=[],requirements=[x['id'] for x in b['requirements']],native_recipe=rb,native_parent=parent,acceptance='Actual read-only geometry source and restored frame; no form/motion acceptance.')]
 d=b['production_contract397'];d.update(input_proofs=[],operations=[dict(id='inspectWrist',recipe=rb,requires=[],produces=['transport'],prerequisite_steps=[],**{'class':'control'})]);d['scope'].update(first_operation='inspectWrist',question=b['work_unit']['causal_experiment']['unknown'],discriminator=b['early_proof'],changes=[dict(domain='Source readback only',control='No native geometry/pose edits; actual wrist matrices and candidate bounds.')],invariants=[dict(condition='Source600and accepted masters unchanged.',owner='director')],smaller_proof='296low-wrist anatomy before whole drop.',success_next='Bounded local wrist/palm-heel correction under528diagnostic authority.',failure_next='Reassess causal source and needed reference; no cosmetic connector thickening.')
 b['output_review485']={'evidence_steps':{}}
 strategy='results/wrist528/STRATEGY.md';(R/strategy).write_text('#528wrist then initial side drop\n\n'+b['strategy']+'\n\n'+b['early_proof']+'\n\nStop rules: no known scoped defect can be queued ready. Retain failure history. Two ineffective experiments force applied reassessment.25total slots602..626, not25per micro-task; all technical failures charged. Sol6.1High, one worker, no extra provider calls/spending.\n')
 changes=[]
 reviewed={'docs/knowledge/OUTCOME_REVIEW_463.md','docs/knowledge/REFERENCE_REGISTRATION_527.md','src/movie_factory/adapters/blender/nihang_connection519.py','src/movie_factory/output_review485.py','src/movie_factory/production_contracts.py','src/movie_factory/production_governance.py','src/movie_factory/reference_staging527.py'}
 for key,v in list(b['source_bindings'].items()):
  now=bind(v['path'])
  if now!=v:assert v['path'] in reviewed,('UNREVIEWED_REBASE',v['path']);changes.append(dict(before=v,after=now,reason='Reviewed528bounded standing-policy implementation or preserved527grant closure, not artistic acceptance.'))
  b['source_bindings'][key]=now
 for q in [auth,parent,rb,bind(strategy),bind('docs/knowledge/STANDING_OPERATIONAL_AUTHORITY_528.md'),bind('results/standing528/IMPLEMENTATION_REVIEW.md'),bind('src/movie_factory/standing_authority528.py'),bind('src/movie_factory/adapters/blender/nihang_wrist528.py'),bind('results/staging527/600-INTERNAL-OBSERVATIONS.md')]:b['source_bindings'][q['path']]=q
 for row in sources:row['binding']=bind(row['binding']['path'])
 next(x for x in sources if x['id']=='strategy495')['binding']=bind(strategy)
 sources.append(dict(id='standing528',category='constraints',binding=bind('docs/knowledge/STANDING_OPERATIONAL_AUTHORITY_528.md'),status='adopted',required=True,statement='Standing bounded operational authority, unaccepted diagnostic chaining and pending human review; no accepted assets or retired methods silently changed.',scope='Current wrist/initial-drop package and canonical controller operation.'))
 rec=save('SOURCE_RECONCILIATION602.json',dict(changes=changes,authority=auth,scope=b['strategy']))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='wrist528-c602';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp='results/wrist528/knowledge-task602.json';save('knowledge-task602.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet602.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in sources if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 cap=save('CONTEXT528.json',dict(decision='standing_context_expansion528',task=T,packet_bytes=131072,source_bytes=65536,selection_review='Reviewed original60source excerpts plus528policy. Required statuses/roles preserved; existing lossless sharing retained. Current old packet96065/102400, old excerpt sum near48000; mandatory528boundary addition needs headroom, not optional history.',required_sources_preserved=True,sources_digest=p.digest(sources)))
 pp.source_context(R,dict(context_sources=sources,context_expansion528=cap))
 with C.connect() as con:g=gov.snapshot(con);old=g['tasks'][T]['profile']
 if old['context_bytes']<131072:C.governance(T,'profile',dict(task=T,profile=dict(old,context_bytes=131072),authority=cap),'standing528-task-headroom')
 validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('brief602.json',b);save('steps602.json',steps)
 C.revise(T,b,auth,'528standing policy adopted;602read-only wrist source discriminator before local repair, preserve grip/rear/history.', 'wrist528-revise602',grounding=dict(context_sources=sources,context_expansion528=cap,reason=b['strategy'],evidence=dict(authority=auth,reconciliation=rec)))
 approval=save('ALLOWANCE528.json',dict(decision='approve_additional_corrections',task=T,additional_corrections=25,prior_cycle=601,prior_max_corrections=601,director_reply='Continue the wrist/drop work with the25approved cycles.',question='528permanent policies then bounded wrist/initial-drop work on existing task602..626.',human_source=auth))
 C.route_request('wrist528-allowance-entry',dict(text='Apply528twenty-five authorized wrist/drop cycles on existing task, no reset.',operations=['code','document'],amendment_task=T,authority=approval,rationale='Finite administrative extension only.'))
 allowance.extend(C,T,'wrist528-allowance-entry',approval,'wrist528-extend25')
 for node in ['release01','trailer01','nihang-form','leader-finish429']:
  with C.connect() as con:g=gov.snapshot(con)
  old=g['nodes'][node]['limit'];ap=save('allocation-'+node+'.json',dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=old+25,human_source=auth,reason='528same25slots, no reset.'));C.governance(T,'allocation',dict(node=node,limit=old+25,authority=ap),'wrist528-cap-'+node)
 with C.connect() as con:g=gov.snapshot(con)
 old=g['tasks'][T]['remaining_allocation'];ap=save('task-allocation.json',dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=old+25,human_source=auth,reason='528approved25, preserved324spent.'));C.governance(T,'task_allocation',dict(task=T,allocation=old+25,authority=ap),'wrist528-task-allocation')
 request=copy.deepcopy(s['routing']['request']);request.update(text='528continue approved wrist/initial-drop work after standing-policy implementation; preserve accepted grip/rearing.',authority=auth,continuation=True,rationale='Same original production operation scope and task;25slots602..626, explicit wrist method and protected domains. No spend/calls/model change.');save('request.json',request);C.route_request('wrist528-entry',request,T)
 print('Prepared602inspection; max626;25remaining; standing headroom/recovery grant enrolled.')
