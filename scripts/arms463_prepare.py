"""Same-task reference micro-unit, with outcome coverage and original history."""
import copy,json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_arms463 as h,nihang_patch,nihang_control
R=Path.cwd();D=R/'results/workflow463-outcome-review';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle']+1
phase=sys.argv[1];variant=sys.argv[2] if len(sys.argv)>2 else 'reference-a';assert phase in h.TARGETS and variant in {'reference-a','reference-b'} and 395<=n<=405
bind=lambda p:dict(path=str(Path(p).relative_to(R) if Path(p).is_absolute() else p),sha256=pk.file_hash(R/p if not Path(p).is_absolute() else p))
read=lambda p:pk.read_json(R,str(Path(p).relative_to(R)) if Path(p).is_absolute() else p)
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources'])
# Full historical grant sources were read; select current-scope excerpts while
# retaining all source IDs/bindings/status and canonical historical counters.
for x in src:
 if x['id']=='carry374':x['lines']=[17,17]
 if x['id'] in {'director374','director375','director376','director379'}:x['lines']={'director374':[1,4],'director375':[1,1],'director376':[1,3],'director379':[1,3]}[x['id']]
code=['src/movie_factory/production_workflow.py','src/movie_factory/production_contracts.py','src/movie_factory/native_admission.py','src/movie_factory/planning_pipeline.py','src/movie_factory/outcome_review463.py','src/movie_factory/failure_recovery438.py','src/movie_factory/adapters/blender/nihang_patch.py','src/movie_factory/adapters/blender/nihang_arms463.py','src/movie_factory/adapters/blender/nihang_flag457.py','docs/knowledge/OUTCOME_REVIEW_463.md','AGENTS.md']
for k,v in b['source_bindings'].items():
 if pk.file_hash(R/v['path'])!=v['sha256']:
  assert v['path'] in code,v['path'];b['source_bindings'][k]=bind(v['path'])
manifest=D/'outcome-production-contract.json'
if not manifest.exists():
 m=read(D/'outcome-contract.json')
 for c in m['claims']:
  c['views']=[{'leader_right_chain434':'rein441_R_chain','leader_right_chain434_reverse':'rein441_R_reverse_chain'}.get(v,v) for v in c['views']]
 manifest.write_text(json.dumps(m,indent=2)+'\n')
