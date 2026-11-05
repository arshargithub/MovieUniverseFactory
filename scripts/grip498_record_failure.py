"""Persist an inspected rejected trial and its same-plan retro disposition."""
from pathlib import Path
import json,sys
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip498-thumb-index';T='sikh335-supporting-appearance'
C=wf.Controller(R,'.runtime/factory-entry.sqlite3');n=int(sys.argv[1]);note=(D/f'C{n}_OBSERVATION.md').read_text()
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
with scope():
 s=C.state(T);assert s['cycle']==n
 ev={k:bind(f'.runtime/factory-native/grip498-c{n}-gripTarget/'+p if (R/f'.runtime/factory-native/grip498-c{n}-gripTarget'/p).exists() else f'.runtime/factory-native/grip498-c{n}-{k}/frame.png') for k,p in [('metrics','power482.json'),('axial','UNQUALIFIED-grip481_axial.png'),('palmar','UNQUALIFIED-grip481_palmar.png'),('dorsal','UNQUALIFIED-grip481_dorsal.png')]}
 (D/f'C{n}_REVIEW.json').write_text(json.dumps(dict(status='FAIL',artistic_acceptance=False,observation=note,evidence=ev),indent=2)+'\n')
 for view in ['thumb','shotClose','shotMedium']:
  pp=f'.runtime/factory-native/grip498-c{n}-{view}/frame.png'
  if (R/pp).exists():ev[view]=bind(pp)
 ev['assessment']=bind(f'results/grip498-thumb-index/C{n}_REVIEW.json')
 with C.connect() as con:z=rt.snapshot(con,T)
 pending={k:v for k,v in z['gates'].items() if v['status']=='TESTING' and v['plan']==pk.digest(s['brief'])};eid=f'grip498-c{n}-fail'
 if pending:
  C.retrospective(T,'outcome',dict(role='production',attempt=str(n)+':'+s['fingerprint'],observations=[dict(requirement=k,status='FAIL' if k=='grasp_form475' else 'NOT_TESTED',observation=note) for k in pending],evidence=ev),eid)
  for k,v in pending.items():C.retrospective(T,'evaluate',dict(key=k,evaluation=dict(admission_event=v['admitted_event'],outcome_event=eid,result='ineffective' if k=='grasp_form475' else 'inconclusive',observation=note,evidence=ev)),eid+'-'+k)
 for name in ['nihang_joint481','nihang_grip_fk482','nihang_control']:(D/f'c{n}-{name}.py.snapshot').write_bytes((R/f'src/movie_factory/adapters/blender/{name}.py').read_bytes())
 print(n,'rejected; history retained')
