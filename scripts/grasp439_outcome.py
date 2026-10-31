"""Append actual scoped outcome and close same-plan intervention effects."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
R=Path.cwd();D=R/'results/nihang439-grasp';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);n=s['cycle'];spec=json.loads((D/f'c{n}-judgment.json').read_text());ev=spec['evidence'];obs=[dict(requirement=q['id'],status=spec['statuses'].get(q['id'],'NOT_TESTED'),observation=spec['observation']) for q in s['brief']['requirements']]
obs += [dict(requirement=k,status=v,observation=spec['observation']) for k,v in spec.get('meta',{}).items()]
eid=f'grasp439-c{n}-actual-outcome'
with C.connect() as con:r=rt.snapshot(con,T)
lookup={x['requirement']:x['status'] for x in obs}
batch=[dict(id=eid,action='outcome',data=dict(role=spec.get('role','production'),attempt=f'grasp439-c{n}',observations=obs,evidence=ev))]
for ident,item in r['interventions'].items():
 if item['plan']!=pk.digest(s['brief']) or 'result' in item:continue
 status=lookup.get(item['key'],'NOT_TESTED');result='effective' if status=='PASS' else 'ineffective' if status=='FAIL' else 'inconclusive'
 batch.append(dict(id=f'grasp439-c{n}-effect-{item["key"]}',action='evaluate',data=dict(key=item['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result=result,observation=spec['observation'],evidence=ev))))
C.retrospective_batch(T,batch,f'grasp439-c{n}-outcome-batch')
print('Recorded',n,spec['statuses'],spec.get('meta',{}))
