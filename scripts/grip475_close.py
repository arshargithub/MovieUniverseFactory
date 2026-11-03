"""Close a rejected474trial with exact native/visual evidence and retained limits."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt,production_governance as gov
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/grip475-enclosing';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle'];B=Bridge(C);runs=B.runs(s);run=runs['static475'];out=R/'.runtime/factory-native'/f'grip475-c{n}-static475';bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));report=pk.read_json(R,str((out/'grip475.json').relative_to(R)));note=sys.argv[1];p=D/f'c{n}-FAIL.json';p.write_text(json.dumps(dict(status='FAIL',observation=note,source=bind(out/'grip475.json'),quality=report['quality'],native_success=run['status']=='RETURNED',artistic_approval=False,scope='303target only; accepted horse/right/reins preserved by actual numeric replay.'),indent=2)+'\n');ev=dict(review=bind(p));
for tag in ['poseL','poseLB','poseFilm','posePalm','poseEdge']:
 q=R/'.runtime/factory-native'/f'grip475-c{n}-{tag}'/'frame.png'
 if q.exists():ev[tag]=bind(q)

with C.connect() as con:z=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='FAIL' if q['id']=='leader' else 'PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note if q['id']=='leader' else 'Numerical source preservation only, not art.' if q['id']=='preservation' else 'Target failed before integrated scope.') for q in s['brief']['requirements']];covered={x['requirement'] for x in obs}
for v in z['interventions'].values():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v and v['key'] not in covered:obs.append(dict(requirement=v['key'],status='FAIL' if v['key']=='__worker__' and run['status']!='RETURNED' else 'NOT_TESTED',observation=note));covered.add(v['key'])
eid=f'grip475-c{n}-rejection';batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt=str(n)+':'+s['fingerprint'],observations=obs,evidence=ev))]
for i,v in z['interventions'].items():
 if v['plan']==pk.digest(s['brief']) and 'result' not in v:batch.append(dict(id=eid+'-'+v['key'],action='evaluate',data=dict(key=v['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='ineffective' if v['key'] in ['leader','__worker__'] else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'FAIL',eid+'-close')
print('Closed',n,C.governance_status(T)['remaining'],'remaining')
