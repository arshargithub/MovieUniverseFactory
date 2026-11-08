"""One read-only correction to supply the exact admitted reference-view profiles."""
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
 s=C.state(T);N=s['cycle']+1;assert N<=626;E=D/f'c{N}-exact-view-v2';E.mkdir(exist_ok=True)
 b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/standing528/DIRECTOR528.md');parent=bind('.runtime/factory-native/wrist528-c617-sourceRead/scene.blend')
 b['strategy']='Read-only exact-profile completion.617dense audit_reference527 delegates to the same camera construction as stage_reference, but the admitted quality contract requires the literal stage_reference profile. Render its eleven required phase frames from unchanged617. Keep all prior evidence and profile requirements; no alias substitution, scene edit or art promotion.'
 b['early_proof']='Exact connection519_stage_reference276/279/281/282/286/290/294/296/297/300/301images with real native job/frame provenance. Pair with original video,617reverse/macro and618portrait delivery evidence. Actual schema/profile completion is not acceptance.'
 b['work_unit'].update(id='wrist528-exact-profile',operations=['nihang_save','nihang_frames'])
 b['work_unit']['causal_experiment'].update(unknown='Can literal required view-profile evidence be completed without modifying any native asset?',hypothesis='The existing exact stage_reference handler supplies missing profile-labelled proof images; numerical aliases cannot stand in for these actual records.',discriminator=b['early_proof'],success_prediction='Eleven genuine source-bound required views, no native authoring, complete retained evidence and no known scoped defects after observation.',failure_prediction='Any missing profile, changed source, render discrepancy or visible defect blocks the queue.',failure_response='Retain failure and repair affected evidence or active defect under the remaining original grant.')
 b['work_unit']['scope_decision'].update(rationale=b['strategy'],worst_proof='Plant/exit literal profile and provenance.',integration_proof=b['early_proof'])
 for row in b['expert_plan']['realizations'].values():row.update(method=b['strategy'],early_proof=b['early_proof'])
 rb=save('exact-reference-recipe.json',dict(operation='nihang_frames',frame=276,frames=[276,279,281,282,286,290,294,296,297,300,301],view='connection519_stage_reference',width=640,height=640,samples=4))
 sr=save('source-read.json',dict(operation='nihang_save',frame=276,width=640,height=640,samples=4))
 steps=[dict(id='sourceRead',kind='proof',depends_on=[],requirements=[r['id'] for r in b['requirements']],native_recipe=sr,native_parent=parent,acceptance='Read-only save/reopen of617before exact views, no authoring or art proof.'),dict(id='exactReference',kind='proof',depends_on=['sourceRead'],requirements=[r['id'] for r in b['requirements']],native_recipe=rb,acceptance=b['early_proof'])]
 d=b['production_contract397'];d.update(input_proofs=[],operations=[dict(id=x['id'],recipe=x['native_recipe'],requires=['transport'] if x['depends_on'] else [],produces=['transport'],prerequisite_steps=x['depends_on'],**{'class':'control'}) for x in steps])
 d['scope'].update(decision='change_method',first_operation='sourceRead',question=b['work_unit']['causal_experiment']['unknown'],discriminator=b['early_proof'],changes=[dict(domain='Actual required evidence profile',control='Existing exact reference camera, unchanged617asset; original criteria and quality conditions unchanged.')],smaller_proof='Read-only source save then eleven missing actual profiles.',success_next='Evidence-complete pending Director work-package review, no artistic qualification.',failure_next='Withhold queue and diagnose exact failure.')
 b['output_review485']['evidence_steps']={'exactReference':dict(criteria=['leader','grasp_form475'],role='progress')}
 for q in [parent,rb,sr,bind('results/wrist528/OBSERVATIONS618.md')]:b['source_bindings'][q['path']]=q
 for v in b['source_bindings'].values():assert p.file_hash(R/v['path'])==v['sha256'],('UNREVIEWED_DRIFT',v['path'])
 kt=copy.deepcopy(p.read_json(R,b['knowledge_task']));kt['id']=f'wrist528-c{N}';kt['inputs']={v['path']:v['sha256'] for v in b['source_bindings'].values() if not v['path'].endswith('knowledge-task.json')};kp=save('knowledge-task.json',kt)['path'];packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];save('knowledge-packet.json',packet);b.update(knowledge_task=kp,knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=bind(kp);b['source_bindings'][kp]=bind(kp)
 cap=p.read_json(R,s['direction']['context_expansion528']['path']);cap.update(sources_digest=p.digest(src),selection_review='All required source roles/statuses retained; only new exact-profile knowledge task binding. Same128KiB/64KiB approved bounds.');capb=save('CONTEXT.json',cap)
 pp.source_context(R,dict(context_sources=src,context_expansion528=capb));validate(R,b,steps);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native')
 for n,v in [(f'brief{N}.json',b),(f'steps{N}.json',steps)]:
  q=D/n;t=json.dumps(v,indent=2)+'\n';assert not q.exists();q.write_text(t)
 C.revise(T,b,auth,b['strategy'],f'wrist528-revise{N}',grounding=dict(context_sources=src,context_expansion528=capb,reason=b['strategy'],evidence=dict(authority=auth,parent=parent)))
 print('Prepared',N,'eleven exact required view profiles; no native edits.')
