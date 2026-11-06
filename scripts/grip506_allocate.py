"""Ten total wrist506slots, counting existing two unused slots; original task."""
from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g,production_allowance as a
R=Path.cwd();D=R/'results/grip506-wrist-form';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');b=lambda x:dict(path=x,sha256=p.file_hash(R/x));s=C.state(T);assert s['cycle']==543 and s['max_corrections']==545
x=dict(decision='approve_additional_corrections',task=T,additional_corrections=8,prior_cycle=543,prior_max_corrections=545,director_reply='Ok go ahead. Approving 10 cycles for the diagnostic and fix',question='Ten TOTAL wrist diagnostic/correction slots543..552, counting the two previously unused slots; extend backend capacity only eight. No moving work, calls or spend.',human_source=b('results/grip506-wrist-form/DIRECTOR506.md'),logical_window=[543,552]);path='results/grip506-wrist-form/ALLOWANCE.json';(R/path).write_text(json.dumps(x,indent=2)+'\n');C.route_request('grip506-allowance-entry',dict(text='Conserve existing unused capacity; admit ten total wrist slots543..552.',operations=['code','document'],amendment_task=T,authority=b(path),rationale='Explicit506ten-cycle package, not a new task or extra two slots.'))
a.extend(C,T,'grip506-allowance-entry',b(path),'grip506-extend-eight')
for node,new in [('release01',279),('trailer01',279),('nihang-form',279),('leader-finish429',212)]:
 with C.connect() as con:z=g.snapshot(con)
 old=z['nodes'][node]['limit'];assert old<=new
 if old==new:continue
 path=f'results/grip506-wrist-form/allocation-{node}.json';(R/path).write_text(json.dumps(dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=new,human_source=b('results/grip506-wrist-form/DIRECTOR506.md'),reason='Minimal conserved ancestor reservation for ten total543..552slots; previously unused two counted, no extra task/spend.'),indent=2)+'\n');C.governance(T,'allocation',dict(node=node,limit=new,authority=b(path)),'grip506-cap-'+node)
path='results/grip506-wrist-form/task-allocation.json';(R/path).write_text(json.dumps(dict(decision='approve_task_allocation',task=T,old_allocation=270,new_allocation=278,human_source=b('results/grip506-wrist-form/DIRECTOR506.md'),reason='Spent268plus10total slots; unused505capacity counted, not stacked.'),indent=2)+'\n');C.governance(T,'task_allocation',dict(task=T,allocation=278,authority=b(path)),'grip506-allocation-ten');print('543..552 total ten; backend553 is not artistic authority; no reset')
