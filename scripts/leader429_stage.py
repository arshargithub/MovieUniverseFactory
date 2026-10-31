"""Serial main-chat stage transport for the one current approved micro-task."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_contracts as pc,planning_pipeline as pp
R=Path.cwd();D=R/'results/nihang429-leader';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state(T);n=s['cycle'];b=json.loads((D/f'c{n}-brief.json').read_text());steps=json.loads((D/f'c{n}-steps.json').read_text());src=s['direction']['context_sources'];ids=[x['id'] for x in b['requirements']];p=pk.task_packet(R,pk.read_json(R,b['knowledge_task']))
# Validate every generated payload before any stage submission; tests of a handler
# do not establish validity of the later generated plan.
from movie_factory.adapters.blender.nihang_control import validate as validate_control
from movie_factory.adapters.blender.nihang_patch import validate as validate_patch
for step in steps:
 recipe=pk.read_json(R,step['native_recipe']['path'])
 (validate_patch if recipe.get('operation')=='nihang_patch' else validate_control)(recipe)
producers={}
ops={x['id']:x for x in b['production_contract397']['operations']}
for step in steps:
 recipe=pk.read_json(R,step['native_recipe']['path'])
 if recipe['operation'] in {'nihang_render','nihang_frames'}:
  assert any(producers.get(d) in {'nihang_patch','nihang_save'} for d in step['depends_on']),('Missing actual native producer',step['id'])
  assert any(producers.get(d) in {'nihang_patch','nihang_save'} and pk.read_json(R,next(x for x in steps if x['id']==d)['native_recipe']['path'])['frame']==recipe['frame'] for d in step['depends_on']),('Selected-state profile must match native producer',step['id'])
 for dep in step['depends_on']:
  assert ops[dep]['produces']==['transport'],('Premature art prerequisite before diagnostic',step['id'],dep)
 producers[step['id']]=recipe['operation']
(D/f'c{n}-recipe-preflight.json').write_text(json.dumps(dict(status='PASS',steps=[x['id'] for x in steps],scope='Actual closed payload schema only; no artistic or dependency qualification.'),indent=2))
g=dict(uses={x['id']:dict(disposition='apply',reason='Apply exact source statement under its declared scope;429leader/430tail authority supersedes dated construction assignments only, without changing their source status or deleting failures.',implication='Current child only; preserve exact horse/tail/camera and original history. Old anatomy methods remain retired and old flag cache invalid for current pole.') for x in src},knowledge_uses={x['id']:b['knowledge_mapping'][x['id']]['reason'] for x in p['obligations']},reconciliation='429approves25totalshared slots and428child graph;430accepts exact tail. Entry0read-only recipient inspection, then M1. Other scopes protected.',unresolved=[],reference_readiness=b['reference_readiness'])
d=dict(requirements=b['requirements'],beats=b['expert_plan']['beats'],derivations={k:{f:v[f] for f in pp.DERIVATION_FIELDS} for k,v in b['expert_plan']['realizations'].items()},context_mapping={x['id']:dict(requirements=ids,reason='Apply source-specific authority, scope and current causal/interface implications; current Entry0does not implement historical body/garment assignments.') for x in src},knowledge_mapping=b['knowledge_mapping'],reference_readiness=b['reference_readiness'],reference_mapping=b['reference_mapping'])
st=dict(brief=b,steps=steps,method_choice=dict(chosen=b['strategy'],alternatives='Blind bone edits, wholesale old scene import or unhide/retime old flag would assume unqualified owners/clocks. Actual fixed diagnostic first.',evidence_status='hypothesis',discriminating_test=b['early_proof']),resource_scope='One of25shared slots, one worker, no new spend/model/cloud. Existing finite original/ancestor limits retained.',replan_triggers='Unknown owner/cache or frozen-state drift vetoes art; two ineffective attempts require applied unit/reference/method reassessment.')
child=b['production_contract397']['scope']['current_child']
if child=='M2':
 g['reconciliation']='M1actual338pose/contact source qualified; retain original history/grant and430tail approval. CurrentM2tests existing recovery/permission first, no authoring. Final look/flag/AV remain separate.'
 st['method_choice']['alternatives']='Adding arbitrary lift/head turn before testing existing source could break supported contact and waste effort. Current control tests whether clearer M1plant makes existing hoist purposeful.'
 st['replan_triggers']='Unclear signal/attention, permanent face obstruction or actual contact/phase fault triggers exact observed-cause repair under same source/grant; no artist pass from no-edit persistence.'
if child=='M3':
 g['reconciliation']='M1/M2pose proofs ground exact current source; currentM3first observes inherited right grip, then bounded432upper response. Horse/pelvis/pole/wrist paths and tail/camera/audio remain exact; appearance/flag/AV unqualified.'
 st['method_choice']['alternatives']='Keep rigid passenger source, add arbitrary sine sway, or change horse/root/hand trajectories. Current actual root-driven upper response tests the causal body/neck/arm coupling while preserving support.'
 st['replan_triggers']='Source hand defect stops before body target and triggers independent scope split; candidate support/neck/attachment/preservation failure vetoes. Two ineffective experiments require applied reassessment under same grant.'
if child=='Entry0' and n in (341,342,343,344,345):
 g['reconciliation']='Director431 invalidates prior credible rein clasp;432 requires independent spear hand inspection. M1/M2 hand-dependent proofs invalidated. Source339 and frozen horse/tail/camera/audio preserved. Inspect no-edit source, then declared neutral finger333 derivatives only; no production grip/actor qualification.'
 for row in g['uses'].values():row['implication']='Apply current hand source/negative control scope; preserve original authority/history/frozen masters. Actual A/B axes are geometric, not presumed palm/back.'
 st['method_choice']['alternatives']='Repeat shaded silhouette judgment, assume chirality, or mirror right-side correctness. Rejected: prior grip363 already used an assumed sign and Director431 caught backward curl. Actual both-side source/rest geometry precedes anatomical correspondence and correction.'
 st['replan_triggers']='Missing actual hand region, ambiguous palm mapping, source drift or inherited wrong grip cannot art-pass. Controls establish technical data only; HR and HL need independent anatomical/reference and prop/cuff proof before body work.'
if child=='HL1':
 g['reconciliation']='431rein false pass and433spear thumb/wrist failures remain explicit.345actual neutral/shaft and333arm data ground HL1only. M1/M2hand admissions remain invalid; no reliance on them as current art. Known hand/shaft geometry is frozen for support-only causal test, not passed.'
 st['method_choice']['alternatives']='Twist the wrist alone, change the shaft/camera, or repair fingers while retaining the extreme forearm angle. Closed434instead tests the valid elbow-circle solution with all hand/pole/horse matrices fixed; actual sleeve/shoulder pictures can veto.'
 st['replan_triggers']='No wrist alignment improvement, unnatural elevated elbow/cuff/shoulder, or any frozen hand/pole/horse drift vetoes HL1. Known grip/contact failure belongs to HL2and cannot be admitted by this support proof.'
if child=='HL2a':
 g['reconciliation']='Actual345shaft penetration and433thumb/wrist failures remain open;346support poses retained source-specifically.435moves grasp slightly, so support is re-solved and rechecked, not presumed inherited. Native left precurve and independent real grip reference ground four-digit target; thumb articulation explicitly remains failed.'
 st['method_choice']['alternatives']='DIP-onlyunbend leaves index/pinky through shaft; capsule-onlyoptimization can shift shaft into palm. Current bounded solution includes palm envelope and actual skin/palm veto before images. No algorithm or proxy can qualify the grasp alone.'
 st['replan_triggers']='Any digit2..5or palm deep skin penetration rejects before context renders. Known thumb failure remains outside this four-digit unit and blocks whole grasp. New hand shift requires actual wrist/elbow/cuff and frozen shaft/horse proof.'
if child=='HL2b':
 g['reconciliation']='349actual skin falsifies capsule fitting. Merge shared palm/finger/thumb grasp into HL2b; no four-digit pass inherited. Correct thumb IP and fit actual native skin, then reprove arm/phase/contact. Horse/tail/camera/music/right/torso protected; original355cap.'
 st['method_choice']['alternatives']='Continue proxy tuning or freeze the failed thumb/palm while qualifying fingers. Rejected after actual349skin evidence.436uses actual evaluated skin, bounded inward joints and supported arm; reference/context judgment still vetoes numerical fit.'
 st['replan_triggers']='Skin/shaft, thumb/index or joint-direction failure, poor actual closure/support/cuff, or frozen-state drift vetoes. Score/worker success cannot pass. No new grant or hidden LLM cycles; fixed numeric search is logged.'
if n>=351 and child=='HL2b':
 g['reconciliation']='438adopts tested failure/recovery and conserved scope projection.351repeats350source/seed/goal with telemetry only; original355ceiling/five remaining slots, expired434not reused. All required old source statuses/statements preserved.'
 st['method_choice']['alternatives']='Blind target/guard changes and expired350reuse rejected; collect actual cause first.'
 st['resource_scope']='Original355ceiling, one worker, no new spend/model/cloud.'
 st['replan_triggers']='Any preservation rejection blocks images; UNKNOWN permits diagnosis only. Actual skin/thumb/support still veto a numerical success; next method changes require existing scope/retro and finite authority.'
if n>=354 and child=='HL2b':
 g['reconciliation']='438continuation;353actual guard isolated thumb reproduction at300, all frozen domains exact. Current repair preserves the requested matrices and asserts identical fitted vector; original355ceiling.'
 st['method_choice']['alternatives']='Retargeting the thumb, relaxing1e-5 or re-running aesthetic fit variants rejected. Reconstruct local channels against achieved parent matrices, then actual native guards/images veto.'
for stage,a in [('GROUNDING',g),('DERIVING',d),('STRATEGIZING',st)]:
 s=c.state(T)
 if s.get('planning_step')!=stage:continue
 q=pc.expand_packet402(c.packet(T));v=dict(input_digest=q['planning_input_digest'],outcome='complete',artifact=a);(D/f'c{n}-{stage.lower()}.json').write_text(json.dumps(v,indent=2));c.submit(T,q['actor'],q['ticket'],v,f'leader429-c{n}-{stage.lower()}')
print(c.state(T)['planning_step'])
