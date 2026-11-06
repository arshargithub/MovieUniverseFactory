"""Actual cycle observations, source-bound retrospective evaluation; never art promotion."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as r
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip505-surface';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');n=int(sys.argv[1]);status=sys.argv[2];note=(D/f'C{n}_REVIEW.md').read_text();b=lambda path:dict(path=path,sha256=p.file_hash(R/path));ev=dict(review=b(f'results/grip505-surface/C{n}_REVIEW.md'));native=R/f'.runtime/factory-native/grip505-c{n}-gripTarget';diagnostic=R/f'.runtime/factory-native/grip505-c{n}-inspectGrip'
for name in ['surface505.json','shader505.json','DIAGNOSTIC-flat-axial.png','DIAGNOSTIC-nobump-axial.png','donor502.json','fist502.json','anatomy502.json','runner-status.json','UNQUALIFIED-grip481_dorsal.png','UNQUALIFIED-grip481_palmar.png','UNQUALIFIED-grip482_thumb_over.png','UNQUALIFIED-grip481_axial.png']:
 path=next((folder/name for folder in [native,diagnostic] if (folder/name).exists()),None)
 if path:ev[name]=b(str(path.relative_to(R)))
for view in ['thumb','dorsal','palmar','axial','shotClose','shotMedium']:
 path=native/f'INTERNAL-{view}.png'
 if not path.exists():path=R/f'.runtime/factory-native/grip505-c{n}-{view}/frame.png'
 if path.exists():ev[view]=b(str(path.relative_to(R)))
with scope():
 s=C.state(T);assert s['cycle']==n
 with C.connect() as con:z=r.snapshot(con,T)
 pending={eid:row for eid,row in z['interventions'].items() if row['effect_required'] and 'result' not in row and row['plan']==p.digest(s['brief'])}
 keys=sorted({row['key'] for row in pending.values()});eid=f'grip505-{n}-actual-outcome'
 C.retrospective(T,'outcome',dict(role='production' if status=='FAIL' else 'diagnostic',attempt=f'{n}:'+s['fingerprint'],observations=[dict(requirement=k,status='FAIL' if k=='grasp_form475' and status=='FAIL' else 'NOT_TESTED',observation=note) for k in keys],evidence=ev),eid)
 for adm,row in pending.items():
  k=row['key'];C.retrospective(T,'evaluate',dict(key=k,evaluation=dict(admission_event=adm,outcome_event=eid,result='ineffective' if k=='grasp_form475' and status=='FAIL' else 'inconclusive',observation=note,evidence=ev)),f'grip505-{n}-evaluate-'+k)
 print(n,'observations/effects retained')
