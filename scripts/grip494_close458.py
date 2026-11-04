"""Reject actual455grip form shown by458views before the next correction."""
import copy,json,runpy,sys
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip494-native';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3')
bind=lambda p:dict(path=p,sha256=pk.file_hash(R/p))
with scope():
 sys.argv=['scripts/grip494_transport458.py','palmar'];runpy.run_path(sys.argv[0],run_name='__main__')
 s=C.state(T);assert s['cycle']==458
 note='Actual458palmar image still exposes the near-straight protruding thumb between finger contours. Terminal contact passed, but opposition parameters barely changed from455; numerical contact is insufficient. Reject form. Next hypothesis adds a soft positive placement target across index, preserving other joints and all collision guards.'
 ev={k:bind(f'.runtime/factory-native/grip494-c458-{k}/frame.png') for k in ['palmar']}
 ev['contact']=bind('.runtime/factory-native/grip494-c458-gripTarget/power482.json')
 ev['approved_target']=bind('results/review489-anatomy-labels/manifest.json')
 record=dict(cycle=458,candidate_cycle=458,status='FAIL',observation=note,evidence=ev,technical_contact_pass=True,artistic_acceptance=False,thumb_ip_degrees=.93668,thumb_root_height_m=.00401,next='Test soft thumb-cap placement target over index; actual revealing images veto.')
 p='results/grip494-native/C458_REVIEW.json';(R/p).write_text(json.dumps(record,indent=2)+'\n');ev['assessment']=bind(p)
 with C.connect() as con:z=rt.snapshot(con,T)
 pending={k:v for k,v in z['gates'].items() if v['status']=='TESTING' and v['plan']==pk.digest(s['brief'])}
 eid='grip494-c458-form-failure'
 C.retrospective(T,'outcome',dict(role='production',attempt='458:'+s['fingerprint'],observations=[dict(requirement=k,status='FAIL' if k=='grasp_form475' else 'NOT_TESTED',observation=note) for k in pending],evidence=ev),eid)
 for k,v in pending.items():C.retrospective(T,'evaluate',dict(key=k,evaluation=dict(admission_event=v['admitted_event'],outcome_event=eid,result='ineffective' if k=='grasp_form475' else 'inconclusive',observation=note,evidence=ev)),eid+'-'+k)
 for name in ['nihang_joint481','nihang_grip_fk482']:
  (D/f'c458-{name}.py.snapshot').write_bytes((R/f'src/movie_factory/adapters/blender/{name}.py').read_bytes())
 print('Actual thumb form rejected; numerical improvement and failure images preserved')
