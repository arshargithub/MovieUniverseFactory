"""Apply Director499's ten grip cycles once; no production dispatch."""
from pathlib import Path
import json
from movie_factory import production_workflow as wf, production_knowledge as pk
from movie_factory import production_allowance as pa, production_governance as gov

R=Path.cwd(); T='sikh335-supporting-appearance'
C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
def write(p,v): (R/p).write_text(json.dumps(v,indent=2)+'\n')
s=C.state(T)
assert s['cycle']==479 and s['stage']=='BRIEFING'
auth=bind('results/grip499-index-form/DIRECTOR499.md')
p='results/grip499-index-form/ALLOWANCE479.json'
write(p,dict(decision='approve_additional_corrections',task=T,additional_corrections=10,
 prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],
 director_reply='approving 10 cycles for grip',question='Continue existing grip; workflow unchanged.',human_source=auth))
C.route_request('grip499-allowance479',dict(text='Apply ten additional grip corrections.',operations=['code','document'],amendment_task=T,authority=bind(p),rationale='Ten logical cycles479..488; historical ceiling slack is not authority to exceed488.'))
pa.extend(C,T,'grip499-allowance479',bind(p),'grip499-extend-ten')
for node in ['release01','trailer01','nihang-form','leader-finish429']:
 with C.connect() as con: old=gov.snapshot(con)['nodes'][node]['limit']
 p=f'results/grip499-index-form/allocation-{node}.json'
 write(p,dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=old+10,human_source=auth))
 C.governance(T,'allocation',dict(node=node,limit=old+10,authority=bind(p)),'grip499-limit-'+node)
with C.connect() as con: old=gov.snapshot(con)['tasks'][T]['remaining_allocation']
p='results/grip499-index-form/task-allocation.json'
write(p,dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=old+10,human_source=auth))
C.governance(T,'task_allocation',dict(task=T,allocation=old+10,authority=bind(p)),'grip499-task-allocation')
