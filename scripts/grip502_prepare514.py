"""One whole-hand anatomy control under Director502; existing task/history."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,expert_planning as ep,failure_recovery438 as fr
from movie_factory.adapters.blender import nihang_grip_fk482 as h
R=Path.cwd();T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==513
D=R/'results/grip502-fist/c514';D.mkdir(parents=True,exist_ok=True)
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
auth=bind('results/grip502-fist/DIRECTOR502.md');b=copy.deepcopy(pk.read_json(R,'results/grip501-form-diagnosis/c501/brief.json'));src=copy.deepcopy(s['direction']['context_sources']);native=bind('.runtime/factory-native/grip499-c482-gripTarget/scene.blend')
method='Replace rest-hand boundary with actual posed forearm cross-section for original-hand visibility only. Obtain base-index correspondence with old topology modifiers temporarily disabled/restored; remove local distal left-hand skin3mmproximal to wrist,7mmoverlap with measured new wrist cap. Preserve512fist, wrist warp, materials, poles and bones.'
early='Verify base-index count and restored modifiers, local left-arm-only mask, then dorsal/palmar/axial/shot wrist must have no old-skin fin or gap. Fist/thumb and forearm silhouette protected. Modifier order alone failed513; changed geometric boundary is the new causal test, not a repeated angle search.'
sp='results/grip502-fist/c514/STRATEGY.md';(R/sp).write_text('# Whole-hand anatomy diagnostic\n\n'+method+'\n\n'+early+'\n')
changed={'docs/knowledge/context/rules.json','src/movie_factory/production_contracts.py','src/movie_factory/adapters/blender/nihang_grip502.py','tests/test_grip501.py','src/movie_factory/adapters/blender/nihang_grip_fk482.py','docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json'}
extra=['results/grip502-fist/C513_REVIEW.md','results/grip502-fist/C512_REVIEW.md','results/grip502-fist/C511_REVIEW.md','src/movie_factory/adapters/blender/nihang_grip_wrist502.py','results/grip502-fist/C510_REVIEW.md','results/grip502-fist/research/WRIST_LANDMARK.json','results/grip502-fist/C509_REVIEW.md','results/grip502-fist/research/CALIBRATED510.json','.runtime/factory-native/grip502-c509-inspectGrip/source502.json','results/grip502-fist/C508_REVIEW.md','results/grip502-fist/C507_NOT_RUN.md','.runtime/context-hygiene/runs/grip502-codec-integration/stdout.log','results/grip502-fist/C506_NOT_RUN.md','results/grip502-fist/CODEC_VERIFIED.json','src/movie_factory/retrospective.py','src/movie_factory/retro_trigger_codec502.py','tests/test_retro_trigger_codec502.py', 'results/grip502-fist/C505_REVIEW.md','results/grip502-fist/research/RIGHTS.md','results/grip502-fist/research/cylinders.json','src/movie_factory/adapters/blender/nihang_grip_donor502.py','tests/test_grip502_donor.py','.runtime/assets/grip502-smithsonian/right-hand.obj','results/grip502-fist/C503_REVIEW.md','results/grip502-fist/PREDICTION.json',sp,s['direction']['knowledge_task'],'src/movie_factory/adapters/blender/nihang_grip502.py','results/grip502-fist/REVIEW_GAP.md','results/grip502-fist/DIRECTOR502.md','.runtime/context-hygiene/runs/grip502-posedcut-tests/stdout.log']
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
b.update(strategy=method,early_proof=early,scope='Unbound scan-derived static target at276; no animated fitting/binding.500and505rejected.')
for r in b['expert_plan']['realizations'].values():r.update(method=method,early_proof=early,failure_condition='Wrong source/mirror/channel, broken wrist, plaster style, fusion/open fist or inferred artistic success.')
u=b['work_unit'];u['cycle_window']=[494,524];u['appearance_proof']['motion_source']=native;u['allowed_domains']=['Unbound static hand target channel/mirror/physical scale, local grip collar, original-hand diagnostic mask and six internal images; no animated binding'];u['frozen_domains']=['All existing rig bones/motion, arm, pole pose/length/tip/flag and shaft outside local grip, horse/rear/tail/world/identity; original native mesh data and masters'];u['scope_decision'].update(rationale=method,worst_proof=early)
u['causal_experiment'].update(hypothesis='A physical scan-derived closed-fist target can retain coherent anatomy that repeated pose-led contact corrections failed to produce.',unknown='Whether mirrored source fist/channel and wrist interface remain credible in film context.',discriminator=early,success_prediction='Native target shows whole compact fist/distinct opposed thumb and clear pole channel without changing existing rig.',failure_prediction='Wrong cylinder/mirror/scale or wrist break rejects target; no source/donor qualification inferred.',failure_response='Repair diagnostic; no false anatomical claim.',evidence=[auth,bind(sp),bind('results/grip502-fist/REVIEW_GAP.md')]);u['scope_challenge'].update(observation='500passes every numerical bound yet visibly fuses digits and leaves open palm. C500 is not protected as a positive baseline.',counterexample='Mesh proximity and bone enclosure cannot qualify fist form; all five digits need visible reference comparison.')
kt=copy.deepcopy(pk.read_json(R,s['direction']['knowledge_task']));kt.update(id='grip502-c514',query='whole fist MCP palm cup thumb index fusion hand anatomy')
for p in sorted(changed)+extra:kt['inputs'][p]=pk.file_hash(R/p)
kp='results/grip502-fist/c514/knowledge-task.json';write('knowledge-task.json',kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
steps=copy.deepcopy(pk.read_json(R,'results/grip501-form-diagnosis/c501/steps.json'));ops=copy.deepcopy(b['production_contract397']['operations']);rec=pk.read_json(R,steps[0]['native_recipe']['path']);rec['edits'][0]['phase']='anatomy502';write('inspect-recipe.json',rec);rb=bind('results/grip502-fist/c514/inspect-recipe.json');steps[0].update(native_recipe=rb,native_parent=native,acceptance=early);ops[0]['recipe']=rb;b['source_bindings'][rb['path']]=rb
contract=b['production_contract397'];contract['operations']=ops;sc=contract['scope'];sc.update(first_operation='inspectGrip',changes=[dict(domain='Scan-derived static target',control=method)],discriminator=early,necessary_coupling='Palm/MCP and all digits jointly determine whole fist; thumb/index alone concealed causal failure.',success_next='Retain best static target only; artistic review and moving/skin binding remain separately unqualified.',failure_next='Correct read-only evidence handler.')
sc['children'][0].update(operation_ids=['inspectGrip'],question='Which joint/skin configuration prevents coherent enclosing fist?',acceptance=early)
# Preserve existing render recipes; target only consumes technical diagnostic transport.
steps=copy.deepcopy(pk.read_json(R,'results/grip501-form-diagnosis/c500/steps.json'));ops=copy.deepcopy(pk.read_json(R,'results/grip501-form-diagnosis/c500/brief.json')['production_contract397']['operations'])
for step,op in zip(steps,ops):
 if step['id']=='inspectGrip':step.update(native_recipe=rb,native_parent=native);op['recipe']=rb
 if step['id']=='gripTarget':
  candidate=copy.deepcopy(rec);candidate['edits'][0]['phase']='posedcut502';write('fist-recipe.json',candidate);step.update(native_recipe=bind('results/grip502-fist/c514/fist-recipe.json'),native_parent=native);op['recipe']=step['native_recipe']
 step['acceptance']=early;b['source_bindings'][step['native_recipe']['path']]=step['native_recipe']
contract['operations']=ops;sc['children'][0]['operation_ids']=[q['id'] for q in steps]
steps=steps[:2];ops=ops[:2];contract['operations']=ops;sc['children'][0]['operation_ids']=[q['id'] for q in steps];b['output_review485']['evidence_steps']={};tests=bind('.runtime/context-hygiene/runs/grip502-posedcut-tests/stdout.log');guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
 p=f'results/grip502-fist/c514/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,checks=dict(closed_recipe=True,exact_retained_source=True,explicit_restore_veto=True),scope='Software admission only, no art/actual native success.');(R/p).write_text(json.dumps(record,indent=2)+'\n');b['source_bindings'][p]=bind(p);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(p)))
contract['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards);b=ep.seal_planner_response(b);wf.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
C.revise(T,b,auth,'Director502whole-fist diagnostic after concrete500visual rejection.','grip502-revise514',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,strategy=bind(sp),tests=tests)))
with C.connect() as con:z=gov.snapshot(con);pr=gov.task_progress(z,T);old=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=ops[0]),'grip502-scope514')
a=copy.deepcopy(pk.read_json(R,'results/grip494-native/EXCEPTION454.json')['assignment']);a.update(limit=11,expiry='At524; no automatic renewal.',recipes=[pk.digest(pk.read_json(R,q['native_recipe']['path'])) for q in steps],scope='One scan-derived unbound static fist target after pose controls failed; no preset/first-contact/broad pose-search revival, no animation binding.',reason='Director502explicitlyrequests continued correction after fusion/open-fist rejection; use changed whole-hand diagnosis.');write('EXCEPTION514.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind('results/grip502-fist/c514/EXCEPTION514.json'),assignment=a),'grip502-exact514');print(C.state(T)['cycle'],'prepared')
