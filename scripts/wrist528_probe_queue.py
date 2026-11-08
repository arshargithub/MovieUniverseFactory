"""Actual-package enforcement probes. Never a perceptual calibration campaign."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,standing_authority528 as a
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/wrist528/review619';O=D/'probes';O.mkdir(exist_ok=True);C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
with scope():
 def save(n,v):
  q=O/n;t=json.dumps(v,indent=2)+'\n'
  if q.exists():assert q.read_text()==t
  else:q.write_text(t)
  return dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
 s=C.state(T);queue=p.read_json(R,'results/wrist528/review619/director-queue.json');original=p.read_json(R,queue['internal_review528']['path']);out=[]
 with C.connect() as con:a.validate_queue(R,con,s,queue)
 for case in ['known_defect','missing_revealing','missing_closure','fake_acceptance','stale_contract','missing_native_profile']:
  report=copy.deepcopy(original);q=copy.deepcopy(queue)
  if case=='known_defect':report['known_scoped_defects']=['ENFORCEMENT_FIXTURE_ONLY: deliberately declared wrist defect']
  if case=='missing_revealing':del report['checks'][0]['revealing']
  if case=='missing_closure':report['closed_defects']=[]
  if case=='fake_acceptance':report['artistic_approved']=True
  if case=='stale_contract':report['contract']='0'*64
  if case=='missing_native_profile':
   inv=p.read_json(R,report['evidence_inventory']['path']);inv['samples']=inv['samples'][1:];report['evidence_inventory']=save(case+'-inventory.json',inv)
  q['internal_review528']=save(case+'-report.json',report)
  try:
   with C.connect() as con:a.validate_queue(R,con,s,q)
  except (ValueError,RuntimeError) as exc:out.append(dict(case=case,blocked=True,error=str(exc)))
  else:raise AssertionError(('ESCAPED_ENFORCEMENT_NEGATIVE',case))
 result=dict(actual_positive='PENDING_DIRECTOR_QUEUE_ADMITTED',negative_probes=out,source_queue=queue['internal_review528'],limits='Actual bound package with deliberately mutated declarations. Tests deterministic evidence/authority enforcement only, not actual defect perception or reviewer accuracy. No native edits, art receipt, model call or acceptance.')
 save('enforcement-report.json',result);print('Actual pending queue admitted; all',len(out),'deliberate contract violations blocked. No perception qualification.')
