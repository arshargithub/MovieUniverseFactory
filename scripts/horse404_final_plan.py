"""Last approved269: discriminate rest-relative alignment from source-skin failure."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,expert_planning as ep,retrospective as rt
r=Path(__file__).resolve().parents[1];o=r/'results/horse402';c=wf.Controller(r,'.runtime/factory-entry.sqlite3');task='sikh335-supporting-appearance';s=c.state(task);b=copy.deepcopy(s['brief']);bind=lambda p:dict(path=p,sha256=pk.file_hash(r/p))
def write(n,v):
 p=o/n;txt=json.dumps(v,indent=2)+'\n'
 if p.exists():assert p.read_text()==txt,n
 else:p.write_text(txt)
 return bind(str(p.relative_to(r)))
ev={'rejection':bind('results/horse402/pose404-rejection.json'),'actual333':bind('.runtime/factory-native/horse404-pose_front/frame-0333.png'),'actual339':bind('.runtime/factory-native/horse404-pose_front/frame-0339.png')}
with c.connect() as con:rv=rt.snapshot(con,task)
pending={k:v for k,v in rv['interventions'].items() if v['effect_required'] and 'result' not in v}
if pending:
 observations=[dict(requirement=v['key'],status='FAIL' if v['key']!='director_form_motion' else 'NOT_TESTED',observation='Actual268 highrear/descent fails loaded breast and foreleg-root form; rest preservation and neutral form did not establish posed viability. No fullspeed or DirectorAV pass.',foundation=v['key']!='director_form_motion') for v in pending.values()]
 c.retrospective(task,'outcome',dict(role='diagnostic',attempt='268-rest-relative-mapping-rejected',observations=observations,evidence=ev),'horse404-268-causal-outcome')
 for admission,v in pending.items():
  evaluation=dict(admission_event=admission,outcome_event='horse404-268-causal-outcome',result='inconclusive' if v['key']=='director_form_motion' else 'ineffective',observation='Mapping experiment fails visible posed breast/root form; neutral source remains separate. Source skin inadequacy versus baseline-axis mismatch not yet distinguished.',evidence=ev)
  c.retrospective(task,'evaluate',dict(key=v['key'],evaluation=evaluation),'horse404-268-effect-'+v['key'])
b['strategy']='Absolute anatomical joint-segment aiming on unchanged donor skin, retaining torso/root source timing and measured hind support. This replaces rest-relative limb rotation transfer; no sculpt or reweight.'
b['early_proof']='333 and339 front first; inspect supported chest/foreleg roots against actual failed268 and physical reference. On failure stop this donor test; no previews or anatomy campaign.'
b['expert_plan']['realizations']['posed_form'].update(method=b['strategy'],early_proof=b['early_proof'])
u=b['work_unit'];u.update(id='horse404-final-alignment',edit_kinds=['abhay_retarget_aim404'],cycle_window=[269,269]);u['causal_experiment'].update(unknown='Was268 collapse caused by rest-relative axis calibration or intrinsic source skin?',hypothesis='Absolute anatomical segment aims correct limb orientation on the existing mesh without inherited-rest axis mismatch.',discriminator='Actual same333/339views against268failure, with identical mesh/weights, torso motion and grounding.',failure_response='Reject donor for this action if chest/roots remain unsupported; no further source reconstruction.',failed_alternatives=u['causal_experiment']['failed_alternatives']+['268 rest-relative world-rotation deltas: hollow chest and descent web.'],evidence=list(ev.values())+[bind('results/horse402/neutral403-proof.json')])
u['scope_decision'].update(rationale='One last causal axis-alignment test in remaining269; no geometry/skin editing.',worst_proof=b['early_proof'])
u['scope_challenge'].update(observation='Surgical mapping control, fixed source; source skin failure remains a plausible bounded rejection.',counterexample='Correct semantic bone directions may still reveal skin weights unsuitable for a rear.',evidence=list(ev.values()))
steps=pk.read_json(r,'results/horse402/pose404-steps.json');d=b['production_contract397'];ops=d['operations']
for step,op in zip(steps,ops):
 recipe=pk.read_json(r,step['native_recipe']['path'])
 if step['id']=='retarget':recipe['edits'][0]['kind']='abhay_retarget_aim404'
 rb=write('final269-'+step['id']+'-recipe.json',recipe);step['native_recipe']=rb;op['recipe']=rb
 d['scope']['changes']=[dict(domain='donor_pose',control='absolute_anatomical_segment_aim')]
 d['scope'].update(question=u['causal_experiment']['unknown'],failure_next='Reject source for this rear without anatomy rebuilding',discriminator=u['causal_experiment']['discriminator'])
for p in list(b['source_bindings']):
 if p.startswith('src/movie_factory/'):b['source_bindings'][p]=bind(p)
for p in ['scripts/horse404_final_plan.py','src/movie_factory/adapters/blender/nihang_patch.py','src/movie_factory/adapters/blender/horse402.py']:
 b['source_bindings'][p]=bind(p)
for x in ev.values():b['source_bindings'][x['path']]=x
for op in ops:b['source_bindings'][op['recipe']['path']]=op['recipe']
src=copy.deepcopy(s['direction']['context_sources']);t=pk.read_json(r,b['knowledge_task']);t.update(id='horse404-final269',intent=b['intent'],inputs={p:x['sha256'] for p,x in b['source_bindings'].items()})
tb=write('final269-knowledge-task.json',t);packet=pk.task_packet(r,t);assert packet['dispatch_ready'],packet['blockers'];write('final269-knowledge-packet.json',packet);b.update(knowledge_task=tb['path'],knowledge_digest=packet['packet_digest']);next(x for x in src if x['id']=='controls')['binding']=tb;b['source_bindings'][tb['path']]=tb
for x in src:b['source_bindings'][x['binding']['path']]=x['binding']
b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b);write('final269-brief.json',b);write('final269-steps.json',steps);wf.validate_brief(r,b,'production','local_native')
c.revise(task,b,bind('results/horse402/ALLOCATION404_APPROVAL.md'),'268actualframes rejected. Use last269 for absolute anatomical segment aiming; frozen source and no anatomy rebuilding.','horse404-final269-revise',grounding=dict(context_sources=src,reason='Same404authority; actual268failure and closed-payload reviewed mapping correction.',evidence=ev))
print('Revised same task:',c.state(task)['cycle'],c.state(task)['max_corrections'])
