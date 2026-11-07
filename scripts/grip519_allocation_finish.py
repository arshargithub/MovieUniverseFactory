from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g
R=Path.cwd();D=R/'results/grip519-moving-connection';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');b=lambda x:dict(path=x,sha256=p.file_hash(R/x));auth=b('results/grip519-moving-connection/DIRECTOR519.md')
def save(n,x):
 path=D/n;path.parent.mkdir(exist_ok=True);path.write_text(json.dumps(x,indent=2)+'\n');return b(str(path.relative_to(R)))
# Conservatively allocate nine executable slots now, within the Director's ten.
# Preserve failed exact approval; no ad hoc counter alteration for the old inclusive/exclusive mismatch.
path=save('task-allocation-conserved.json',dict(decision='approve_task_allocation',task=T,old_allocation=284,new_allocation=288,human_source=auth,reason='279spent+9reservable slots under current backend566-cycle557; within519ten total, never overallocate. One authorized slot remains unallocated pending exact accounting reconciliation if needed.'))
C.governance(T,'task_allocation',dict(task=T,allocation=288,authority=path),'grip519-allocation-conserved')
bb=p.read_json(R,'results/grip519-moving-connection/c557/brief.json');sc=bb['production_contract397']['scope'];op=bb['production_contract397']['operations'][0]
with C.connect() as con:z=g.snapshot(con);pr=g.task_progress(z,T);old=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=op['id'],next_operation_binding=op),'grip519-scope557')
a=p.read_json(R,'results/grip505-surface/c542/EXCEPTION542.json')['assignment'];a.update(limit=1,expiry='End557source diagnosis; no variants or automatic renewal.',recipes=[p.digest(p.read_json(R,op['recipe']['path']))],scope='Read-only519connection ownership; not broad anatomy fitting.',reason='519new connection proof after509static acceptance; preserve historical grasp stop.',evidence=dict(authority=auth,accepted=b('results/review509-reference-audit/ACCEPTANCE.json'),actual=b('results/workflow517/native/PRODUCER_CURRENT_RECEIPT.json')))
ex=save('c557/EXCEPTION557.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=a));C.governance(T,'exception',dict(authority=ex,assignment=a),'grip519-exact557')
print('Bounded source diagnosis exception; nine conservative slots within ten approved.')
