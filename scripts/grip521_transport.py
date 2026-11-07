"""Actual diagnostic transport verification; no contact/anatomy/artistic PASS."""
import sys,json
from pathlib import Path
from PIL import Image
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');name=sys.argv[1]
with scope():
 s=C.state(T);N=s['cycle'];B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';ev=dict(run['artifacts']);bind=lambda q:dict(path=q,sha256=p.file_hash(R/q))
 for v in ev.values():rc.binding(R,v)
 assert not p.read_json(R,ev['scripts']['path']).get('known_source_defects')
 if name=='carryConnection':
  base=(R/ev['native']['path']).parent;q=str((base/'connection519-carry.json').relative_to(R));x=p.read_json(R,q)
  assert x['frames']==list(range(276,301)) and x['hand_source_data_unchanged'] and x['bridge_source_data_unchanged'] and x['body_source_data_unchanged']
  assert x['other_bone_world_error']==0 and x['anchor_hand_world_error_m']==0
  assert max(x[k] for k in ['accepted_hand_local_error_m','shaft_relative_contact_error','authored_bone_pose_error'])<1e-5
  assert max(r['local_open_edges'] for r in x['rows'])==0
  z=x['weld_correction'];assert z['applied'] and len(z['rows'])==25 and z['max_final_fist_surface_error_m']<=1e-5 and z['max_outside_wrist_surface_error_m']<=1e-5
  ev['actual_carry']=bind(q);note='Actual25frame corrected carry passes strict zero-open-edge/source/other-bone guards and independent same-pose final-fist/outside-wrist surface checks. Technical attachment/preservation only; fresh intended/revealing continuous images and human judgment remain separate.'
 elif name=='diagnoseConnection':
  base=(R/ev['native']['path']).parent;q=str((base/'connection521-diagnostic.json').relative_to(R));x=p.read_json(R,q)
  assert x['diagnostic_only'] and not x['guard_passed'] and not x['verified_motion']
  assert x['frames']==list(range(276,301)) and x['hand_source_data_unchanged'] and x['bridge_source_data_unchanged']
  assert x['other_bone_world_error']==0 and x['anchor_hand_world_error_m']==0
  assert max(x[k] for k in ['accepted_hand_local_error_m','shaft_relative_contact_error','authored_bone_pose_error'])<1e-5
  assert [(r['frame'],r['local_open_edges']) for r in x['rows'] if r['local_open_edges']]==[(300,48)]
  assert [r['frame'] for r in x['boundary_details']]==[276,299,300]
  ev['actual_diagnostic']=bind(q);note='Actual25frame diagnostic reproduced566failure only at300(48local boundary edges), with exact accepted hand/bridge coordinates and other bones preserved. This explicitly failed derivative has only diagnostic-use permission, no verified-motion marker or contact/anatomy PASS. Boundary ownership and images remain to inspect.'
 else:
  manifest=p.read_json(R,ev['frames']['path']);base=(R/ev['frames']['path']).parent;step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);recipe=p.read_json(R,step['native_recipe']['path']);assert [r['frame'] for r in manifest]==recipe['frames']
  for row in manifest:
   path=base/row['file'];assert p.file_hash(path)==row['sha256'];im=Image.open(path);im.load();assert im.size==(recipe['width'],recipe['height']) and row['engine']=='BLENDER_EEVEE' and row['view']==recipe['view']
  note='Actual diagnostic frame hashes/coverage/profile checked from fresh native process; this is rendering of a known failed diagnostic, not artistic or connection qualification.'
 req=next(x['requirements'] for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
 v=dict(verdict='PASS',observation=note,comparison='Transport-only diagnostic; original connection and anatomy claims remain unqualified.',open_defects=[],evidence=ev,run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={r:dict(status='PASS' if r in ['preservation','ownership455'] else 'NOT_TESTED',observation=note) for r in req})
 B.record_review(T,name,v);D=R/f'results/grip521-connection-interface/c{N}';(D/(name+'-transport.json')).write_text(json.dumps(v,indent=2)+'\n');print(name,'diagnostic transport checked; no artistic pass.')