m=read(manifest);mb=bind(manifest);anchor=m['anchors'][0]['assertion']
claim_ids={'plant':['spear_plant'],'rein':['rein_support'],'hoist':['spear_plant','rein_support','spear_hoist','arm_settle'],'transfer':[c['id'] for c in m['claims']]}[phase]
b['outcome_review463']=dict(version=1,manifest=mb,claims=claim_ids,level='pose' if phase=='transfer' else 'target')
outcome={'plant':'Reference ground-tap arm: low hand, near-extension and actual tip contact, without kinked wrist or old shelf.','rein':'Open responsive rein-arm support at loading/crest/landing, with natural wrist/fist and real horse clearance.','hoist':'Whole reference command targets: raised opening, forceful downstroke to low plant, hoist and landing support with both arms; static forms only.','transfer':'Continuous reference-keyed both-arm action across accepted horse rear, preserving target poses/contact and local fist form.'}[phase]
method='Re-establish whole task poses from the supplied reference. Fixed plant pivot and new consistent grasp station; rigid-length anatomical arm solve, neutral rein wrist and hand-end rein update. Plant/whole-arm static proof before interpolation; no90degree fixture or genericvariationPASS.'
early='Actual303plant beside reference480/489, full shoulder/elbow/wrist/shaft in film and revealing reverse; separately inspect other hand and frozen horse. Required outcome cells must be individually judged; full-speedAVpending.' if phase=='plant' else 'Actual reference-paired target/phase cells in revealing and film views, full chain/shaft/rein/horse interfaces and numeric/skin controls; preserve exact previously passed target values.'
review=D/f'HANDLER_REVIEW{n}.md';review.write_text('''# Reviewed463closed reconstruction handler

Typed plant/rein/hoist/transfer phases and two fixed reference targets only.
Exact392source and sequential markers; original arm/pole baseline stored as data.
Rigid segment solves, fixed pole-relative grasp station and preserved local digit
forms; ground tip pivot fixed at303. No embedded code, runtime code string or
arbitrary asset path. Numerical target prediction does not establish skin or
reference fidelity. Native pose/frozen/localhand/segment/horse/pole/tip/prefix
guards persist before rejection. Existing flag hidden after pole edits; not
shown as final until fresh original-solver bake. Target before transfer.
Actual new outcome463paired evidence required; generic457helpers cannot pass it.
Focused module tests and existing workflow regressions passed; these are not
artistic qualification. All phases integrated before first native candidate.
Task-scoped432px/four-sample controls may run up to1200s instead of600s,
within the existing hard worker bound. One worker; no retries/grant/spend change.
''')
paths=['results/workflow463-outcome-review/ALLOWANCE.json','.runtime/context-hygiene/runs/arms463-reference-prelude/stdout.log',*code,str(review.relative_to(R)),str(manifest.relative_to(R)),'results/nihang460-arm-review-failure/AUDIT.md','results/nihang460-arm-review-failure/DISPOSITION.json','results/workflow462-review-gap-critique/FINAL_RECOMMENDATION.md','results/workflow463-outcome-review/DIRECTOR.md','results/workflow463-outcome-review/CALIBRATION_INSPECTION.md','.runtime/context-hygiene/runs/outcome463-final-tests/stdout.log']
if n>=401:paths.extend(['tests/test_arms463_timeout.py','.runtime/context-hygiene/runs/arms463-timeout-regression/stdout.log'])
if phase=='plant':native=bind('.runtime/factory-native/leader457-c392-source457/scene.blend');prior=None
else:
 with C.connect() as con:g=gov.snapshot(con)
 want={'rein':'plant463','hoist':'rein463','transfer':'hoist463'}[phase]
 prior=next(p for p in reversed(list(g['proofs'].values())) if p['valid'] and p.get('conditions',{}).get('unit')==want)
 native=prior['conditions']['native']
paths.extend(['results/workflow463-outcome-review/DIRECTOR_CALIBRATION.md','results/workflow463-outcome-review/CALIBRATION_PLAN.md','results/workflow463-outcome-review/CALIBRATION_PROGRESS.json','results/workflow463-outcome-review/HOIST_PRE_ADMISSION_REASSESSMENT.md','results/workflow463-outcome-review/FLAG_PRE_ADMISSION_NOTE.md','results/workflow463-outcome-review/ANTICIPATION_GAP398.md','results/workflow463-outcome-review/TRANSFER_BOUNDARY_PREFLIGHT.md'])
if n>=399 and not any(x['id']=='prelude398' for x in src):src.append(dict(id='prelude398',binding=bind('results/workflow463-outcome-review/ANTICIPATION_GAP398.md'),lines=[1,8],category='constraints',status='adopted',required=True,statement='Actual original441/456/471reference clarifies missing preparatory downstroke.398wholecommand withheld, newprefix before exact301plant, allacceptedtargets retained.',scope='Existing wholearm/reference performance, no materialcreativechange; finite463authority and frozenhorse/tail/body/camera.'))
if not any(x['id']=='calibration463' for x in src):src.append(dict(id='calibration463',binding=bind('results/workflow463-outcome-review/DIRECTOR_CALIBRATION.md'),lines=[1,5],category='direction',status='adopted',required=True,statement='Director463adds explicit calibration goal to next both-arm test; same native scope and finite authority.',scope='Known negative controls and prospective native judgments separate from software structure; no new resources.'))
paths.append(native['path'])
for p in paths:b['source_bindings'][p]=bind(p)
kt=pk.read_json(R,b['knowledge_task']);kt.update(id=f'arms463-{phase}-{n}',phase='execution',intent=outcome,query='Original intent positive reference ground plant rein support coordinated elbow wrist spear whole chain camera contact',execution_authority=dict(source='results/workflow463-outcome-review/DIRECTOR.md',scope='463same-task finite reference-led reconstruction after review qualification; max405, no new resources.'))
for p,v in kt['inputs'].items():
 if pk.file_hash(R/p)!=v:assert p in code,p;kt['inputs'][p]=pk.file_hash(R/p)
