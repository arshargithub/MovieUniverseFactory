"""Close only unexecuted367 tests against the proven old-plan startup failure.

Canonical append-only retrospective API; no state rewriting or artistic PASS.
"""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
from movie_factory.native_admission import engine_digest
from movie_factory.native_startup_recovery import verify
R=Path.cwd();D=R/'results/nihang454-native-resume';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');old=pk.read_json(R,'results/nihang429-leader/c367-brief.json');digest=pk.digest(old);runid='leader429-c367-right_target441';eid='native454-unexecuted367-observation';bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
with C.transaction() as con:
 s=C._state(con,T);row=con.execute('SELECT record FROM native_runs WHERE id=?',(runid,)).fetchone();run=json.loads(row[0]);assert run['status']=='FAILED' and run['task']==T and run['cycle']==367
 recipe=next(o['recipe'] for o in old['production_contract397']['operations'] if o['id']==run['step']);ev=verify(R,run,{'native_recipe':recipe},engine_digest());ev['finding']=bind(D/'STARTUP_FAILURE.json')
 history=rt.events(con,T);actual=next(x for x in history if x['id']=='worker:'+runid and x['kind']=='outcome');assert actual['data']['plan']==digest
 trials={i:x for i,x in rt.snapshot(con,T)['interventions'].items() if x['plan']==digest and 'result' not in x}
 if trials:
  keys=sorted({x['key'] for x in trials.values()}-{'__worker__'});assert keys
  scoped=copy.deepcopy(s);scoped['brief']=old
  rt.outcome(con,scoped,eid,dict(role='technical',attempt='unexecuted:'+runid,observations=[dict(requirement=k,status='NOT_TESTED',observation='Exact old-plan367method never ran: verified Metal crash before Python/scene load. No anatomy, preservation or method-effectiveness result; retain original workerFAIL.') for k in keys],evidence=ev))
items=[]
for i,x in trials.items():
 outcome='worker:'+runid if x['key']=='__worker__' else eid
 items.append(dict(id='native454-unexecuted367-effect-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=i,outcome_event=outcome,result='ineffective' if x['key']=='__worker__' else 'inconclusive',observation='Pre-Python startup failure, not a tested artistic method. Retain charged367and every earlier failure; test the same target only under approved startup recovery.',evidence=ev))))
if items:C.retrospective_batch(T,items,'native454-unexecuted367-effects')
(D/'STARTUP_EFFECT_CLOSURE.json').write_text(json.dumps(dict(old_plan=digest,actual_worker_outcome='worker:'+runid,unexecuted_requirements=[x['key'] for x in trials.values()],artistic_progress=False,charged_cycle_retained=367),indent=2)+'\n')
print('Closed',len(items),'old-plan tests as unexecuted/inconclusive; no artistic credit.')
