"""One whole-hand anatomy control under Director502; existing task/history."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_grip_fk482 as h
R=Path.cwd();T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==504
D=R/'results/grip502-fist/c505';D.mkdir(parents=True,exist_ok=True)
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/grip502-fist/DIRECTOR502.md');b=copy.deepcopy(pk.read_json(R,'results/grip501-form-diagnosis/c501/brief.json'));src=copy.deepcopy(s['direction']['context_sources']);native=bind('.runtime/factory-native/grip499-c482-gripTarget/scene.blend')
method='Pose-to-render correspondence control: same manual MCP-led8/-8/-10degree flexion redistribution on all four fingers; thumb base12X2Z and IP10X opposition toward index outer phalanx. Native anatomy503grounded, not preset-fist seating/first-contact/broad parameter search. Key static pose before each render; actual pose/skin drift before-after each render<=1e-5; four actual image vetoes before numerical reconciliation; Sol High only.'
early='Actual dorsal/palmar/axial/thumb images must show compact MCP-led fist and distinct crossing thumb/index; reject open palm/hooks/fusion. Actual pole intrusion<=3mm and non-hand skin/bones<=1e-5. Failed candidate remains unqualified; no motion or artistic approval.'
sp='results/grip502-fist/c505/STRATEGY.md';(R/sp).write_text('# Whole-hand anatomy diagnostic\n\n'+method+'\n\n'+early+'\n')
changed={'docs/knowledge/context/rules.json','src/movie_factory/production_contracts.py','src/movie_factory/adapters/blender/nihang_grip502.py','tests/test_grip501.py','src/movie_factory/adapters/blender/nihang_grip_fk482.py','docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json'}
extra=['results/grip502-fist/C504_REVIEW.md','results/grip502-fist/C503_REVIEW.md','results/grip502-fist/PREDICTION.json',sp,s['direction']['knowledge_task'],'src/movie_factory/adapters/blender/nihang_grip502.py','results/grip502-fist/REVIEW_GAP.md','results/grip502-fist/DIRECTOR502.md','.runtime/context-hygiene/runs/grip502-renderbind-tests/stdout.log']
for k,v in b['source_bindings'].items():
 actual=bind(v['path'])
 if actual!=v:assert v['path'] in changed,('UNREVIEWED',v['path']);b['source_bindings'][k]=actual
for p in sorted(changed)+extra:b['source_bindings'][p]=bind(p)
for row in src:
 if row['binding']['path'] in changed:row['binding']=bind(row['binding']['path'])
next(x for x in src if x['id']=='strategy495')['binding']=bind(sp)
src=[x for x in src if x['id']!='director502']
src.append(dict(id='director502',binding=auth,category='constraints',status='adopted',required=True,lines=[3,5],statement='Reject500thumb/index fusion and missing whole fist; twenty additional grip cycles.',scope='Same task, additional505..524 plus unused502..504; no motion, spend or critic calls.'))
b['source_bindings'][native['path']]=native
# Remove only leading/trailing blank/title-only lines from existing excerpts.
# Exact substantive text, IDs/status/roles and complete bound sources retained.
trimmed=[]
for row in src:
 if 'lines' not in row:continue
 lines=(R/row['binding']['path']).read_text().splitlines();a,z=row['lines'];old=[a,z]
 while a<z and (not lines[a-1].strip() or lines[a-1].lstrip().startswith('#')):a+=1
 while z>a and not lines[z-1].strip():z-=1
 if old!=[a,z]:row['lines']=[a,z];trimmed.append(dict(id=row['id'],before=old,after=[a,z],removed='Only boundary headings/blank lines; no instruction content.'))
write('source-boundary-trims.json',trimmed)
b.update(strategy=method,early_proof=early,scope='Read-only whole-hand anatomy at276, original482control;500rejected.')
for r in b['expert_plan']['realizations'].values():r.update(method=method,early_proof=early,failure_condition='Wrong source, incomplete actual mesh/matrices, restoration drift or inferred artistic success.')
u=b['work_unit'];u['cycle_window']=[494,524];u['appearance_proof']['motion_source']=native;u['allowed_domains']=['One fixed whole-hand joint redistribution and thumb opposition; measured evaluated local skin'];u['frozen_domains']=['Wrist/arm, pole and every non-hand bone/skin, accepted horse/rearing/tail/world/identity; original masters'];u['scope_decision'].update(rationale=method,worst_proof=early)
u['causal_experiment'].update(hypothesis='Fixed open MCP posture and thumb/index contact proxy are causal failures; whole-hand data distinguishes pose from anatomy/weights.',unknown='Which proximal joints and local skin prevent reference-shaped full fist?',discriminator=early,success_prediction='Native data identifies whole-hand anatomy without state drift.',failure_prediction='Missing actual neutral matrices, normals or restoration blocks correction.',failure_response='Repair diagnostic; no false anatomical claim.',evidence=[auth,bind(sp),bind('results/grip502-fist/REVIEW_GAP.md')]);u['scope_challenge'].update(observation='500passes every numerical bound yet visibly fuses digits and leaves open palm. C500 is not protected as a positive baseline.',counterexample='Mesh proximity and bone enclosure cannot qualify fist form; all five digits need visible reference comparison.')
kt=copy.deepcopy(pk.read_json(R,s['direction']['knowledge_task']));kt.update(id='grip502-c505',query='whole fist MCP palm cup thumb index fusion hand anatomy')
for p in sorted(changed)+extra:kt['inputs'][p]=pk.file_hash(R/p)
kp='results/grip502-fist/c505/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
steps=copy.deepcopy(pk.read_json(R,'results/grip501-form-diagnosis/c501/steps.json'));ops=copy.deepcopy(b['production_contract397']['operations']);rec=pk.read_json(R,steps[0]['native_recipe']['path']);rec['edits'][0]['phase']='anatomy502';write('inspect-recipe.json',rec);rb=bind('results/grip502-fist/c505/inspect-recipe.json');steps[0].update(native_recipe=rb,native_parent=native,acceptance=early);ops[0]['recipe']=rb;b['source_bindings'][rb['path']]=rb
contract=b['production_contract397'];contract['operations']=ops;sc=contract['scope'];sc.update(first_operation='inspectGrip',changes=[dict(domain='Whole-hand diagnostic',control=method)],discriminator=early,necessary_coupling='Palm/MCP and all digits jointly determine whole fist; thumb/index alone concealed causal failure.',success_next='One measured reference-led whole-fist construction.',failure_next='Correct read-only evidence handler.')
sc['children'][0].update(operation_ids=['inspectGrip'],question='Which joint/skin configuration prevents coherent enclosing fist?',acceptance=early)
# Preserve existing render recipes; target only consumes technical diagnostic transport.
steps=copy.deepcopy(pk.read_json(R,'results/grip501-form-diagnosis/c500/steps.json'));ops=copy.deepcopy(pk.read_json(R,'results/grip501-form-diagnosis/c500/brief.json')['production_contract397']['operations'])
for step,op in zip(steps,ops):
 if step['id']=='inspectGrip':step.update(native_recipe=rb,native_parent=native);op['recipe']=rb
 if step['id']=='gripTarget':
  candidate=copy.deepcopy(rec);candidate['edits'][0]['phase']='fist502a';write('fist-recipe.json',candidate);step.update(native_recipe=bind('results/grip502-fist/c505/fist-recipe.json'),native_parent=native);op['recipe']=step['native_recipe']
 step['acceptance']=early;b['source_bindings'][step['native_recipe']['path']]=step['native_recipe']
contract['operations']=ops;sc['children'][0]['operation_ids']=[q['id'] for q in steps]
b['output_review485']['evidence_steps']=copy.deepcopy(pk.read_json(R,'results/grip501-form-diagnosis/c500/brief.json')['output_review485']['evidence_steps']);tests=bind('.runtime/context-hygiene/runs/grip502-renderbind-tests/stdout.log');guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
 p=f'results/grip502-fist/c505/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,checks=dict(closed_recipe=True,exact_retained_source=True,explicit_restore_veto=True),scope='Software admission only, no art/actual native success.');(R/p).write_text(json.dumps(record,indent=2)+'\n');b['source_bindings'][p]=bind(p);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(p)))
contract['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards);b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'Director502whole-fist diagnostic after concrete500visual rejection.','grip502-revise505',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,strategy=bind(sp),tests=tests)))
with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);old=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip502-scope505')
a=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);a.update(limit=22,expiry='At524; no automatic renewal.',recipes=[pk.digest(pk.read_json(R,q['native_recipe']['path'])) for q in steps],scope='Exact482whole-hand diagnostic after502rejection only; no stopped fitting-method revival.',reason='Director502explicitlyrequests continued correction after fusion/open-fist rejection; use changed whole-hand diagnosis.');write('EXCEPTION505.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind('results/grip502-fist/c505/EXCEPTION505.json'),assignment=a),'grip502-exact505');print(C.state(T)['cycle'],'prepared')