for p in paths:kt['inputs'][p]=pk.file_hash(R/p)
if n>=400:
 from arms463_active_inputs import selection
 archived=selection(b,kt['inputs'],[native['path']]);archive=D/f'active-inputs{n}.json'
 receipt=dict(version=1,task=T,cycle=n,authority=bind(D/'DIRECTOR.md'),purpose='Current-input closure only; all historical records/files preserved. No rule, proof, allowance, method or hash validation disabled.',prior_brief=bind(D/f'c{s["cycle"]}-brief.json'),current_parent=native,**archived,scope='Only inherited .blend inputs with no explicit current reference/boundary/operation binding and outside reviewed original/current lineage are archived. Expected historical hashes retained, no new archived-integrity claim. Fresh hash required if reactivated.')
 archive.write_text(json.dumps(receipt,indent=2)+'\n')
 for key in archived['source_bindings']:del b['source_bindings'][key]
 for path in archived['knowledge_inputs']:del kt['inputs'][path]
 b['source_bindings'][str(archive.relative_to(R))]=bind(archive);kt['inputs'][str(archive.relative_to(R))]=pk.file_hash(archive)
kp=D/f'knowledge-task{n}.json';kp.write_text(json.dumps(kt,indent=2)+'\n');q=pk.task_packet(R,kt);assert q['dispatch_ready'],q['blockers'];b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=q['packet_digest']);b['source_bindings'][str(kp.relative_to(R))]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
if phase=='plant':
 for ident,path,statement in [('director463','results/workflow463-outcome-review/DIRECTOR.md','463approves bounded462workflow implementation then reference-ledbotharmfix;10extra405ceiling, oldstop/historyretained.'),('outcome463','docs/knowledge/OUTCOME_REVIEW_463.md','Actual paired evidence and individual outcomes; no genericPASS or proxy of motion variation.'),('rejection460','results/nihang460-arm-review-failure/AUDIT.md','394botharmperformance rejected; reference plant/rein pose must be established before transfer.')]:
  if not any(x['id']==ident for x in src):src.append(dict(id=ident,binding=bind(path),lines=[1,7] if ident=='outcome463' else [1,3],category='direction' if ident=='director463' else 'constraints',status='adopted',required=True,statement=statement,scope='463same-task reference-arm correction; old90staticgoal superseded, horse/tail/camera/music protected.'))
for x in src:b['source_bindings'][x['binding']['path']]=bind(x['binding']['path']);x['binding']=bind(x['binding']['path'])
b.update(audience_result=outcome,strategy=method,early_proof=early,scope='One '+phase+'463causal unit with positive reference conditions; original task/history/405ceiling preserved.')
next(r for r in b['requirements'] if r['id']=='leader')['criterion']=anchor
for cr in b['production_contract397']['criteria']:
 cr['anchor']=next(r['criterion'] for r in b['requirements'] if r['id']==cr['id'])
 if cr['id']=='leader':cr.update(kind='judgment',cells=claim_ids,assessor='Agent actual paired reference/target images; Director fullspeedAVlater')
for rid,v in b['expert_plan']['realizations'].items():
 v.update(method=method,early_proof=early,failure_condition='Reference task pose mismatch, blocked/out-of-scope proof, source/contact/skin failure or unjudged critical cell blocks dependent work; anglevariation cannot close natural performance.')
 if rid=='leader':v['derivation']=anchor+' Actualreference plant and forward rein reach govern performance; older90staticgoal is obsolete.'
