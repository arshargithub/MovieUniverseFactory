"""Ten total wrist506slots, counting existing two unused slots; original task."""
from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,production_allowance as a
R=Path.cwd();D=R/'results/grip508-wrist-alignment';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');b=lambda x:dict(path=x,sha256=p.file_hash(R/x));s=C.state(T);assert s['cycle']==551 and s['max_corrections']==553
x=dict(decision='approve_additional_corrections',task=T,additional_corrections=8,prior_cycle=551,prior_max_corrections=553,director_reply='go ahead - 10 cycles approved',question='Ten TOTAL wrist diagnostic/correction slots551..560, counting the two previously unused slots; extend backend capacity only eight. No moving work, calls or spend.',human_source=b('results/grip508-wrist-alignment/DIRECTOR508.md'),logical_window=[551,560]);path='results/grip508-wrist-alignment/ALLOWANCE.json';(R/path).write_text(json.dumps(x,indent=2)+'\n');C.route_request('grip508-allowance-entry',dict(text='Conserve existing unused capacity; admit ten total wrist slots551..560.',operations=['code','document'],amendment_task=T,authority=b(path),rationale='Explicit508ten-cycle package, not a new task or extra two slots.'))
a.extend(C,T,'grip508-allowance-entry',b(path),'grip508-extend-eight')
for node,new in [('release01',285),('trailer01',285),('nihang-form',285),('leader-finish429',218)]:
 with C.connect() as con:z=g.snapshot(con)
 old=z['nodes'][node]['limit'];assert old<=new
 if old==new:continue
 path=f'results/grip508-wrist-alignment/allocation-{node}.json';(R/path).write_text(json.dumps(dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=new,human_source=b('results/grip508-wrist-alignment/DIRECTOR508.md'),reason='Minimal conserved ancestor reservation for ten total551..560slots; previously unused two counted, no extra task/spend.'),indent=2)+'\n');C.governance(T,'allocation',dict(node=node,limit=new,authority=b(path)),'grip508-cap-'+node)
path='results/grip508-wrist-alignment/task-allocation.json';(R/path).write_text(json.dumps(dict(decision='approve_task_allocation',task=T,old_allocation=278,new_allocation=284,human_source=b('results/grip508-wrist-alignment/DIRECTOR508.md'),reason='Spent274plus10total slots; unused505capacity counted, not stacked.'),indent=2)+'\n');C.governance(T,'task_allocation',dict(task=T,allocation=284,authority=b(path)),'grip508-allocation-ten');print('551..560 total ten; backend561 is not artistic authority; no reset')
