"""Minimal ancestor capacity for the same ten Director505slots; no new authority."""
from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g
R=Path.cwd();D=R/'results/grip505-surface';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');b=lambda x:dict(path=x,sha256=p.file_hash(R/x))
for node,new in [('release01',271),('trailer01',271),('nihang-form',271),('leader-finish429',204)]:
 with C.connect() as con:z=g.snapshot(con)
 old=z['nodes'][node]['limit'];assert old<=new
 if old==new:continue
 path=f'results/grip505-surface/allocation-{node}.json';(R/path).write_text(json.dumps(dict(decision='approve_governance_allocation',node=node,old_limit=old,new_limit=new,human_source=b('results/grip505-surface/DIRECTOR505.md'),reason='Minimal conserved ancestor reservation for the same ten535..544slots; no additional task, spend or release-budget claim.'),indent=2)+'\n');C.governance(T,'allocation',dict(node=node,limit=new,authority=b(path)),'grip505-cap-'+node)
C.governance(T,'task_allocation',dict(task=T,allocation=270,authority=b('results/grip505-surface/task-allocation.json')),'grip505-allocation-ten');print('Same535..544grant allocated; ancestor reservations conserved; no more than ten cycles')
