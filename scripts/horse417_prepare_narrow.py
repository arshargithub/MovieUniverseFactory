from pathlib import Path
import copy,json
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,expert_planning as ep,retrospective as rt
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);bind=lambda q:dict(path=q,sha256=p.file_hash(r/q))
ev={'strategy':bind('results/horse417/RECOVERY_STRATEGY.md')}
cycle=s['cycle']+1;o=r/f'results/horse416/c{cycle}';o.mkdir(exist_ok=True)
def write(n,d):
 q=o/n;q.write_text(json.dumps(d,indent=2)+'\n');return bind(str(q.relative_to(r)))
b=copy.deepcopy(s['brief']);keep={q['id'] for q in b['requirements'] if not q['id'].startswith('nano')};b['requirements']=[q for q in b['requirements'] if q['id'] in keep]
b['reference_mapping']={k:v for k,v in b['reference_mapping'].items() if k in keep}
d=b['production_contract397'];d['criteria']=[q for q in d['criteria'] if q['id'] in keep];d['feature_map']={k:v for k,v in d['feature_map'].items() if k in keep}
b['expert_plan']['realizations']={k:v for k,v in b['expert_plan']['realizations'].items() if k in keep}
for beat in b['expert_plan']['beats']:
 for lens in beat['lenses'].values():
  if lens.get('applies'):lens['requirements']=[x for x in lens['requirements'] if x in keep]
for q in b['expert_plan']['realizations'].values():
 q.update(method='Original80 neutral source only; inspect earlier chronological frames. No skin or motion changes.',early_proof='Native geometry preservation and earlier side views; then revealing front/opposite.',failure_condition='Unchanged-source claim fails, views unreadable, or no supported good prefix found.',interfaces=['neck/chest/foreleg','original80 action','later correction and fullshot'],reopen_when='New source, phase, view or correction.')
 q.pop('reopening_trigger',None)
b['strategy']='Narrow source onset in312–319. Original80 neutral render only; both sides and front at314/316/318, no geometry/rig edits.'
for q in b['requirements']:
 if q['id']=='interfaces':q['criterion']='Inspect chest/neck/bothforeleg roots through312–319; original horse/rider/tack interface remains pending for final integration.'
 if q['id']=='evidence':q['criterion']='Actual312–319 side source frames and314/316/318 front/opposite; no corrected anatomy or motionpass.'
 if q['id']=='source_frontier':q['criterion']='Identify first clearly defective source pose in312–319 from matched actualnative controls; grounded prefix remains scoped to sourceform only.'
for q in d['criteria']:q['anchor']=next(v['criterion'] for v in b['requirements'] if v['id']==q['id'])
for q in b['requirements']:b['expert_plan']['realizations'][q['id']]['derivation']=q['criterion']
b['scope']='Original horse chronological source qualification; correction allowance through315; no new spend/model/runtime calls.'
b['audience_result']='Identify the first defective source pose before the next frame-local correction; no artistic progress from source inspection.'
u=b['work_unit'];u['appearance_proof']['poses']=list(range(312,320));u.update(id=f'horse417-source-c{cycle}',cycle_window=[cycle,315]);u['causal_experiment']['failed_alternatives']=['Original anatomy campaigns and293 frame336 field failed visually; retained history applies.']
u['scope_challenge']['observation']='Frame335 was never accepted as anatomically good; source-only diagnostic can relocate the first failed frame without changing the accepted action.'
u['scope_decision']['rationale']=b['strategy'];u['scope_decision']['worst_proof']='Native first failing early pose with wholehorse context.'
# Bind only the current recipes to operations; all old plans remain in their immutable records.
steps=[];ops=[];recipes=[]
for old in s['planning_artifacts']['STRATEGIZING']['steps']:
 recipe=p.read_json(r,old['native_recipe']['path']);recipe['frame']=316
 if recipe['operation']=='nihang_frames':recipe['frames']=list(range(312,320)) if old['id']=='side' else [314,316,318]
 rb=write(old['id']+'-recipe.json',recipe);x=copy.deepcopy(old);x.update(native_recipe=rb,requirements=sorted(keep));steps.append(x);op=copy.deepcopy(next(v for v in d['operations'] if v['id']==x['id']));op['recipe']=rb;ops.append(op);recipes.append(rb);b['source_bindings'][rb['path']]=rb
d['operations']=ops
for q in ['results/horse417/RECOVERY_STRATEGY.md','results/horse417/DIRECTOR.md']:b['source_bindings'][q]=bind(q)
kt=p.read_json(r,b['knowledge_task']);kt.update(id=f'horse417-chronology{cycle}',intent=b['intent'],inputs={q:x['sha256'] for q,x in b['source_bindings'].items() if q!=b['knowledge_task']});kb=write('knowledge-task.json',kt);packet=p.task_packet(r,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kb['path'],knowledge_digest=packet['packet_digest']);src=copy.deepcopy(s['direction']['context_sources']);next(x for x in src if x['id']=='controls')['binding']=kb
for x in src:b['source_bindings'][x['binding']['path']]=x['binding']
b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b);write('brief.json',b);write('steps.json',steps);w.validate_brief(r,b,'production','local_native')
c.revise(t,b,bind('results/horse417/DIRECTOR.md'),'Narrow actual source onset312–319 using completed296controls. Same source/history/cap/allowance; no anatomicalpass.',f'horse417-narrow-c{cycle}-direction',grounding=dict(context_sources=src,reason='Director orders internal recovery; actual293 fail and earlier333ridge invalidate assumed335 goodprefix. Remove deferrednano336..339 cells only from current source test; full goals remain pending.',evidence=ev))
with c.connect() as con:sv=g.snapshot(con);pr=g.task_progress(sv,t);old=sv['reviews'].get(t,{})
a=dict(node='inherited-anatomy-crafting',limit=pr['remaining'],operations=['construction','native_transport','review','key_pose_render'],recipes=[p.digest(p.read_json(r,x['path'])) for x in recipes],acknowledges_retirement=True,new_variants=False,renew_automatically=False);ab=write('exception.json',dict(decision='approve_governance_exception',task=t,assignment=a,human_source=bind('results/horse416/ADDITIONAL_25.md'),scope='Exactsource-only recipes in existing allowance315; no retired construction revival.'));c.governance(t,'exception',dict(assignment=a,authority=ab),f'horse417-c{cycle}-exception');effects={k:n+old.get('effect_counts',{}).get(k,0) for k,n in pr['ineffective_interventions'].items()};c.governance(t,'scope_review',dict(task=t,decision='keep',diagnostic=d['scope'],effect_counts=effects,next_operation='clay',next_operation_binding=ops[0]),f'horse417-c{cycle}-scope');print('Prepared',cycle,'same cap and limits')
