from pathlib import Path
import copy,json
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,expert_planning as ep,retrospective as rt
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);bind=lambda q:dict(path=q,sha256=p.file_hash(r/q))
with c.transaction() as con:g.finish_cycle(con,s,'TECHNICAL_FAILURE','horse417-c295-context-failure')
# Reconcile pending intervention outcomes without claiming visual failure/success for a worker that never ran.
with c.connect() as con: rs=rt.snapshot(con,t)
pending={k:v for k,v in rs['interventions'].items() if v['effect_required'] and 'result' not in v}
ev={'strategy':bind('results/horse417/RECOVERY_STRATEGY.md')}
if pending:
 # The295 planning retry removed state.brief. Record factual NOT_TESTED evidence
 # against the immutable294 admitted plan; never assign it to the current plan.
 historical=copy.deepcopy(s);historical['brief']=p.read_json(r,'results/horse416/c294/brief.json')
 expected=p.digest(historical['brief']);assert all(v['plan']==expected for v in pending.values())
 failed=p.read_json(r,'results/horse416/c294/clay-run.json');assert failed['status']=='FAILED' and failed['cycle']==294
 ev['failed_run']=bind('results/horse416/c294/clay-run.json')
 event='horse417-c294-historical-technical-outcome'
 with c.transaction() as con:rt.outcome(con,historical,event,dict(role='technical',attempt='horse416-c294-clay',observations=[dict(requirement=v['key'],status='NOT_TESTED',observation='294 Blender crashed before scene loading. No anatomical experiment result;295 planning context failed before another worker.') for v in pending.values()],evidence=ev))
 for ident,v in pending.items():c.retrospective(t,'evaluate',dict(key=v['key'],evaluation=dict(admission_event=ident,outcome_event=event,result='inconclusive',observation='No294 artwork; immutable294 trial and failed worker bound. No anatomy progress.',evidence=ev)),'horse417-c294-effect-'+v['key'])
cycle=s['cycle']+1;o=r/f'results/horse416/c{cycle}';o.mkdir(exist_ok=True)
def write(n,d):
 q=o/n;q.write_text(json.dumps(d,indent=2)+'\n');return bind(str(q.relative_to(r)))
b=p.read_json(r,'results/horse416/c295/brief.json');keep={q['id'] for q in b['requirements'] if not q['id'].startswith('nano')};b['requirements']=[q for q in b['requirements'] if q['id'] in keep]
b['reference_mapping']={k:v for k,v in b['reference_mapping'].items() if k in keep}
d=b['production_contract397'];d['criteria']=[q for q in d['criteria'] if q['id'] in keep];d['feature_map']={k:v for k,v in d['feature_map'].items() if k in keep}
b['expert_plan']['realizations']={k:v for k,v in b['expert_plan']['realizations'].items() if k in keep}
for beat in b['expert_plan']['beats']:
 for lens in beat['lenses'].values():
  if lens.get('applies'):lens['requirements']=[x for x in lens['requirements'] if x in keep]
for q in b['expert_plan']['realizations'].values():
 q.update(method='Original80 neutral source only; inspect earlier chronological frames. No skin or motion changes.',early_proof='Native geometry preservation and earlier side views; then revealing front/opposite.',failure_condition='Unchanged-source claim fails, views unreadable, or no supported good prefix found.',interfaces=['neck/chest/foreleg','original80 action','later correction and fullshot'],reopen_when='New source, phase, view or correction.')
 q.pop('reopening_trigger',None)
b['strategy']='Source-only chronology: preserve original80 coordinates/actions; render neutral early poses to locate onset of the same sharp triangular ridge. No corrective field is retained.'
b['scope']='Original horse chronological source qualification; correction allowance through315; no new spend/model/runtime calls.'
b['audience_result']='Identify the first defective source pose before the next frame-local correction; no artistic progress from source inspection.'
u=b['work_unit'];u.update(id=f'horse417-source-c{cycle}',cycle_window=[cycle,315]);u['causal_experiment']['failed_alternatives']=['Original anatomy campaigns and293 frame336 field failed visually; retained history applies.']
u['scope_challenge']['observation']='Frame335 was never accepted as anatomically good; source-only diagnostic can relocate the first failed frame without changing the accepted action.'
u['scope_decision']['rationale']=b['strategy'];u['scope_decision']['worst_proof']='Native first failing early pose with wholehorse context.'
# Bind only the current recipes to operations; all old plans remain in their immutable records.
steps=[];ops=[];recipes=[]
for old in p.read_json(r,'results/horse416/c295/steps.json'):
 recipe=p.read_json(r,old['native_recipe']['path']);rb=write(old['id']+'-recipe.json',recipe);x=copy.deepcopy(old);x.update(native_recipe=rb,requirements=sorted(keep));steps.append(x);op=copy.deepcopy(next(v for v in d['operations'] if v['id']==x['id']));op['recipe']=rb;ops.append(op);recipes.append(rb);b['source_bindings'][rb['path']]=rb
d['operations']=ops
for q in ['results/horse417/RECOVERY_STRATEGY.md','results/horse417/DIRECTOR.md']:b['source_bindings'][q]=bind(q)
kt=p.read_json(r,b['knowledge_task']);kt.update(id=f'horse417-chronology{cycle}',intent=b['intent'],inputs={q:x['sha256'] for q,x in b['source_bindings'].items() if q!=b['knowledge_task']});kb=write('knowledge-task.json',kt);packet=p.task_packet(r,kt);assert packet['dispatch_ready'],packet['blockers'];write('knowledge-packet.json',packet);b.update(knowledge_task=kb['path'],knowledge_digest=packet['packet_digest']);src=copy.deepcopy(s['direction']['context_sources']);next(x for x in src if x['id']=='controls')['binding']=kb
for x in src:b['source_bindings'][x['binding']['path']]=x['binding']
b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b);write('brief.json',b);write('steps.json',steps);w.validate_brief(r,b,'production','local_native')
c.revise(t,b,bind('results/horse417/DIRECTOR.md'),'Reconcile source-only diagnostic scope and concise method while preserving all required sources/history/allowance. No relaxed packet cap or artpass.',f'horse417-c{cycle}-direction',grounding=dict(context_sources=src,reason='Director orders internal recovery; actual293 fail and earlier333ridge invalidate assumed335 goodprefix. Remove deferrednano336..339 cells only from current source test; full goals remain pending.',evidence=ev))
with c.connect() as con:sv=g.snapshot(con);pr=g.task_progress(sv,t);old=sv['reviews'].get(t,{})
a=dict(node='inherited-anatomy-crafting',limit=pr['remaining'],operations=['construction','native_transport','review','key_pose_render'],recipes=[p.digest(p.read_json(r,x['path'])) for x in recipes],acknowledges_retirement=True,new_variants=False,renew_automatically=False);ab=write('exception.json',dict(decision='approve_governance_exception',task=t,assignment=a,human_source=bind('results/horse416/ADDITIONAL_25.md'),scope='Exactsource-only recipes in existing allowance315; no retired construction revival.'));c.governance(t,'exception',dict(assignment=a,authority=ab),f'horse417-c{cycle}-exception');effects={k:n+old.get('effect_counts',{}).get(k,0) for k,n in pr['ineffective_interventions'].items()};c.governance(t,'scope_review',dict(task=t,decision='keep',diagnostic=d['scope'],effect_counts=effects,next_operation='clay',next_operation_binding=ops[0]),f'horse417-c{cycle}-scope');print('Prepared',cycle,'same cap and limits')
