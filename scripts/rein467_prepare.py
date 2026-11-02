"""Refresh the unreserved409draft for the Director467starting-reach correction."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,failure_recovery438 as fr,planning_pipeline as pp
from movie_factory.adapters.blender import nihang_rein466 as h
R=Path.cwd();D=R/'results/rein467-start-reach';Old=R/'results/arms466-rein-response';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==409 and s['stage']=='BRIEFING' and not s['planning_artifacts'];n=409
bind=lambda p:dict(path=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p),sha256=pk.file_hash(Path(p) if Path(p).is_absolute() else R/p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
b=pk.read_json(R,str((Old/'c409-unreserved-rebased-brief.json').relative_to(R)));b=copy.deepcopy(b);src=copy.deepcopy(s['direction']['context_sources']);code=['src/movie_factory/adapters/blender/nihang_rein466.py','src/movie_factory/production_contracts.py','tests/test_rein466.py']
for k,v in b['source_bindings'].items():
 if pk.file_hash(R/v['path'])!=v['sha256']:assert v['path'] in code,v['path'];b['source_bindings'][k]=bind(v['path'])
paths=code+['results/rein467-start-reach/DIRECTOR.md','results/rein467-start-reach/STRATEGY.md','results/rein467-start-reach/HANDLER_REVIEW.md','results/rein467-start-reach/PREFLIGHT.json','docs/knowledge/REFERENCE_PAIRED_DELIVERY_467.md','.runtime/context-hygiene/runs/rein467-handler-tests/stdout.log','results/arms466-rein-response/C408_FRAME_REVIEW.json','results/arms466-rein-response/PHASE_AV_QUEUE_V2.json','results/arms466-rein-response/c408-media/source-index.json','.runtime/factory-native/rein466-c408-response466/scene.blend']
for p in paths:b['source_bindings'][p]=bind(p)
for ident,path,lines,cat,statement in [('director467',paths[3],[1,7],'direction','Starting rein reach should be straighter; compare original and always include reference clip with latest cut.'),('start467',paths[4],[1,16],'constraints','Local endpoint extension in276..310on408; later action unchanged; contact/source and cache controls before presentation.'),('paired467','docs/knowledge/REFERENCE_PAIRED_DELIVERY_467.md',[1,10],'direction','Original reference playback accompanies each Nihang cut at its native speed and labeled source frames.')]:
 src.append(dict(id=ident,binding=bind(path),lines=lines,category=cat,status='adopted',required=True,statement=statement,scope='Same rein loading-to-rise unit and shared six remaining slots; no other arm/horse edit.'))
# Reviewed excerpt selection: all original sources/roles/statuses stay bound.
for row in src:
 if row['id']=='response466':row['lines']=[14,18]
 if row['id']=='response466b':row['lines']=[1,5]
 if row['id']=='response466c':row['lines']=[13,16]
 if row['id']=='start467':row['lines']=[6,16]
write(D/'SOURCE_SELECTION.json',dict(reason='Full A/B/C history and current strategy read; extract prior failure/proof/clearance clauses plus current method. Preserve all IDs/full bindings/roles/authority. No cap increase or silent truncation.',selections={r['id']:r.get('lines') for r in src if r['id'] in {'response466','response466b','response466c','start467'}}))
kt=pk.read_json(R,b['knowledge_task']);kt=copy.deepcopy(kt);kt.update(id='rein467-start409',intent=b['intent'],phase='execution',pending_review=None)
for p in code:kt['inputs'][p]=pk.file_hash(R/p)
for p in paths:kt['inputs'][p]=pk.file_hash(R/p)
kp=D/'c409-knowledge-task.json';write(kp,kt);packet=pk.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];write(D/'c409-knowledge-packet.json',packet)
b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=packet['packet_digest']);b['source_bindings'][str(kp.relative_to(R))]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
method='Extend408initial hand reach locally with a smooth276..310endpoint correction; original lengths solve elbow. Preserve later310+pose/reins; prove actual source/contact before images and qualify late-frame reuse with310/331render controls. Reference playback accompanies cut at native speed.'
early='Actual296/303right/reverse/film openness versus408and original471/480; clearance zero, outside310+pose/reins guards and actual310/331cache controls before dense review.'
b.update(strategy=method,early_proof=early)
for req in b['requirements']:
 if req['id']=='leader':req['criterion']='Reference-led responsive rein support, with a visibly open starting reach and no new elbow/wrist/contact break; all continuous performance remains Director-pending.'
for rr in b['expert_plan']['realizations'].values():
 rr.update(method=method,early_proof=early,failure_condition='Still-folded starting reach, unnatural straight lock, wrist/cuff/contact failure, late-state regression or misleading reference playback blocks handoff.')
u=b['work_unit'];u['causal_experiment'].update(unknown='408starting reach is folded despite later support; can a local extension open it without changing later action?',hypothesis='A small smooth reach extension changes shoulder/elbow cooperation initially while preserving310+native source.',discriminator=early,failure_response='Reject visible extension lock/contact or later drift; retain reference and reassess endpoint construction within remaining grant.')
u['appearance_proof']['motion_source']=bind(paths[-1]);u['appearance_proof']['poses']=[296,303,310,314,318,324,331]
u['scope_challenge'].update(observation='Same independent rein micro-phase. Director467adds initial openness and paired playback; no acceptance of previous fluidity or spear.',counterexample='A straighter single still may introduce a locked/popping elbow or move the wrist into the horse.')
u['scope_challenge']['evidence']=[bind(D/'DIRECTOR.md'),bind(D/'STRATEGY.md')]
# Original target/allowed/frozen/manifest remain unchanged for the unreserved refresh.
ids=[r['id'] for r in b['requirements']];ops=[];steps=[]
def add(name,recipe,deps,cl='control',parent=None):
 p=D/f'c409-{name}-recipe.json';write(p,recipe);rb=bind(p);b['source_bindings'][rb['path']]=rb;op=dict(id=name,recipe=rb,**{'class':cl},requires=[] if name=='inspect467' else ['transport'],produces=['transport'],prerequisite_steps=deps);ops.append(op);st=dict(id=name,kind='proof',depends_on=deps,requirements=ids,acceptance=early,native_recipe=rb)
 if parent:st['native_parent']=parent
 steps.append(st)
base=dict(operation='nihang_patch',frame=303,width=432,height=768,samples=4)
add('inspect467',dict(base,edits=[dict(kind=h.KIND,target='mounted leader',phase='start_inspect',variant='follow-d')]),[],'control',bind(paths[-1]))
add('start467',dict(base,edits=[dict(kind=h.KIND,target='mounted leader',phase='start',variant='follow-d')]),['inspect467'],'target')
for name,view,w,hh,fs in [('phaseR','rein441_R_chain',432,432,[296,303,310,331]),('phaseRB','rein441_R_reverse_chain',432,432,[296,303,310]),('phaseFilm','leader_fullrear455',432,768,[296,303,310,331]),('denseR','rein441_R_chain',432,432,list(range(297,310))),('denseFilm','leader_fullrear455',432,768,list(range(297,310)))]:
 deps=['start467'] if name.startswith('phase') else ['start467','phaseR','phaseRB','phaseFilm']
 add(name,dict(operation='nihang_frames',frame=303,frames=fs,view=view,width=w,height=hh,samples=4),deps)
d=b['production_contract397'];d.update(operations=ops,input_proofs=[])
sc=d['scope'];sc.update(decision='keep',first_operation='inspect467',question=b['intent'],discriminator=early,smaller_proof='Actual296starting openness and contact before dense clips.',success_next='Director compares original reference playback with corrected initial support.',failure_next='Reject still-folded/locked reach or contact/regression; use remaining existing slots.',changes=[dict(domain='Initial rein reach',control='Small local endpoint extension of408with frozen310+state')])
sc['evidence'].update(director467=bind(D/'DIRECTOR.md'),strategy467=bind(D/'STRATEGY.md'))
guards=[]
for ident,definition in [(h.SOURCE_GUARD,h.SOURCE_DEFINITION),(h.GUARD,h.DEFINITION)]:
 p=D/f'c409-guard-{ident}.json';write(p,dict(status='PASS',guard=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_rein466.py'),writer=bind('src/movie_factory/failure_recovery438.py'),tests=bind('.runtime/context-hygiene/runs/rein467-handler-tests/stdout.log'),checks=dict(closed_payload=True,source_lineage=True,later_path_preserved=True,no_artistic_self_qualification=True),scope='Reviewed structural definition only; actual native output remains required.'));b['source_bindings'][str(p.relative_to(R))]=bind(p);guards.append(dict(id=ident,definition=definition,handler=bind('src/movie_factory/adapters/blender/nihang_rein466.py'),writer=bind('src/movie_factory/failure_recovery438.py'),qualification=bind(p)))
d['failure_policy438']=dict(version=1,purpose='production',scope_digest=fr.scope_digest(b),authority=s['revision_authority'],guards=guards)
needed={x['binding']['path'] for x in src}|{x['native_recipe']['path'] for x in steps}
for k,v in list(b['source_bindings'].items()):
 if v['path'].endswith('-recipe.json') and v['path'] not in needed:del b['source_bindings'][k]
b=ep.seal_planner_response(b);write(D/'c409-brief.json',b);write(D/'c409-steps.json',steps);write(D/'c409-grounding-sources.json',src)
reason='Director467starting reach correction and original reference playback. Same unreserved409target, original grant/limits; inspected code/test updates only. No new artistic acceptance.'
C.refresh_unstarted_bindings438(T,b,src,s['revision_authority'],dict(direction=bind(D/'DIRECTOR.md'),method=bind(D/'STRATEGY.md'),handler=bind(D/'HANDLER_REVIEW.md')), 'rein467-refresh409')
from movie_factory import production_governance as gov
with C.connect() as con:
 g=gov.snapshot(con);pr=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=ops[0]['id'],next_operation_binding=ops[0]),'rein467-scope409')
print('Refreshed409unreserved; remaining',C.governance_status(T)['remaining'])