steps=[];ops=[]
def add(ident,recipe,deps,cls,requires,produces,parent=None):
 (nihang_patch.validate if recipe['operation']=='nihang_patch' else nihang_control.validate)(recipe)
 p=D/f'c{n}-{ident}-recipe.json';p.write_text(json.dumps(recipe,indent=2)+'\n');v=bind(p);b['source_bindings'][v['path']]=v;step=dict(id=ident,kind='proof',depends_on=deps,requirements=[r['id'] for r in b['requirements']],acceptance=early,native_recipe=v)
 if parent:step['native_parent']=parent
 steps.append(step);ops.append(dict(id=ident,**{'class':cls},requires=requires,produces=produces,prerequisite_steps=deps,recipe=v))
base=dict(frame=303,width=432,height=432,samples=4)
add('author463',dict(base,operation='nihang_patch',edits=[dict(kind=h.KIND,target='mounted leader',phase=phase,variant=variant)]),[],'integration' if phase=='transfer' else 'target',['target_form'] if prior else [],['transport'],native)
frames=list(h.TARGETS[phase]);frames=sorted(set(frames)|{303}) if phase=='hoist' else frames
if phase=='transfer':frames=[276,294,303,310,314,318,324,333,343,350,358,367]
views=[('A','leader_left_chain434'),('B','leader_left_chain434_reverse'),('Film','leader_fullrear455')] if phase=='plant' else [('A','rein441_R_chain'),('B','rein441_R_reverse_chain'),('Film','leader_fullrear455')] if phase=='rein' else [('L','leader_left_chain434'),('LB','leader_left_chain434_reverse'),('R','rein441_R_chain'),('RB','rein441_R_reverse_chain'),('Film','leader_fullrear455')]
if phase=='transfer':views=[('R','rein441_R_chain'),('RB','rein441_R_reverse_chain'),('L','leader_left_chain434'),('LB','leader_left_chain434_reverse'),('Film','leader_fullrear455')]
render_ids=[]
for suffix,view in views:
 ident='view'+suffix;deps=['author463']+render_ids if suffix=='Film' else ['author463'];produces=['transport', 'pose_form' if phase=='transfer' else 'target_form'] if suffix=='Film' else ['transport']
 add(ident,dict(base,operation='nihang_frames',height=768 if suffix=='Film' else 432,view=view,frames=frames),deps,'control',['transport'],produces);render_ids.append(ident)
