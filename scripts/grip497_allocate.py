"""Apply Director497's five grip cycles once; no production dispatch."""
from pathlib import Path
import json
from movie_factory import production_workflow as wf, production_knowledge as pk
from movie_factory import production_allowance as pa, production_governance as gov

R=Path.cwd(); T='sikh335-supporting-appearance'
C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
def write(p,v): (R/p).write_text(json.dumps(v,indent=2)+'\n')
s=C.state(T)
assert s['cycle']==464 and s['stage']=='BRIEFING'
auth=bind('results/grip497-five-cycles/DIRECTOR497.md')
p='results/grip497-five-cycles/ALLOWANCE464.json'
write(p,dict(decision='approve_additional_corrections',task=T,additional_corrections=5,
 prior_cycle=s['cycle'],prior_max_corrections=s['max_corrections'],
 director_reply='approving 5 more cycles for grip',question='Continue existing grip; workflow unchanged.',human_source=auth))
C.route_request('grip497-allowance464',dict(text='Apply five additional grip corrections.',operations=['code','document'],amendment_task=T,authority=bind(p),rationale='Five logical cycles464..468; historical ceiling slack is not authority to exceed468.'))
pa.extend(C,T,'grip497-allowance464',bind(p),'grip497-extend-five')
for node in ['release01','trailer01','nihang-form','leader-finish429']:
 with C.connect() as con: old=gov.snapshot(con)['nodes'][node]['limit']
 p=f'results/grip497-five-cycles/allocation-{node}.json'
 write(p,dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=old+5,human_source=auth))
 C.governance(T,'allocation',dict(node=node,limit=old+5,authority=bind(p)),'grip497-limit-'+node)
with C.connect() as con: old=gov.snapshot(con)['tasks'][T]['remaining_allocation']
p='results/grip497-five-cycles/task-allocation.json'
write(p,dict(decision='approve_task_allocation',task=T,old_allocation=old,new_allocation=old+5,human_source=auth))
C.governance(T,'task_allocation',dict(task=T,allocation=old+5,authority=bind(p)),'grip497-task-allocation')
