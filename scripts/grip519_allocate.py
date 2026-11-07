"""Conserve ten total519slots557..566 on the original task."""
from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,production_allowance as a
R=Path.cwd();D=R/'results/grip519-moving-connection';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');b=lambda x:dict(path=x,sha256=p.file_hash(R/x));auth=b('results/grip519-moving-connection/DIRECTOR519.md')
def save(n,x):
 path=D/n;path.write_text(json.dumps(x,indent=2)+'\n');return b(str(path.relative_to(R)))
s=C.state(T);assert s['cycle']==557 and s['max_corrections']==561
approval=save('ALLOWANCE.json',dict(decision='approve_additional_corrections',task=T,additional_corrections=5,prior_cycle=557,prior_max_corrections=561,director_reply='Go ahead with the moving-grip connection proof. Approving 10 cycles.',question='Conserve ten total557..566slots; count existing five unused backend slots, extend only five. Not fifteen total.',human_source=auth,logical_window=[557,566]))
C.route_request('grip519-allowance-entry',dict(text='Apply exact519ten total connection-proof cycles without stacking unused slack.',operations=['code','document'],amendment_task=T,authority=approval,rationale='Original task/history preserved.'))
a.extend(C,T,'grip519-allowance-entry',approval,'grip519-extend-five')
for node in ['release01','trailer01','nihang-form','leader-finish429']:
 with C.connect() as con:z=g.snapshot(con)
 old=z['nodes'][node]['limit'];new=old+5
 path=save('allocation-'+node+'.json',dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=new,human_source=auth,reason='Minimal+5backend; five prior unused slots counted toward ten total519slots.'))
 C.governance(T,'allocation',dict(node=node,limit=new,authority=path),'grip519-cap-'+node)
with C.connect() as con:z=g.snapshot(con)
old=z['tasks'][T]['remaining_allocation'];path=save('task-allocation.json',dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=old+5,human_source=auth,reason='279spent+10total moving connection slots, no refund/history reset.'))
C.governance(T,'task_allocation',dict(task=T,allocation=old+5,authority=path),'grip519-allocation-ten')
bb=p.read_json(R,'results/grip519-moving-connection/c557/brief.json');sc=bb['production_contract397']['scope'];op=bb['production_contract397']['operations'][0]
with C.connect() as con:z=g.snapshot(con);pr=g.task_progress(z,T);old=z['reviews'].get(T,{})
C.governance(T,'scope_review',dict(task=T,decision='keep',diagnostic=sc,effect_counts={k:v+old.get('effect_counts',{}).get(k,0) for k,v in pr['ineffective_interventions'].items()},next_operation=op['id'],next_operation_binding=op),'grip519-scope557')
assignment=p.read_json(R,'results/grip505-surface/c542/EXCEPTION542.json')['assignment'];assignment.update(limit=1,expiry='End557read-only owner diagnosis; no variants or automatic renewal.',recipes=[p.digest(p.read_json(R,op['recipe']['path']))],scope='Read-only owners/correspondence for newly authorized519moving proof; not renewed broad grasp fitting.',reason='Exact519authorizes a different motion-connection proof after509static acceptance; retain historical grasp stop.',evidence=dict(authority=auth,accepted=b('results/review509-reference-audit/ACCEPTANCE.json'),actual_owner=b('results/workflow517/native/PRODUCER_CURRENT_RECEIPT.json')))
ex=save('c557/EXCEPTION557.json',dict(decision='approve_governance_exception',task=T,human_source=auth,assignment=assignment));C.governance(T,'exception',dict(authority=ex,assignment=assignment),'grip519-exact557')
print('Ten total557..566; exact read-only557exception. No native run or art acceptance.')
