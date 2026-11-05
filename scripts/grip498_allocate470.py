"""Apply Director498's ten grip cycles once; no production dispatch."""
from pathlib import Path
import json
from movie_factory import production_workflow as wf, production_knowledge as pk
from movie_factory import production_allowance as pa, production_governance as gov

R=Path.cwd(); T='sikh335-supporting-appearance'
C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
def write(p,v): (R/p).write_text(json.dumps(v,indent=2)+'\n')
s=C.state(T)
assert s['cycle']==470 and s['stage']=='BRIEFING'
auth=bind('results/grip498-thumb-index/DIRECTOR498.md')
p='results/grip498-thumb-index/ALLOWANCE470.json'
write(p,dict(decision='approve_additional_corrections',task=T,additional_corrections=10,
 prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],
 director_reply='approving 10 cycles for grip',question='Continue existing grip; workflow unchanged.',human_source=auth))
C.route_request('grip498-allowance470',dict(text='Apply ten additional grip corrections.',operations=['code','document'],amendment_task=T,authority=bind(p),rationale='Five logical cycles469..478; historical ceiling slack is not authority to exceed478.'))
pa.extend(C,T,'grip498-allowance470',bind(p),'grip498-extend-ten')
for node in ['release01','trailer01','nihang-form','leader-finish429']:
 with C.connect() as con: old=gov.snapshot(con)['nodes'][node]['limit']
 p=f'results/grip498-thumb-index/allocation-{node}.json'
 write(p,dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=old+10,human_source=auth))
 C.governance(T,'allocation',dict(node=node,limit=old+10,authority=bind(p)),'grip498-limit-'+node)
with C.connect() as con: old=gov.snapshot(con)['tasks'][T]['remaining_allocation']
p='results/grip498-thumb-index/task-allocation.json'
write(p,dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=old+10,human_source=auth))
C.governance(T,'task_allocation',dict(task=T,allocation=old+10,authority=bind(p)),'grip498-task-allocation')
