import json,copy
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,production_governance as gov,retrospective as rt
from movie_factory.adapters.blender.nihang_control import validate
from movie_factory.adapters.blender.nihang_patch import validate as pv
R=Path.cwd();O=R/'results/nihang429-leader';D=R/'results/nihang431-grip';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state(T);assert s['cycle']==342;b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources'])
def bind(p):return dict(path=p,sha256=pk.file_hash(R/p))
ev=dict(findings=bind('results/nihang431-grip/BILATERAL_FINDINGS.md'),tests=bind('results/nihang431-grip/handler-tests-shaft.log'),authority=bind('results/nihang431-grip/DIRECTOR432_BOTH_HANDS.md'))
with c.connect() as con:rs=rt.snapshot(con,T)
for eid,x in rs['interventions'].items():
 if x['plan']==pk.digest(b) and 'result' not in x:
  outcome=next((o for o in reversed(list(rs['outcomes'].values())) if o.get('plan')==pk.digest(b)),None) if isinstance(rs.get('outcomes'),dict) else None
# The previous actual FAIL outcomes remain; no invented effectiveness label.
for k,v in b['source_bindings'].items():
 if v['path']!=b['knowledge_task'] and pk.file_hash(R/v['path'])!=v['sha256']:
  assert v['path']=='src/movie_factory/adapters/blender/nihang_hand433.py',v['path'];b['source_bindings'][k]=bind(v['path'])
for v in ev.values():b['source_bindings'][v['path']]=v
p='results/nihang431-grip/reference/anatomy-preview.webp';b['source_bindings'][p]=bind(p)
newref=dict(id='anatomy433',binding=bind(p),role='directional_design',unit_required=False,authority='Anatomy for Sculptors publicly viewable publisher preview; reference-only anatomical correspondence, not production asset.',scope='Palmar pads, thumb side, MCP line and digit hierarchy only.',fidelity='Anatomical orientation only.',allowed_variation='Character surface/style/skin fixed; not an appearance redesign.',not_authority='Not a literal target for a grip, motion, likeness, clothing or distribution licence.',aspects=[dict(id='palmar_landmarks',instruction='Map actual native neutral palm/dorsum/thenar/thumb/MCP against this independently labelled palmar view before signed flexion judgment.',requirements=['geography','leader'])]);b['references'].append(newref);b['reference_plan']['anatomy433']=dict(reference_digest=pk.digest(newref),application=newref['scope'])
for x in b['expert_plan']['realizations'].values():
 if set(x.get('reference_ids',[]))&{'hand431_negative'}:x['reference_ids'].append('anatomy433')
b.update(intent='Bilateral neutral landmark and spear surface diagnostics before hand repair.',strategy='Separate native333neutral derivatives R/L from unchanged339source. Closed433resets only one side fingers/metacarpals; actual wrist retained. Render opposing neutral sides with source objects temporarily unlinked after evaluated-skin extraction, restoring memberships after render. Sample actual original spear cylinder/evaluated finger surfaces before neutral edits. No anatomy/production PASS.',early_proof='Neutral R/L A/B/edge controls against independently labelled palmar anatomy preview and342known right-negative; actual shaft-skin distances at294/303/314/333/350/367.',scope='343technical neutral/source-control only; original355cap, protected production masters and failed342isolation evidence retained.')
steps=[];ops=[]
def add(name,r,deps,parent=None):
 (pv if r['operation']=='nihang_patch' else validate)(r);p=O/f'c343-{name}-recipe.json';p.write_text(json.dumps(r,indent=2));binding=bind(str(p.relative_to(R)));b['source_bindings'][binding['path']]=binding;step=dict(id=name,kind='proof',depends_on=deps,requirements=[q['id'] for q in b['requirements']],acceptance='Actual neutral/source transport; no anatomy or grip PASS.',native_recipe=binding)
 if parent:step['native_parent']=parent
 steps.append(step);ops.append(dict(id=name,**{'class':'control'},requires=['transport'] if deps else [],produces=['transport'],prerequisite_steps=deps,recipe=binding))
