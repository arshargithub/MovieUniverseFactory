"""Original-task source/owner proof519. No broad fitting or native launch."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,expert_planning as ep,production_contracts as pc,production_governance as gov,production_allowance as allowance
R=Path.cwd();D=R/'results/grip519-moving-connection';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
bind=lambda x:dict(path=x,sha256=p.file_hash(R/x))
def save(name,value):
 path=D/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(value,indent=2)+'\n');return bind(str(path.relative_to(R)))
s=C.state(T);assert s['cycle']==556
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/grip519-moving-connection/DIRECTOR519.md');source=bind('.runtime/factory-native/grip508-c556-gripTarget/scene.blend')
method='First prove actual evaluated owner/correspondence264..288 around the exact509accepted static276fist. Then admit a source-shape-preserving hand/shaft/arm connection; do not fit digits or copy rejected arm locks. Current cycle is read-only source inspection, not binding or moving acceptance.'
early='Exact556source; actual unjoined armature-only body correspondence, world-fixed hand/bridge/shaft and full left-chain matrices at every264..288frame, restored modifiers/frame/data. Static276source render only; do not render unbound assembly as moving-ready.'
strategy='results/grip519-moving-connection/STRATEGY.md'
(R/strategy).write_text('# Moving connection519\n\n'+method+'\n\n'+early+'\n\nThe primary production outcome is a moving accepted fist that remains enclosed on the shaft with credible wrist/forearm/cuff/elbow support. Exact static acceptance509 excludes whole-arm torsion and moving contact. First child: read actual owners without edits. Second: preserve accepted local hand coordinates while connecting shaft and deforming support; third: inspect a small contiguous motion window and intended/reverse chain coverage. Neither subsequent child is executed by this inspection plan. Full initial drop/hoist remains excluded.\n\nTwo ineffective causal trials require reanalysis; never broad digit fitting. Exact local static target is Director-owned; rig pivots and weighting are methods. No artistic reviewer was qualified by517. Keep numeric, image-observation and Director full-speed judgments separate. All ten total557..566slots retain historical failures and397stop authority. No paid calls or remote changes.\n')
# Explicit source reconciliation after committed509..518 workflow work. Preserve every required source role/status.
changed=[]
for row in src:
 old=row['binding'];new=bind(old['path'])
 if old!=new:changed.append(dict(before=old,after=new,reason='Reviewed509..518policy/canonical status evolution; preserve original source role/status and failed history.'))
 row['binding']=new
next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
for key,x in b['source_bindings'].items():
 # Old plan remains immutable. Only current new plan is reconciled explicitly.
 if Path(R/x['path']).is_file() and p.file_hash(R/x['path'])!=x['sha256']:
  changed.append(dict(before=x,after=bind(x['path']),reason='Current trusted implementation/source reviewed against517closeout and519closed handler tests.'))
# Drop unreferenced old recipe duplicates from the NEW packet, not their original records.
b['source_bindings']={row['binding']['path']:row['binding'] for row in src}
for ref in b['references']:b['source_bindings'][ref['binding']['path']]=ref['binding']
b.update(strategy=method,early_proof=early,scope='519moving-connection proof; current child source ownership only',exclusions='No digit edits, full drop/hoist, horse/rear/tail/camera, identity, sound, paid calls or upload; no automatic reviewer/art acceptance.')
ids=[q['id'] for q in b['requirements']]
u=b['work_unit'];u.update(id='connection519',primary_outcome='The accepted enclosing fist travels with the shaft and a credible supporting arm; first discriminate the actual moving owners without edits.',phase='source_owners',cycle_window=[557,566],allowed_domains=['Read-only current native evaluation and restored modifier exclusion for exact base correspondence. Later binding requires separately admitted child plan.'],frozen_domains=['All source geometry, materials, animation and camera; accepted hand form and horse/rear/tail. No current native authoring.'],edit_kinds=['mounted_connection519'])
u['appearance_proof'].update(poses=[264,276,288],motion_source=source)
u['scope_decision'].update(rationale=method,independent_judgment=u['primary_outcome'],coupled_context='Read the actual fist, bridge, shaft and full left chain together; static source does not follow its bones.',worst_proof=early,integration_proof='Subsequent connected small-window output needs intended/reverse whole-chain and actual continuous frames before Director AV.',allowance_binding=auth)
u['scope_challenge'].update(observation='Single static contact/axis measurements can conceal a world-fixed fist and a twisted upper arm. First inspect independent visible owners and base topology; do not construct from stale rig landmarks.')
u['causal_experiment'].update(unknown='Which geometry/control dependencies must be changed to carry the exact accepted static shape through a small real motion window?',hypothesis='The accepted hand and bridge are static geometry joined after armature deformation. Removing only topology-changing modifiers transiently will establish stable body correspondence and reveal the actual arm trajectory.',discriminator=early,success_prediction='Stable base topology plus complete per-frame arm/hand/shaft readbacks, exact source restored; use these to design the smallest binding.',failure_prediction='Correspondence or restoration fails: no binding permitted.',failure_response='Repair actual readback or reassess representation without relaxing source preservation.',evidence=[auth,bind('results/workflow517/native/PRODUCER_CURRENT_RECEIPT.json')])
# Current inspection needs action reference for staging/source context, not a claim that motion timing is matched.
for need in b['reference_readiness']['scope']['needs']:
 if need['id']=='command':need.update(purpose='staging',question='Which source reference phases must the later connection support? No action timing is qualified by this source-only inspection.')
for row in b['expert_plan']['realizations'].values():row.update(method=method,early_proof=early,derivation='Apply509static acceptance and517actual-owner failure to the whole hand/arm/shaft interface; first inspect real native motion without moving the accepted form.',failure_condition='Changed source/data/accepted domains or technical readback called anatomical/performance acceptance.')
recipe=save('c557/inspect-recipe.json',dict(operation='nihang_patch',frame=276,width=512,height=512,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='inspect')]))
steps=[dict(id='inspectConnection',kind='proof',depends_on=[],requirements=ids,acceptance=early,native_recipe=recipe,native_parent=source)]
d=b['production_contract397'];d.update(input_proofs=[],operations=[dict(id='inspectConnection',recipe=recipe,requires=[],produces=['transport'],prerequisite_steps=[],**{'class':'control'})]);d.pop('failure_policy438',None)
d['scope']=dict(question=u['causal_experiment']['unknown'],decision='keep',first_operation='inspectConnection',success_next='Admit exact-source binding child after inspecting arrays and arm trajectory.',failure_next='Repair readback or change representation; no native fitting.',smaller_proof='Exact276owner state before sampling its264..288neighboring frames.',coupling_counterexample='Bone matrices move while static donor fist and shaft remain fixed; merged topology changes are not vertex motion.',discriminator=early,prerequisites=[],changes=[dict(domain='source evidence only',control='Restored frame evaluation and transient modifier exclusion')],invariants=[dict(owner='director',condition='All accepted hand/body/horse/shot source geometry and animation remain unchanged.')],evidence={'authority':auth})
# All artistic claims remain pending; exact profile lists describe required later evidence, not a fabricated pass.
b['output_review485']={'evidence_steps':{}}
regions=[('hand','502 UNBOUND static fist target'),('bridge','504 static wrist bridge input'),('body','MF coherent Nihang body'),('shaft','leader spear shaft')]
profile=dict(subject=regions[0][1],engine='BLENDER_EEVEE',frame=276,view='grip508_palmar',width=512,height=512)
b['quality511']=dict(version=1,source=source,regions=[dict(id=i,mode='frozen',entities=[name],selectors={name:[name]},criteria=ids) for i,name in regions],dependencies=[['body','bridge'],['bridge','hand'],['hand','shaft']],evidence_conditions={c['id']:{cell:[profile] for cell in c['cells']} for c in d['criteria'] if c['kind']=='judgment' and not c['human_av']},motion_timing={})
principle=dict(id='actual_owner',source=bind('docs/knowledge/QUALIFICATION_517_v2.md'),principle='Inspect actual visible owners and pose-dependent topology before comparing or binding geometry.',applies_when='A source uses a post-deformation join or a separately authored hand.',counterexample='Equal bone transforms do not prove actual visible geometry correspondence.',limits='Does not qualify realistic anatomy or full-speed motion.')
b['learning_transfer517']=dict(version=1,semantic_status='REQUIRES_ACTUAL_CHALLENGE',principles=[principle],derivations=[dict(id=i,origin='learning',principles=['actual_owner'],applicability='Static509source entering moving use.',mechanism='Armature skin and independent hand/bridge/pole owners.',observable_target='Exact source retained with actual per-frame support/hand/shaft readbacks.',failure_probe='World-fixed fist versus moving arm or different vertex index sets.',limits='Readback is not naturalness or production acceptance.',influence_regions=['hand','wrist','forearm','upper_arm','shaft','flag'],reference_needs=['ownership','grasp']) for i in ids])
extras=[strategy,'results/grip519-moving-connection/DIRECTOR519.md','results/workflow517/REPORT.md','results/workflow517/native/PRODUCER_CURRENT_RECEIPT.json','results/review509-reference-audit/ACCEPTANCE.json','docs/knowledge/QUALIFICATION_517_v2.md','src/movie_factory/adapters/blender/nihang_connection519.py','src/movie_factory/director_acceptance519.py','src/movie_factory/production_governance.py','src/movie_factory/output_review485.py','src/movie_factory/production_contracts.py','src/movie_factory/adapters/blender/nihang_patch.py','tests/test_connection519.py',source['path']]
# Cover every actual nested binding, not thousands of unused previous recipes.
def collect(x):
 if isinstance(x,dict):
  if set(x)=={'path','sha256'}:b['source_bindings'][x['path']]=x
  else:
   for v in list(x.values()):collect(v)
 elif isinstance(x,list):
  for v in x:collect(v)
for key,x in list(b.items()):
 if key!='source_bindings':collect(x)
for path in extras:b['source_bindings'][path]=bind(path)
kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt.update(id='grip519-moving-connection',intent=u['primary_outcome'],phase='planning')
kt['inputs']={path:value['sha256'] for path,value in b['source_bindings'].items() if not path.endswith('knowledge-task.json')}
kp='results/grip519-moving-connection/c557/knowledge-task.json';save('c557/knowledge-task.json',kt);packet=p.task_packet(R,kt);save('c557/knowledge-packet.json',packet);assert packet['dispatch_ready'],packet['blockers']
b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
save('SOURCE_RECONCILIATION.json',dict(changes=changed,scope='Current source-only plan and engine; old plans/evidence remain immutable. Read exact current rules,517outcomes,509static source and519intent. No failure clearing or new art acceptance.'))
b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');save('c557/brief.json',b);save('c557/steps.json',steps)
C.revise(T,b,auth,'Director519authorizes moving connection after exact509static acceptance; first inspect native owners and stable base correspondence. Preserve historical shape failures and deferred arm issue.', 'grip519-revise557',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,reconciliation=bind('results/grip519-moving-connection/SOURCE_RECONCILIATION.json'))))
print('Revised same task to557; no native execution or artistic acceptance.')
