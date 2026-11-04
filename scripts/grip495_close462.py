import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip495-enclosure';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
with scope():
 s=C.state(T);assert s['cycle']==462
 note='462rejected: stronger worst-point penalty reduces palm penetration but pinky still intersects shaft9.56mm; enclosure closure edge remains outside3.88mm. MCP and pinky PIP/abduction reach craft bounds. Dorsal image improves but skin penetration remains visible in revealing views. Final trial tests24mmshaft diameter (previous36mm) as local prop/hand fit, retaining anatomy, wrist and all final guard limits. This does not prove original diameter infeasible generally.'
 ev={k:bind('.runtime/factory-native/grip495-c462-gripTarget/'+p) for k,p in [('axial','UNQUALIFIED-grip481_axial.png'),('dorsal','UNQUALIFIED-grip481_dorsal.png'),('metrics','power482.json')]}
 record=dict(status='FAIL',observation=note,evidence=ev,artistic_acceptance=False);(D/'C462_REVIEW.json').write_text(json.dumps(record,indent=2)+'\n');ev['assessment']=bind('results/grip495-enclosure/C462_REVIEW.json')
 with C.connect() as con:z=rt.snapshot(con,T)
 pending={k:v for k,v in z['gates'].items() if v['status']=='TESTING' and v['plan']==pk.digest(s['brief'])};eid='grip495-c462-fail'
 if pending:
  C.retrospective(T,'outcome',dict(role='production',attempt='462:'+s['fingerprint'],observations=[dict(requirement=k,status='FAIL' if k=='grasp_form475' else 'NOT_TESTED',observation=note) for k in pending],evidence=ev),eid)
  for k,v in pending.items():C.retrospective(T,'evaluate',dict(key=k,evaluation=dict(admission_event=v['admitted_event'],outcome_event=eid,result='ineffective' if k=='grasp_form475' else 'inconclusive',observation=note,evidence=ev)),eid+'-'+k)
 for n in ['nihang_joint481','nihang_grip_fk482','nihang_control']:(D/('c462-'+n+'.py.snapshot')).write_bytes((R/('src/movie_factory/adapters/blender/'+n+'.py')).read_bytes())
 print('462failure preserved')
