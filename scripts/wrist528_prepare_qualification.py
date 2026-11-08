"""Read-only source/change witnesses and actual portrait-camera context."""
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
 s=C.state(T);N=s['cycle']+1;assert N<=626;E=D/f'c{N}-qualification';E.mkdir(exist_ok=True)
 b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/standing528/DIRECTOR528.md')
 before=b['quality511']['source'];after=bind('.runtime/factory-native/wrist528-c617-sourceRead/scene.blend')
 b['strategy']='Collect actual5entity change witnesses from exact571baseline and unchanged617current source, then actual720x1280portrait252..325camera-route context. Read-only capture does not perturb poses or author scene data. Retain617square images as diagnostic comparisons, not delivery framing. Original edit/camera/motion/hand/horse unchanged.'
 b['early_proof']='Actual source-tagged before/current geometry, actor pose and attachment rows, canonical horse snapshots; verify all5mapped entities and immutable source. Actual portrait film frames with the existing route, plus current617macro/reference evidence. No generic/empty change dictionaries, no art or motion promotion.'
 b['work_unit'].update(id='wrist528-evidence-qualification',primary_outcome=b['intent'],operations=['nihang_patch','nihang_frames'])
 b['work_unit']['allowed_domains']=['Read-only exact source inspection and actual portrait camera evidence; no scene authoring.']
 b['work_unit']['frozen_domains']=['All native geometry, motion, hand/fingers, horse/rearing/tail, source masters, style, scenery/audio and actual camera/edit timing.']
 b['work_unit']['causal_experiment'].update(unknown='Can actual source-bound readbacks and proper portrait evidence close the proof provenance/framing gap without altering the scene?',hypothesis='Five real owner readbacks and correct720x1280projection complete technical evidence; they cannot replace actual phase/revealing judgment.',discriminator=b['early_proof'],success_prediction='Bound actual before/after data, horse unchanged, source copies unchanged, exact delivery dimensions and real frame-numbered context.',failure_prediction='Missing owners, frozen-source difference, actual portrait clipping/visibility failure, stale source or empty readbacks.',failure_response='Withhold handoff; repair only affected evidence/technical route, never rewrite acceptance or source facts.')
 b['work_unit']['scope_decision'].update(rationale=b['strategy'],worst_proof='Actual parent/readback/source identities before imagery.',integration_proof=b['early_proof'],independent_judgment='Original reference, accepted local shape and actual delivery projection; no technical art PASS.')
 b['reference_staging527']['staging']['stage']='preservation_only'
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])
 rb=save('inspect-quality.json',dict(operation='nihang_patch',frame=276,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='inspect_quality528')]))
 steps=[dict(id='qualityAfter',kind='proof',depends_on=[],requirements=[r['id'] for r in b['requirements']],native_recipe=rb,native_parent=after,acceptance=b['early_proof']),dict(id='qualityBefore',kind='proof',depends_on=[],requirements=[r['id'] for r in b['requirements']],native_recipe=rb,native_parent=before,acceptance='Actual baseline readback only, no asset promotion.')]
 for i,start in enumerate(range(252,326,16)):
  frames=list(range(start,min(start+16,326)));recipe=save(f'portrait{i}-recipe.json',dict(operation='nihang_frames',frame=frames[0],frames=frames,view='connection519_audit_handles527',width=720,height=1280,samples=4))
  steps.append(dict(id=f'portrait{i}',kind='proof',depends_on=['qualityAfter'],requirements=[r['id'] for r in b['requirements']],native_recipe=recipe,acceptance='Actual portrait-camera context, no new edit or art qualification.'))
 d=b['production_contract397'];d.update(input_proofs=[],operations=[dict(id=x['id'],recipe=x['native_recipe'],requires=['transport'] if x['depends_on'] else [],produces=['transport'],prerequisite_steps=x['depends_on'],**{'class':'control'}) for x in steps])
 d['scope'].update(decision='change_method',first_operation='qualityAfter',question=b['work_unit']['causal_experiment']['unknown'],discriminator=b['early_proof'],changes=[dict(domain='Read-only evidence completion',control='Exact before/current inputs and actual original portrait framing; all scene content/edit frozen.')],smaller_proof='Five source-tagged actual owners, then portrait context.',success_next='Scoped pending Director review only after complete actual comparisons and gates.',failure_next='Withhold handoff and repair exact evidence defect.')
 b['output_review485']={'evidence_steps':{x['id']:dict(criteria=['leader','grasp_form475'],role='progress') for x in steps[2:]},'blocking_defects':[dict(id='wrist600',criterion='grasp_form475',cell='wrist'),dict(id='owner_boundary612',criterion='leader',cell='staging_envelope'),dict(id='entry_pose612',criterion='leader',cell='staging_support'),dict(id='roll301',criterion='leader',cell='drop600_exit'),dict(id='exit_pose612',criterion='leader',cell='drop600_exit')]}
 # Supplement existing diagnostic conditions with actual delivery profiles.
 profile=lambda f:dict(engine='BLENDER_EEVEE',frame=f,width=720,height=1280,subject='MF coherent Nihang body',view='connection519_audit_handles527')
 for cell,rows in b['quality511']['evidence_conditions']['leader'].items():
  f=276 if 'carry' in cell else 286 if 'descent' in cell else 301 if 'exit' in cell else 296
  if profile(f) not in rows:rows.append(profile(f))
 for criterion in ['preservation','ownership455','drop_clock527']:
  c=next(x for x in d['criteria'] if x['id']==criterion)
  b['quality511']['evidence_conditions'][criterion]={cell:[profile(281 if cell=='onset' else 296)] for cell in c['cells']}
 # New stricter named closures and intended profiles preserve all old criteria.
 allowed={'src/movie_factory/adapters/blender/nihang_wrist528.py','src/movie_factory/adapters/blender/nihang_connection519.py','src/movie_factory/production_contracts.py','tests/test_staging527_native.py','docs/knowledge/pilot/catalog.json','docs/knowledge/pilot/source-pins.json'};changes=[]
 for v in list(b['source_bindings'].values()):
  now=bind(v['path'])
  if now!=v:assert v['path'] in allowed,('UNREVIEWED_DRIFT',v['path']);changes.append(dict(before=v,after=now,reason='Reviewed read-only quality handler/additive528supported learning source, original corpus pins preserved.'))
  b['source_bindings'][v['path']]=now
 learning=bind('docs/knowledge/WRIST_INTERFACE_LEARNINGS_528.md')
 src.append(dict(id='wrist_observed528',category='learnings',binding=learning,status='historical',required=True,statement='Observed scoped wrist/owner/projection and numeric precision lessons, not new Director authority or accepted art.',scope='Current contact/motion evidence and future transfer; preserve source-specific limits.'))
 for q in [before,after,rb,learning,bind('results/wrist528/OBSERVATIONS617.md'),bind('results/wrist528/MEDIA617.json'),bind('results/wrist528/LEARNING_CORPUS_RECONCILIATION528.json')]+[x['native_recipe'] for x in steps]:b['source_bindings'][q['path']]=q
 kt=copy.deepcopy(p.read_json(R,b['knowledge_task']));kt.update(id=f'wrist528-c{N}',execution_authority=dict(source=auth['path'],scope='Director528same602..626grant: wrist/drop technical evidence and pending human review, no new spending/model/asset acceptance.'));kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp=save('knowledge-task.json',kt)['path'];packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 cap=p.read_json(R,s['direction']['context_expansion528']['path']);cap.update(sources_digest=p.digest(src),selection_review='Preserve all prior required sources/roles/statuses; add reviewed528observed transfer source in full. Same approved128KiBpacket/64KiBsource bounds.');capb=save('CONTEXT.json',cap)
 pp.source_context(R,dict(context_sources=src,context_expansion528=capb))
 for oid,reason in {
  'posed_interface528':'Apply observed posed-interface lessons: compare actual571/617 owners and complementary wrist views; inspect complete entry/exit and axial roll, plus actual720x1280delivery projection. Accepted local fingers are not a whole-arm performance pass.',
  'native_precision528':'Apply actual evaluated before/current and frozen-horse readbacks with original failed controls. Native numeric bounds are representation checks only; anatomical shape, source ownership and reference motion still require separate observations.'
 }.items():b['knowledge_mapping'][oid]=dict(requirements=['preservation','leader','grasp_form475','ownership455'],reason=reason)
 validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native')
 for name,value in [(f'brief{N}.json',b),(f'steps{N}.json',steps)]:
  q=D/name;t=json.dumps(value,indent=2)+'\n';assert not q.exists();q.write_text(t)
 save('source-reconciliation.json',dict(changes=changes,authority=auth,scope=b['strategy']))
 C.revise(T,b,auth,b['strategy'],f'wrist528-revise{N}',grounding=dict(context_sources=src,context_expansion528=capb,reason=b['strategy'],evidence=dict(authority=auth,source=after,learning=learning)))
 print('Prepared',N,'actual readbacks and portrait context; no native edits.')
