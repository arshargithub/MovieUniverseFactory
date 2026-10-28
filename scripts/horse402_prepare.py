"""Reviewed402 administrative reallocation and source-first plan construction.
Never launches Blender or manufactures artistic PASS evidence.
"""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_allowance as pa,planning_pipeline as pp,expert_planning as ep,production_governance as gov
r=Path(__file__).resolve().parents[1];o=r/'results/horse402';c=wf.Controller(r,'.runtime/factory-entry.sqlite3');task='sikh335-supporting-appearance'
bind=lambda p:dict(path=p,sha256=pk.file_hash(r/p))
def write(n,v):
 p=o/n;p.write_text(json.dumps(v,indent=2)+'\n');return bind(str(p.relative_to(r)))
prior=pk.read_json(r,'results/horse402/prior-state.json');b=copy.deepcopy(prior['brief']);src=copy.deepcopy(prior['direction']['context_sources'])
for row in src:
 row['binding']=bind(row['binding']['path'])
 if row['id']=='strategy390':row['lines']=[8,9]  # Inspected rejected-method cause; obsolete graft recipe is not current construction.
src.append(dict(id='director402',category='direction',status='adopted',required=True,scope='Bounded free replacement-source qualification; old retired anatomy is not revived',statement='Park AWS and get going on horse, using the previously proposed conservative399qualification.',binding=bind('results/horse402/STRATEGY.md'),lines=[1,8]))
# Preserve original source metadata/roles. Current-state changes were401engineering
# and402park; all historical required sources remain available, not all active methods.
context_evidence=write('SOURCE_RECONCILIATION.json',dict(reviewed_changes=['docs/knowledge/CURRENT_PRODUCTION_STATE.md'],observation='401adds governance conformance; protected film excerpt23..27 unchanged. New402direction supersedes inherited-source construction, preserving all failures and accepted motion. Prior1019binding brief remains in canonical history; new plan carries only referenced dependencies.',evidence={p:bind(p) for p in ['results/workflow401/CLOSEOUT.md','results/horse402/STRATEGY.md','results/workflow399/SCREEN.md']}))
allow=write('ALLOWANCE.json',dict(decision='approve_additional_corrections',task=task,additional_corrections=8,prior_cycle=261,prior_max_corrections=261,director_reply='Park the aws backup for now, I am not gonna be in front of my laptop for several hours. Get going on horse',question='Proceed with the proposed399bounded free alternative-source qualification: conservative8shared cycles, at most4per candidate, no spending or old anatomy restart.',human_source=bind('results/horse402/REQUEST.md'),interpretation='Explicit instruction starts previously proposed bounded package; number is agent conservative ceiling, not a verbatim numerical Director reply.'))
# Exact fresh knowledge inputs. Exclude obsolete1019historical generated files.
inputs={row['binding']['path']:row['binding']['sha256'] for row in src}
for p in ['results/horse402/REQUEST.md','results/horse402/STRATEGY.md','results/horse402/ALLOWANCE.json','results/workflow399/ABHAY_METADATA.json','.runtime/assets/horse399-quarantine/abhay-source.glb','docs/knowledge/GOVERNANCE_CONFORMANCE_401.md']:
 inputs[p]=pk.file_hash(r/p)
