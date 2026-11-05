"""Persist an inspected rejected trial and its same-plan retro disposition."""
from pathlib import Path
import json,sys
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip499-index-form';T='sikh335-supporting-appearance'
C=wf.Controller(R,'.runtime/factory-entry.sqlite3');n=int(sys.argv[1]);note=(D/f'C{n}_OBSERVATION.md').read_text()
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
with scope():
 s=C.state(T);assert s['cycle']==n
 ev={'metrics':bind(f'.runtime/factory-native/grip499-c{n}-gripTarget/power482.json')};missing=[]
 for view,filename in [('axial','grip481_axial'),('palmar','grip481_palmar'),('dorsal','grip481_dorsal'),('thumb','grip482_thumb_over'),('shotClose','grip495_shot_close'),('shotMedium','grip495_shot_medium')]:
  paths=[f'.runtime/factory-native/grip499-c{n}-{view}/frame.png',f'.runtime/factory-native/grip499-c{n}-gripTarget/UNQUALIFIED-{filename}.png']
  found=next((p for p in paths if (R/p).exists()),None)
  if found:ev[view]=bind(found)
  else:missing.append(view)
 assert any(k in ev for k in ['thumb','palmar','axial']), 'No actual revealing evidence for failure'
 (D/f'C{n}_REVIEW.json').write_text(json.dumps(dict(status='FAIL',artistic_acceptance=False,observation=note,evidence=ev,not_run_views=missing),indent=2)+'\n')
 ev['assessment']=bind(f'results/grip499-index-form/C{n}_REVIEW.json')
 with C.connect() as con:z=rt.snapshot(con,T)
 pending={k:v for k,v in z['gates'].items() if v['status']=='TESTING' and v['plan']==pk.digest(s['brief'])};eid=f'grip499-c{n}-fail'
 if pending:
  C.retrospective(T,'outcome',dict(role='production',attempt=str(n)+':'+s['fingerprint'],observations=[dict(requirement=k,status='FAIL' if k=='grasp_form475' else 'NOT_TESTED',observation=note) for k in pending],evidence=ev),eid)
  for k,v in pending.items():C.retrospective(T,'evaluate',dict(key=k,evaluation=dict(admission_event=v['admitted_event'],outcome_event=eid,result='ineffective' if k=='grasp_form475' else 'inconclusive',observation=note,evidence=ev)),eid+'-'+k)
 for name in ['nihang_joint481','nihang_grip_fk482','nihang_control']:(D/f'c{n}-{name}.py.snapshot').write_bytes((R/f'src/movie_factory/adapters/blender/{name}.py').read_bytes())
 print(n,'rejected; history retained')
