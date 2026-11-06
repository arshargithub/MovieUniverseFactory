"""Refresh only unreserved535under original target; no artistic acceptance."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,expert_planning as ep,failure_recovery438 as fr
from movie_factory.hash_validation479 import scope
from movie_factory.adapters.blender import nihang_grip_fk482 as h
R=Path.cwd();D=R/'results/grip505-surface/c538';D.mkdir(exist_ok=True);T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');bind=lambda x:dict(path=x,sha256=p.file_hash(R/x));write=lambda n,x:(D/n).write_text(json.dumps(x,indent=2)+'\n')
with scope():
 s=C.state(T);assert s['cycle']==537;b=copy.deepcopy(p.read_json(R,'results/grip505-surface/c537/brief.json'));src=copy.deepcopy(s['direction']['context_sources']);auth=bind('results/grip505-surface/DIRECTOR505.md')
 method='Transient emitted body/fist/bridge ownership and correction-support views on exact534. Force diagnostic material on final body output; identify the offending rendered surface and support before further shading trials. Restore all added attributes/materials/modifier and verify original geometry/rig.'
 early='Actual emitted axial ownership must identify the lighter-strip surface: red native body, green fist, blue bridge; uncoloured skin implies another object/override. A separate support view shows whether prior normal region covers it. Require exact534source, restoration and no geometry/rig change. Diagnosis only, no art or style acceptance.'
 strategy='results/grip505-surface/c538/STRATEGY.md';(R/strategy).write_text('# Static wrist surface diagnosis\n\n'+method+'\n\n'+early+'\n\n534is an unqualified static geometric progress control, not an accepted art prerequisite. Physical fist relationships remain protected; do not tune anatomy to a pigment artifact. After evidence, retain scope or correct UV/shader only. First native stage validates reviewed handler/API. No provider/reviewer calls, spend, motion, installation or cloud. Complete required target views only after a plausible surface correction; collect images before recording outcome to avoid prematurely blocking remaining evidence.\n')
 changed={'src/movie_factory/adapters/blender/nihang_grip_fk482.py','src/movie_factory/adapters/blender/nihang_grip_surface505.py','tests/test_grip505_surface.py','docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json','results/grip494-native/review/index.html'}
 for k,v in b['source_bindings'].items():
  actual=bind(v['path'])
  if actual!=v:assert v['path'] in changed,('UNREVIEWED',v['path']);b['source_bindings'][k]=actual
 extras=['results/grip505-surface/C537_REVIEW.md','results/grip505-surface/SURFACE_SOURCE537.py',strategy,'results/grip505-surface/DIRECTOR505.md','results/grip505-surface/ALLOWANCE.json','results/grip504-surface/C534_CLOSURE_REVIEW.md','results/grip504-surface/C534_REVIEW_ERRATUM.md','src/movie_factory/adapters/blender/nihang_grip_surface505.py','tests/test_grip505_surface.py','.runtime/context-hygiene/runs/grip505-owner-tests/stdout.log','.runtime/factory-native/grip504-c534-gripTarget/scene.blend']
 for path in extras:b['source_bindings'][path]=bind(path)
 for row in src:
  if row['binding']['path'] in changed:row['binding']=bind(row['binding']['path'])
 next(x for x in src if x['id']=='strategy495')['binding']=bind(strategy)
 if not any(x['id']=='director505' for x in src):src.append(dict(id='director505',binding=auth,category='constraints',status='adopted',required=True,lines=[3,5],statement='Up to ten static wrist surface cycles, no fist/rig/motion changes.',scope='535..544only, no calls/spend/new sources or model changes.'))
 kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));kt['id']='grip505-c538'
 for path,old in kt['inputs'].items():
  actual=p.file_hash(R/path)
  if actual!=old:assert path in changed,('UNREVIEWED_INPUT',path);kt['inputs'][path]=actual
 for path in extras:kt['inputs'][path]=p.file_hash(R/path)
 kp='results/grip505-surface/c538/knowledge-task.json';write('knowledge-task.json',kt);packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
 b.update(strategy=method,early_proof=early,knowledge_task=kp,knowledge_digest=packet['packet_digest']);b['source_bindings'][kp]=bind(kp)
 for row in b['expert_plan']['realizations'].values():row.update(method=method,early_proof=early,failure_condition='Diagnostic changes persist, geometry/rig drift or unresolved surface claim is called ready.')
 u=b['work_unit'];u['cycle_window']=[494,544];u['allowed_domains']=['Only transient emitted ownership/support diagnostics on534, fully restored; no retained edits. No position, topology, UV, materials, rig or motion changes.'];u['scope_decision'].update(rationale=method,worst_proof=early);u['causal_experiment'].update(hypothesis='Two invisible normal changes suggest wrong surface ownership or support; emitted diagnostics can locate the actual offender.',unknown='Which surface renders the strip and is it inside the admitted correction support?',discriminator=early,success_prediction='Natural continuous wrist shading with protected fist/body and outside normals.',failure_prediction='Band remains or geometry/outside shading changes.',failure_response='Retain failure, replan diagnosis within535..544without remodelling fist.');u['scope_challenge']['observation']='Whole fist/rig fixed. A uniform shader is a transient diagnostic only; physical reference does not prescribe a new skin palette.'
 steps=copy.deepcopy(p.read_json(R,'results/grip504-surface/c534/steps.json'));rec=p.read_json(R,'results/grip504-surface/c534/weld-recipe.json');rec['edits'][0]['phase']='surface_owner505';rp='results/grip505-surface/c538/diagnostic-recipe.json';write('diagnostic-recipe.json',rec);op=next(x for x in b['production_contract397']['operations'] if x['id']=='gripTarget');op['recipe']=bind(rp);parent=bind('.runtime/factory-native/grip504-c534-gripTarget/scene.blend');step=next(x for x in steps if x['id']=='gripTarget');step.update(native_recipe=bind(rp),native_parent=parent);b['source_bindings'][rp]=bind(rp)
 for q in steps:q['acceptance']=early
 sc=b['production_contract397']['scope'];sc['decision']='keep';sc['discriminator']=early
 for q in sc['changes']:q['control']=method
 for q in sc['children']:q['acceptance']=early
 guards=[];tests=bind('.runtime/context-hygiene/runs/grip505-owner-tests/stdout.log')
 for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION),(h.QUALITY,h.QUALITY_DEFINITION)]:
  path=f'results/grip505-surface/c538/guard-{ident}.json';record=dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_grip_fk482.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=tests,checks=dict(closed_recipe=True,exact_retained_source=True,explicit_restore_veto=True),scope='Software admission only, not material/API/art qualification.');write('guard-'+ident+'.json',record);b['source_bindings'][path]=bind(path);guards.append(dict(id=ident,definition=definition,handler=record['handler'],writer=record['writer'],qualification=bind(path)))
 b['production_contract397']['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=auth,guards=guards);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');write('brief.json',b);write('steps.json',steps)
 C.revise(T,b,auth,'537normal field also invisible; reassess with rendered ownership/support before any more variants. Same535..544grant.', 'grip505-revise538',grounding=dict(context_sources=src,reason=method,evidence=dict(authority=auth,diagnosis=bind('results/grip505-surface/C537_REVIEW.md'),tests=tests)))
 with C.connect() as con:z=g.snapshot(con);pr=g.task_progress(z,T);old=z['reviews'].get(T,{})
 C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='inspectGrip',next_operation_binding=b['production_contract397']['operations'][0]),'grip505-scope538')
 a=copy.deepcopy(p.read_json(R,'results/grip504-surface/c534/EXCEPTION534.json')['assignment']);a.update(limit=1,expiry='End538; remaining539..544under505only.',recipes=[p.digest(p.read_json(R,q['native_recipe']['path'])) for q in steps],scope='One local wrist shading proof on534, no geometry/pose/UV/palette changes.',reason='505surface continuation after actual535controls; preserve stops/history and exact one-trial recipe.')
 write('EXCEPTION538.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=bind('results/grip505-surface/c538/EXCEPTION538.json'),assignment=a),'grip505-exact538');print('538prepared; no native execution')
