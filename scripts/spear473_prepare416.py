"""One ordinary correction for actual fractional-clock grasp failure; no reset."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,failure_recovery438 as fr,retrospective as rt,production_governance as gov
R=Path.cwd();D=R/'results/spear471-side-drop/recovery1';O=D.parent;T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==415
bind=lambda p:dict(path=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p),sha256=pk.file_hash(Path(p) if Path(p).is_absolute() else R/p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
fail=bind('.runtime/factory-native/spear473-r1-c415-drop471/worker-status.json');ev=dict(film=bind('.runtime/factory-native/spear473-r1-c415-plantFilm/frame.png'),side=bind('.runtime/factory-native/spear473-r1-c415-plantL/frame.png'),actual_guard=fail,handler=bind('src/movie_factory/adapters/blender/nihang_spear471.py'),tests=bind('.runtime/context-hygiene/runs/spear473-upright-tests/stdout.log'))
with C.connect() as con:z=rt.snapshot(con,T)
trials={i:x for i,x in z['interventions'].items() if x['plan']==pk.digest(s['brief']) and 'result' not in x};keys={x['key'] for x in trials.values()};obs=[dict(requirement=k,status='FAIL' if k in {'__worker__','leader'} else 'NOT_TESTED',observation='Actual415has passing grip/ground/preservation/cloth/independent clearance, but qualified film303shows excessive shaft lean. Low side hand retained, pole needs upright strike and actual wrist/cuff proof. Existing underarm garment fault visible in source412reverse too, remains separate unaccepted appearance; no whole leader pass.') for k in keys];eid='spear473-upright415-outcome';batch=[dict(id=eid,action='outcome',data=dict(role='technical',attempt='spear473-r1-c415-drop471',observations=obs,evidence=ev))]
for i,x in trials.items():batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='ineffective' if x['key'] in {'__worker__','leader'} else 'inconclusive',observation='Source/image415pole lean rejected, retained low side-hand outcome.416upright shaft with coupled whole-hand orientation; wrist/cuff/new-cache checks before motion.',evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
b=copy.deepcopy(s['brief']);src=copy.deepcopy(s['direction']['context_sources']);kt=copy.deepcopy(pk.read_json(R,b['knowledge_task']));kt['id']='spear473-c416'
paths=['src/movie_factory/adapters/blender/nihang_hand433.py','tests/test_hand_clearance454.py','src/movie_factory/adapters/blender/nihang_spear471.py','.runtime/context-hygiene/runs/spear473-upright-tests/stdout.log',fail['path']]
for p in paths:kt['inputs'][p]=pk.file_hash(R/p);b['source_bindings'][p]=bind(p)
kp=D/'c416-knowledge-task.json';write(kp,kt);p=pk.task_packet(R,kt);assert p['dispatch_ready'],p['blockers'];write(D/'c416-knowledge-packet.json',p);b.update(knowledge_task=str(kp.relative_to(R)),knowledge_digest=p['packet_digest']);b['source_bindings'][str(kp.relative_to(R))]=bind(kp);next(x for x in src if x['id']=='controls')['binding']=bind(kp)
for g in b['production_contract397']['failure_policy438']['guards']:
 from movie_factory.adapters.blender import nihang_spear471 as h
 g['definition']=h.SOURCE_DEFINITION if g['id']==h.SOURCE_GUARD else h.DEFINITION
 g['handler']=bind(g['handler']['path']);old=pk.read_json(R,g['qualification']['path']);old.update(definition=g['definition'],handler=g['handler'],tests=ev['tests'],scope='Actual415film pole leaned excessively. Keep lowered hand path, rotate whole grasp/shaft upright, fit fixed station to ground. New pole-tilt guard strengthens target; wrist/cuff and full path require real images.52tests, no new native/artpass.');qp=D/('c416-guard-'+g['id']+'.json');write(qp,old);g['qualification']=bind(qp);b['source_bindings'][str(qp.relative_to(R))]=bind(qp)

# Strengthen missing reference-derived prop constraint without changing the goal.
method=b['strategy']+' Applied415image review: maintain upright planted shaft, reorient whole closed hand around unchanged wrist position, preserve all local finger relationships and original source shaft grasp. Refit the one fixed held station to ground; actual wrist/cuff must remain natural. No bent wrist is accepted from zero shaft tilt.'
early='Actual303left/reverse/filmFIRST: low hip-side hand AND upright grounded shaft, no extreme wrist/cuff/shoulder fault. Then275..324continuous normal-speed film and side path with reference450..505. Existing clothing is unaccepted context, not hidden or qualified.'
b.update(strategy=method,early_proof=early)
for row in b['expert_plan']['realizations'].values():row.update(method=method,early_proof=early)
u=b['work_unit'];u['causal_experiment'].update(hypothesis=method,discriminator=early,unknown='Can upright shaft and low hip-side hand coexist with natural wrist/cuff under the retained motion?',failure_prediction='Upright pole but extreme wrist twist, contact/flag or path discontinuity.',success_prediction='Actual upright strike with low side hand and natural grasp; slower lowering into quicker release.')
u['scope_challenge']['observation']='415low side hand passed but camera showed pole leaning diagonally; prop orientation was a missed positive reference constraint.'
b['production_contract397']['scope'].update(discriminator=early,smaller_proof='303actual planted shaft and wrist first; no full render until source/image pass.')
oldsteps=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['steps']);steps=[];ops=[]
for st in oldsteps:
 if st['id'].startswith(('fullFilm','fullSide')):continue
 recipe=copy.deepcopy(pk.read_json(R,st['native_recipe']['path']))
 if st['id'] in {'phaseL','phaseLB'}:recipe.update(frames=[275,289,303,314,324],frame=303)
 if st['id']=='phaseFilm':recipe.update(width=320,height=568,samples=2)
 if recipe.get('frames') and recipe['frame'] not in recipe['frames']:recipe['frame']=recipe['frames'][0]
 p=D/('c416-'+st['id']+'-recipe.json');write(p,recipe);st.update(native_recipe=bind(p),acceptance=early);steps.append(st)
for stem,view,w,hh,samples in [('fullFilm','leader_fullrear455',320,568,2),('fullSide','leader_left_chain434',256,256,1)]:
 for j,start in enumerate([275,290,305,320]):
  name=stem+str(j);recipe=dict(operation='nihang_frames',frame=start,frames=list(range(start,min(start+15,325))),view=view,width=w,height=hh,samples=samples);p=D/('c416-'+name+'-recipe.json');write(p,recipe);steps.append(dict(id=name,kind='proof',depends_on=['drop471','phaseL','phaseLB','phaseFilm'],requirements=[x['id'] for x in b['requirements']],acceptance=early,native_recipe=bind(p)))
for st in steps:
 rb=st['native_recipe'];b['source_bindings'][rb['path']]=rb;ops.append(dict(id=st['id'],recipe=rb,**{'class':'target' if st['id']=='drop471' else 'control'},requires=[] if st['id']=='inspect471' else ['transport'],produces=['transport'],prerequisite_steps=st['depends_on']))
b['production_contract397']['operations']=ops

b['production_contract397']['failure_policy438']['scope_digest']=fr.scope_digest(b);b=ep.seal_planner_response(b);write(D/'c416-brief.json',b);write(D/'c416-steps.json',steps)
with C.connect() as con:g=gov.snapshot(con);pr=gov.task_progress(g,T);prior=g['reviews'].get(T,{})
sc=b['production_contract397']['scope'];C.governance(T,'scope_review',dict(task=T,decision=sc['decision'],diagnostic=sc,effect_counts={k:v+prior.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=sc['first_operation'],next_operation_binding=b['production_contract397']['operations'][0]),'spear473-scope416')
C.revise(T,b,bind(O/'DIRECTOR.md'),'415actual film rejects diagonal spear.416fits upright shaft to low side hand; exact remaining470charge, strengthened veto, original history/counters retained. No new resources.', 'spear473-revise416',grounding=dict(context_sources=src,reason='Actual415shaft lean fails positive reference; upright shaft and low hand must coexist with natural wrist. Existing accepted horse/right and original limits/failure history retained.',evidence=ev))
print('416replanned; remainingbeforecharge',C.governance_status(T)['remaining'])

a=copy.deepcopy(pk.read_json(R,'results/spear471-side-drop/EXCEPTION_RECONCILIATION.json')['assignment']);a.update(limit=1,recipes=[pk.digest(pk.read_json(R,st['native_recipe']['path'])) for st in steps],scope='Final remaining470charge416: reference-side drop with upright shaft and necessary full275..324proof. Same original motion target; no new allowance or automatic variants.',expiry='One416charge or completed proof; no automatic renewal.');p=D/'EXCEPTION416.json';write(p,dict(decision='approve_governance_exception',task=T,human_source=bind(O/'DIRECTOR.md'),prior_approval=bind('results/spear470-continuation/DIRECTOR.md'),assignment=a));C.governance(T,'exception',dict(authority=bind(p),assignment=a),'spear473-exact-final416')