for side in ['R','L']:
 name=side+'_rest';add(name,dict(operation='nihang_patch',frame=333,width=432,height=432,samples=8,edits=[dict(kind='mounted_hand433_control',target='mounted leader',state='rest',side=side)]),[],bind('.runtime/factory-native/leader429-c339-m2_source/scene.blend'))
 for view in ['A','B','edge']:add(side+'_'+view,dict(operation='nihang_frames',frame=333,frames=[333],view=f'hand433_{side}_{view}',width=432,height=432,samples=8),[name])
d=b['production_contract397'];d['operations']=ops;sc=d['scope'];entry=next(x for x in sc['children'] if x['id']=='Entry0');entry.update(operation_ids=[x['id'] for x in steps],question=b['intent'],acceptance='Actual native neutral/opposing controls, temporary isolation restored, source wrist unchanged; actual surface distances reported without anatomical self-certification.');sc.update(first_operation='R_rest',question=b['intent'],smaller_proof=b['early_proof'],discriminator=b['early_proof'],changes=[dict(domain='hand_source_controls',control='neutral333_and_source_shaft')],evidence=ev)
u=b['work_unit'];u.update(id='grip433-Entry0-c343',primary_outcome=b['intent'],allowed_domains=['diagnostic_finger_basis333','isolated_diagnostic_views','source_surface_report'],frozen_domains=['source_masters','horse80_tail430','camera425_music','other_character_motion_geometry','production_grip_acceptance']);u['causal_experiment'].update(discriminator=b['early_proof'],hypothesis='Native neutral/thumb/MCP geometry with independent palmar labels distinguishes right reversed curl from separate left shaft/thumb issues.',evidence=list(ev.values()));u['scope_decision']['worst_proof']=b['early_proof'];u['scope_challenge']['evidence']=list(ev.values())
for x in b['expert_plan']['realizations'].values():x.update(method=b['strategy'],early_proof=b['early_proof'])
b['expert_plan']['beat_intents']={'exchange':b['intent']};b['reference_readiness']['decisions']={k:dict(v,reason='Actual native source/neutral and independent labelled palmar publisher preview ground technical anatomical correspondence only. Corrected grip/contact still not qualified.') for k,v in b['reference_readiness']['decisions'].items()}
kt=pk.read_json(R,b['knowledge_task']);kt.update(id='grip433-neutral343',intent=b['intent'])
for p in kt['inputs']:
 if pk.file_hash(R/p)!=kt['inputs'][p]:assert p=='src/movie_factory/adapters/blender/nihang_hand433.py',p
 kt['inputs'][p]=pk.file_hash(R/p)
for x in ev.values():kt['inputs'][x['path']]=x['sha256']
(O/'knowledge-task.json').write_text(json.dumps(kt,indent=2));packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];(O/'knowledge-packet.json').write_text(json.dumps(packet,indent=2));b['knowledge_digest']=packet['packet_digest'];b['source_bindings'][b['knowledge_task']]=bind(b['knowledge_task']);next(x for x in src if x['id']=='controls')['binding']=bind(b['knowledge_task']);b=ep.seal_planner_response(b);(O/'c343-brief.json').write_text(json.dumps(b,indent=2));(O/'c343-steps.json').write_text(json.dumps(steps,indent=2));wf.validate_brief(R,b,'production','local_native')
c.revise(T,b,ev['authority'],'Actual342diagnosis preserves original431failure; neutral landmark and shaft-surface controls close orientation/contact uncertainty. Fix temporary isolation technically, no cap/resource/authority change. Separate HR/HLthenbody.', 'grip433-neutral343',grounding=dict(context_sources=src,reason='Actual neutral controls and primary anatomy publisher reference for bilateral orientation; original source statements/authority retained.',evidence=ev))
with c.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);old=g['reviews'].get(T,{})
c.governance(T,'scope_review',dict(task=T,decision='split',diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='R_rest',next_operation_binding=ops[0]),'grip433-neutral343-scope');print('343neutral/shaft controls prepared')
