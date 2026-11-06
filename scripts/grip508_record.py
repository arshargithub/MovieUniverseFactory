"""Actual source-bound observations before another revision; never art promotion."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as r
from movie_factory.hash_validation479 import scope
R=Path.cwd();N=int(sys.argv[1]);D=R/'results/grip508-wrist-alignment';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');b=lambda x:dict(path=x,sha256=p.file_hash(R/x));note=(D/f'C{N}_REVIEW.md').read_text();native=R/'.runtime/factory-native'/f"grip508{'-r1' if N==552 else ''}-c{N}-gripTarget";ev=dict(review=b(f'results/grip508-wrist-alignment/C{N}_REVIEW.md'))
for path in [native/'alignment508.json',native/'runner-status.json',*native.glob('DIAGNOSTIC*.png'),*native.glob('INTERNAL*.png')]:
 if path.exists():ev[path.name]=b(str(path.relative_to(R)))
with scope():
 s=C.state(T);assert s['cycle']==N
 with C.connect() as con:z=r.snapshot(con,T)
 pending={k:v for k,v in z['interventions'].items() if v['effect_required'] and 'result' not in v and v['plan']==p.digest(s['brief'])};keys=sorted({v['key'] for v in pending.values()});eid=f'grip508-{N}-actual-outcome';C.retrospective(T,'outcome',dict(role='diagnostic',attempt=f'{N}:'+s['fingerprint'],observations=[dict(requirement=k,status='NOT_TESTED',observation=note) for k in keys],evidence=ev),eid)
 for admission,row in pending.items():C.retrospective(T,'evaluate',dict(key=row['key'],evaluation=dict(admission_event=admission,outcome_event=eid,result='inconclusive',observation=note,evidence=ev)),f'grip508-{N}-evaluate-'+row['key'])
 print(N,'actual observations retained; old effects evaluated before revision, no art qualification')