d=b['production_contract397'];d.update(operations=ops,input_proofs=[])
if prior:d['input_proofs']=[dict(id=prior['id'],kind='target_form',artifact=native,conditions=prior['conditions'],consumer_steps=['author463'],requires_outcome_claims463=prior['conditions']['outcome463']['claims'])]
sc=d['scope'];sc.update(decision='keep',current_child=phase+'463',first_operation='author463',question=outcome,changes=[dict(domain=phase+'_reference_arm_interface',control='one_reference_task_pose')],discriminator=early,smaller_proof='Meaningful whole-arm target and actual reference comparison before interpolation.',success_next='Continue dependent micro-unit internally after actual qualified target; no routine Directorhandoff.',failure_next='Reject visible mismatch, replan owning pose/reference interface within exact405allowance; no passing via scalarvariation.',necessary_coupling='Shoulder/elbow/wrist/grasp/shaft or reins are necessary to one functional arm outcome.',coupling_counterexample='A neutral wrist and changingangle can coexist with wrong elbow/forearm/hand task pose.',prerequisites=['Actual463reviewqualification','Director463specificreference-reconstructionapproval','Exactsourceandpriortargetwhenrequired']);sc.pop('children',None);sc['evidence']['director463']=bind(D/'DIRECTOR.md');sc['evidence']['handler463']=bind(review)
u=b['work_unit'];u.update(id=phase+'463',phase=phase+'463',primary_outcome=outcome,allowed_domains=['Specified actor shoulder/elbow/wrist paths','Rigid local fists and their pole/rein interface','Diagnostic views'],frozen_domains=['Accepted horse80/rear/tail430','Camera425/environment/music','Torso/head/legs and other identities','Unchanged local finger shape'],edit_kinds=[h.KIND],operations=['nihang_patch','nihang_frames'],cycle_window=[395,405]);u['positive_criteria']=[dict(id='leader',reference_feature=anchor,comparison='Actual bound paired reference/candidate cells for'+','.join(claim_ids),failure='A known task-pose mismatch, absent paired cell or blocking contradiction rejects the unit.')];u['scope_decision'].update(allowance_binding=bind(D/'ALLOWANCE.json'),decision='keep',current_child=phase+'463',rationale='One independently judged functional arm phase; necessary hand/prop coupling, no unrelated appearance polish.',independent_judgment=outcome,worst_proof=early,considered_outcomes=[dict(id=phase+'463',disposition='current',criterion=outcome,reason='Current causal micro-unit'),dict(id='broad-leader-appearance',disposition='deferred',criterion='Face/wardrobe/saddle fidelity',reason='Outside arm correction')]);u['causal_experiment'].update(unknown=outcome,hypothesis=method,discriminator=early,success_prediction='Observed task pose agrees with reference positive features and constraints, not only differingnumbers.',failure_prediction='Near90shelf/rigid rein support or wrist/contact regression remains despite correcttransport.',failure_response=sc['failure_next'],evidence=[bind(review),bind('results/nihang460-arm-review-failure/AUDIT.md')]);u['scope_challenge'].update(observation='Explicit paired cells and original anchor persist; begin at actual plant, not only crest.',counterexample=sc['coupling_counterexample'],evidence=[bind(review),mb]);u['appearance_proof'].update(motion_source=native,poses=frames,views=[v for _,v in views],interfaces=['Shoulder/elbow/wrist/hand','Grounded or hoisted shaft','Reins/horse/wardrobe cuff','Later flag input']);u['dependencies']=[x for x in u['dependencies'] if x.get('disposition')!='revalidate']
guardpaths=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION)]:
 p=D/f'guard-{ident}-{pk.file_hash(R/"src/movie_factory/adapters/blender/nihang_arms463.py")[:10]}.json'
 v=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_arms463.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=bind('.runtime/context-hygiene/runs/arms463-reference-prelude/stdout.log'),checks=dict(closed_recipe=True,rigid_segments=True,source_phase=True,persist_before_abort=True),limitations='Code/numerical tests only; actual native skin and art not qualified.')
 p=D/f'guard-{ident}-{pk.digest(v)[:12]}.json'
 if p.exists():assert read(p)==v,'Guardfile immutable'
 else:p.write_text(json.dumps(v,indent=2)+'\n')
 b['source_bindings'][str(p.relative_to(R))]=bind(p);guardpaths.append(dict(id=ident,definition=definition,handler=v['handler'],writer=v['writer'],qualification=bind(p)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=bind(D/'DIRECTOR.md'),guards=guardpaths)
needed={x['binding']['path'] for x in src}|{x['native_recipe']['path'] for x in steps}
for k,v in list(b['source_bindings'].items()):
 if v['path'].endswith('-recipe.json') and v['path'] not in needed:del b['source_bindings'][k]
b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native')
(D/f'c{n}-brief.json').write_text(json.dumps(b,indent=2)+'\n');(D/f'c{n}-steps.json').write_text(json.dumps(steps,indent=2)+'\n')
with C.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);old=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='author463',next_operation_binding=ops[0]),f'arms463-{phase}{n}-scope')
C.revise(T,b,bind(D/'DIRECTOR.md'),'Director463adopts outcome review and reference-keyed both-arm reconstruction after460rejection; no older90goal/preservationproxy.',f'arms463-{phase}{n}-revision',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=bind(D/'DIRECTOR.md'),handler=bind(review),negative=bind('results/nihang460-arm-review-failure/AUDIT.md'))))
print('Prepared',phase,n,'native not launched')