t=dict(id='horse402-qualification',operation='modeling',entities=['nihang_horse','nihang_leader','renderer'],query='free replacement horse source rig chest anatomy reference pose deformation preservation micro appearance',intent='Qualify an unarmored free replacement horse without anatomy rebuilding; preserve accepted rearing intent.',phase='execution',inputs=inputs,execution_authority=dict(source='results/horse402/REQUEST.md',scope='Bounded free replacement-source qualification; no new spend'),open_decisions=[])
tb=write('knowledge-task.json',t);packet=pk.task_packet(r,t);write('knowledge-packet.json',packet);assert packet['dispatch_ready'],packet['blockers']
next(row for row in src if row['id']=='controls')['binding']=tb
grounding=dict(context_sources=src,knowledge_task=tb['path'],knowledge_digest=packet['packet_digest'],reason='Reviewed401source/engine reconciliation and402explicit source-method change; original task/history preserved.',evidence=dict(reconciliation=context_evidence,strategy=bind('results/horse402/STRATEGY.md')))
request=dict(text='Administrative402same-task conservative allowance amendment for free source qualification, not old anatomy revival',operations=['code','document'],rationale='No native dispatch; formal original-task continuation follows exact source/engine rebase.',amendment_task=task,authority=allow)
write('allowance-request.json',request);c.route_request('horse402-allowance',request)
if c.state(task)['max_corrections']==261:pa.extend(c,task,'horse402-allowance',allow,'horse402-extend',grounding=grounding)
# Build a source-only micro-appearance unit. Native form is NOT passed here.
b['intent']=t['intent'];b['scope']='Neutral whole-horse and forequarter source form, before rig adaptation.';b['strategy']='Import exact donor without executing embedded code; evaluate neutral source under matched diffuse lighting.';b['early_proof']='Neutral front/side/oblique wholehorse and chest, no anatomy edits.';b['audience_result']=b['intent']
criteria=dict(preservation='Protected accepted motion66/75/80andPashtun masters remain byte-identical; original source GLB and weights remain unchanged.',form='Neutral horse has supported connected chest, shoulder/upperforeleg origins and neck; no bulge, flat bib, membrane or distorted proportions.',interfaces='Native rig owns its skin; transforms and weights coherent; future rearing, rider/tack/rein/coat interfaces explicitly unqualified.',evidence='Actual fresh-open neutral front/side/oblique clay frames plus native inventory; no reference image or numerical proxy substituted for new form.',whole_look='Unarmored horse has credible whole forms and majestic proportions; diagnostic clay is not final same-film coat acceptance.',director_form_motion='Director313fullspeed rear judgment remains pending; no motion or production pass from neutral source proof.')
for q in b['requirements']:q['criterion']=criteria[q['id']]
u=b['work_unit'];u.update(id='horse402-neutral-source',phase='source_form',primary_outcome='An anatomically credible neutral replacement horse worth testing in the accepted rear',allowed_domains=['donor_import','diagnostic_camera','diagnostic_material'],frozen_domains=['source_masters','accepted_primary_action','leader','crowd','terrain','sound'],edit_kinds=['abhay_import402'],cycle_window=[262,265])
u['appearance_proof'].update(poses=[283],views=['abhay_front402','abhay_side402','abhay_oblique402'],interfaces=['chest/neck','chest/shoulder_upperleg','wholehorse/ground'])
for x in u['positive_criteria']:x.update(reference_feature=criteria[x['id']],comparison='Physical379references and source horse; old rejected surfaces are negative controls only.',failure='Visible unsupported mass, flat bib, separated limb root or deceptive source framing rejects.')
u['scope_decision'].update(decision='keep',allowance_binding=allow,rationale='Source neutral form is independently rejectable before rig adaptation; all coupled torso/limb context visible.',independent_judgment='Neutral form can reject an unsuitable source without inventing a rear.',coupled_context='Whole horse, shoulder, foreleg and neck visible with ground.',worst_proof='Unoccluded neutral frontal chest, then side/oblique.',integration_proof='Only after targetform, fit accepted rear and inspect raised/descent followed by continuous action.',considered_outcomes=[dict(id='source_form',disposition='current',criterion=criteria['form'],reason='Earliest source veto'),dict(id='pose_form',disposition='deferred',criterion='Same form through accepted high rear/descent',reason='Depends on credible source'),dict(id='finish',disposition='deferred',criterion='Leader/tack/coat integrated at film quality',reason='Do not finish unqualified source')])
u['causal_experiment'].update(unknown='Does a different complete free rigged source eliminate the inherited forequarter foundation problem?',hypothesis='A source with coherent neutral anatomy and independent skin can supply a viable deformation foundation without graft/sculpt campaigns.',method_family='free_donor_abhay402',discriminator='Neutral native clay rejects unsupported source before any retarget or finish.',success_prediction='Connected supported neutral forequarter and plausible whole horse.',failure_prediction='Source has visible low-poly anatomical simplification, unsupported chest or bad roots in neutral.',failure_response='Reject candidate if source requires reconstruction; do not repeat old anatomy method.',evidence=[bind('results/horse402/STRATEGY.md'),bind('results/workflow399/SCREEN.md')])
u['scope_challenge'].update(observation='Source form is the smallest independent go/no-go before coupled retargeting; no poseproof hidden in import.',counterexample='A plausible neutral horse may still collapse in rear. Passing this only unlocks that test.',evidence=[bind('results/horse402/STRATEGY.md')])
u['dependencies']=[dict(id='accepted_action80',binding=bind('.runtime/factory-native/sikh373-motion-c80-contact/scene.blend'),disposition='preserve',interfaces=['motion intent','action phases'],reason='Read-only source for later retarget; old vertices and failed rig are not invariants.'),dict(id='donor',binding=bind('.runtime/assets/horse399-quarantine/abhay-source.glb'),disposition='revalidate',interfaces=['mesh','skin','rig'],reason='Exact source transport now; art and pose unqualified.')]
b['knowledge_task']=tb['path'];b['knowledge_digest']=packet['packet_digest'];b['expert_plan']['beat_intents']={k:b['intent'] for k in b['expert_plan']['beat_intents']}
for beat in b['expert_plan']['beats']:beat['audience_read']=b['intent']
for m in b['expert_plan']['realizations'].values():m.update(method=b['strategy'],early_proof=b['early_proof'],failure_condition='Source anatomy or technical ownership fails; no color/detail camouflage.',reopening_trigger='Retargeted pose/film/material/contact changes invalidate affected qualification.')
# Fresh explicit dependency set, leaving old bloated snapshot intact.
b['source_bindings']={}
def collect(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:b['source_bindings'][v['path']]=bind(v['path'])
  else:
   for k,x in list(v.items()):
    if k!='source_bindings':collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
collect(b)
for row in src:b['source_bindings'][row['binding']['path']]=row['binding']
for p in list(inputs)+['scripts/horse402_prepare.py','src/movie_factory/adapters/blender/horse402.py','src/movie_factory/adapters/blender/nihang_patch.py','src/movie_factory/adapters/blender/nihang_control.py','src/movie_factory/production_contracts.py']:b['source_bindings'][p]=bind(p)
# Knowledge obligation set fresh, all mapped to relevant existing requirements.
b['knowledge_mapping']={q['id']:dict(requirements=['preservation','form','interfaces','evidence','whole_look'],reason='Apply source-first proof, protected masters, same-film floor and honest scoped evidence; no fullspeed self-approval.') for q in packet['obligations']}
#397source-form child before pose/continuous adaptation. No numerical anatomy proxy.
ids=[q['id'] for q in b['requirements']];image_ids=[q['id'] for q in b['requirements'] if not q['director_av']]
steps=[];ops=[]
for name,view in [('import',None),('front','abhay_front402'),('side','abhay_side402'),('oblique','abhay_oblique402')]:
 recipe=dict(operation='nihang_patch' if name=='import' else 'nihang_frames',frame=283,width=720,height=720,samples=12)
 if name=='import':recipe['edits']=[dict(kind='abhay_import402',target='abhay402')]
 else:recipe.update(frames=[283],view=view)
 rb=write(name+'-recipe.json',recipe);b['source_bindings'][rb['path']]=rb
 deps=[] if name=='import' else ['import']+([x['id'] for x in steps if x['id']!='import'])
 steps.append(dict(id=name,kind='proof',depends_on=deps,requirements=image_ids,acceptance='Actual source integrity and no hidden anatomy defect; image judgments separate from import transport.',native_recipe=rb))
 ops.append(dict(id=name,**{'class':'control' if name=='import' else 'target'},requires=[] if name=='import' else ['transport'],produces=['transport'] if name=='import' else ['target_form'] if name=='oblique' else [],prerequisite_steps=deps,recipe=rb))
scope=dict(question='Does the exact free source have credible connected neutral forequarter form before retargeting?',first_operation='import',success_next='Qualify targetform then pose retargeting',failure_next='Reject source; no anatomy rebuilding',smaller_proof='Unoccluded frontal source chest within wholehorse',coupling_counterexample='A cropped pectoral image can hide distorted body/foreleg proportions; retain wholehorse context.',discriminator='Native diffuse form under matched front/side/oblique, not textured preview',decision='split',prerequisites=[],changes=[dict(domain='horse_source',control='complete_source_replacement')],invariants=[dict(owner='director',condition='Accepted action intent and protected masters stay fixed; no armor/paidfallback')],evidence=dict(strategy=bind('results/horse402/STRATEGY.md')),current_child='source_form',children=[dict(id='source_form',question='Credible source anatomy?',acceptance='Neutral source image and ownership checks pass',depends_on=[],proof_kind='target_form',criteria=image_ids,operation_ids=['import','front','side','oblique']),dict(id='posed_form',question='Survives accepted rear?',acceptance='Raised/descent chest/neck/roots remain supported',depends_on=['source_form'],proof_kind='pose_form',criteria=image_ids,operation_ids=['retarget','pose_matrix']),dict(id='continuous_action',question='Faithful powerful living rear?',acceptance='Director313fullspeed action and downstream integration',depends_on=['posed_form'],proof_kind='continuous',criteria=['director_form_motion'],operation_ids=['preview'])])
b['production_contract397']=dict(version=1,family='free-donor-abhay402',capability='nihang-form',criteria=[dict(id=q['id'],kind='authority' if q['director_av'] else 'judgment' if 'image' in q['modes'] else 'evidence',critical=True,anchor=q['criterion'],assessor='Director313' if q['director_av'] else 'agent actual native comparison',coordinate_space='normalized donor world meters',profile='720px diffuse source diagnostic',invalidation='Source/pose/material/camera/criteria change reopens affected proof',references=['horse_form','accepted_film'],cells=['283:'+v for v in ['abhay_front402','abhay_side402','abhay_oblique402']],human_av=q['director_av'],threshold=None,comparator=None) for q in b['requirements']],feature_map={k:['continuous-forequarter-form'] for k in ids},scope=scope,operations=ops,input_proofs=[])
write('steps.json',steps)
b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
write('revised-brief.json',b)
wf.validate_brief(r,b,'production',prior['mode'])
if c.state(task)['cycle']==262:c.revise(task,b,bind('results/horse402/REQUEST.md'),'402changes source method from retired anatomy crafting to bounded free donor qualification; old findings remain failures.','horse402-revise',grounding=grounding)
print('ready',c.state(task)['cycle'],c.state(task)['max_corrections'],'sources',len(b['source_bindings']))
