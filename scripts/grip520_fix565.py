"""Fix missing declared save operation; preflight exact full graph before revision."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,expert_planning as ep,retrospective as rt
from grip520_preflight import validate
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';s=C.state(T);assert s['cycle']==564;D=R/'results/grip520-continuation/c565';D.mkdir(exist_ok=True);bind=lambda x:dict(path=x,sha256=p.file_hash(R/x));auth=bind('results/grip520-continuation/DIRECTOR520.md')
with C.connect() as con:v=rt.snapshot(con,T)
trials={i:x for i,x in v['interventions'].items() if i.startswith('grip519-564-') and 'result' not in x}
f='results/grip520-continuation/c564/ADMISSION_FAILURE.json';(R/f).write_text(json.dumps(dict(error='UNIT_UNDECLARED_OPERATION',native_attempts=0,cause='Save/reopen was added to steps but omitted from work_unit.operations.',repair='Declare the already supported read-only save operation and prospectively validate every recipe and render dependency.',moving_connection=True),indent=2)+'\n');ev=dict(failure=bind(f),actual=bind('.runtime/factory-native/grip520-c562-carryConnection/connection519-carry.json'))
C.retrospective(T,'outcome',dict(attempt='grip520-564-admission',role='diagnostic',origin='pre_dispatch_unit_guard',observations=[dict(requirement=x['key'],status='UNKNOWN',observation='No native worker ran: unit operation declaration omitted nihang_save. Previous562connection unchanged; operator admission error retained.') for x in trials.values()],evidence=ev),'grip520-564-post-admission')
for label in ['before','after']:(D/(label+'-signal.json')).write_text(json.dumps(dict(moving_connection=True,source=ev['actual'],native564_outputs=0),indent=2)+'\n')
for ident,x in trials.items():
 witness=bind(str((D/'after-signal.json').relative_to(R)));evidence=dict(ev,before=bind(str((D/'before-signal.json').relative_to(R))),after=witness)
 result=dict(result='inconclusive',admission_event=ident,outcome_event='grip520-564-post-admission',observation='No new evidence; retained guard prevented undeclared operation. Apply static native-graph preflight before any further staged admission.',evidence=evidence,quality511=dict(signal='moving_connection',actual='No change to the retained562candidate;564did not launch.',witness=witness),intervention517=dict(category='implementation',hypothesis='Supported save/reopen operation was fully declared.',prediction='Same-plan native save prerequisite executes.',counterfactual='Undeclared operation must block, as it did.',signal='moving_connection',before=dict(evidence=evidence['before'],selector=['moving_connection'],observed=True),after=dict(evidence=witness,selector=['moving_connection'],observed=True)))
 C.retrospective(T,'evaluate',dict(key=x['key'],evaluation=result),ident+'-effect')
b=copy.deepcopy(s['brief']);b['work_unit']['operations']=list(dict.fromkeys(b['work_unit']['operations']+['nihang_save']));steps=s['planning_artifacts']['STRATEGIZING']['steps'];proof=validate(R,b,steps)
bad=copy.deepcopy(b);bad['work_unit']['operations'].remove('nihang_save')
try:validate(R,bad,steps)
except AssertionError as e:negative=str(e)
else:raise AssertionError('Negative undeclared-save control passed')
report='results/grip520-continuation/c565/PREFLIGHT.json';(R/report).write_text(json.dumps(dict(positive=proof,negative=negative,no_native_dispatch=True),indent=2)+'\n');b['source_bindings'][report]=bind(report);b['source_bindings'][f]=bind(f);b=ep.seal_planner_response(b);w.validate_brief(R,b,'production','local_native');(D/'brief.json').write_text(json.dumps(b,indent=2)+'\n');(D/'steps.json').write_text(json.dumps(steps,indent=2)+'\n')
C.revise(T,b,auth,'564missing save declaration repaired. Full actual recipe graph preflight now checks unit operation/edit kinds, native recipe validators and save/reopen dependencies; negative control blocks omitted save. Preserve source/limits.','grip520-save-declaration565')
contract=b['production_contract397']
with C.connect() as con:z=g.snapshot(con);pr=g.task_progress(z,T);old=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=contract['scope'],effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation='saveConnection',next_operation_binding=contract['operations'][0]),'grip520-scope565')
a=p.read_json(R,'results/grip520-continuation/c564/EXCEPTION564.json');a['assignment']['expiry']='End565exact preflighted save/reopen and frozen views; no new construction.';path='results/grip520-continuation/c565/EXCEPTION565.json';(R/path).write_text(json.dumps(a,indent=2)+'\n');C.governance(T,'exception',dict(authority=bind(path),assignment=a['assignment']),'grip520-exact565')
print('565full graph preflight passed; no artistic claim or limit reset.')
