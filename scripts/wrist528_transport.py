"""Actual technical readback only; no anatomical/image/motion approval."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/wrist528';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');name=sys.argv[1]
with scope():
 s=C.state(T);N=s['cycle'];B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';ev=dict(run['artifacts'])
 for v in ev.values():rc.binding(R,v)
 if name in {'qualityBefore','qualityAfter'}:
  q=R/f'.runtime/factory-native/wrist528-c{N}-{name}/quality528.json';a=json.loads(q.read_text())
  expected=s['brief']['quality511']['source'] if name=='qualityBefore' else p.read_json(R,f'results/wrist528/steps{N}.json')[0]['native_parent']
  assert (R/a['source']['path']).resolve()==(R/expected['path']).resolve() and a['source']['sha256']==expected['sha256']
  assert a['frame']==276 and a['artistic_acceptance'] is False
  assert set(a['owners'])=={'502 UNBOUND static fist target','504 static wrist bridge input','MF coherent Nihang body','leader spear shaft','horse.rig'}
  note='Actual source-bound five-entity read-only capture returned at276. Baseline/current geometry, actor attachments and canonical frozen-horse transforms are data witnesses only; no asset change, anatomy, motion or artistic approval.'
 elif name=='sourceRead':
  q=R/run['artifacts']['snapshot']['path'];a=json.loads(q.read_text());assert a and run['artifacts'].get('native')
  assert p.read_json(R,run['recipe']['path'])['operation']=='nihang_save'
  note='Actual planned parent read-only save/reopen and snapshot returned under the qualified save handler. No authoring operation, source promotion, motion or artistic qualification. Dense images consume transport only.'
 elif name=='boundaryOwner':
  q=R/f'.runtime/factory-native/wrist528-c{N}-boundaryOwner/ownership528.json';a=json.loads(q.read_text())
  assert a['guard_status']=='PASS' and not a['known_failures'] and a['raw_hand_unchanged']
  assert len(a['rows']) in {73,140} and max(r['rig_matrix_error'] for r in a['rows'])==0 and all(r['horse_unchanged'] for r in a['rows'])
  assert max(r['hand_expected_error_m'] for r in a['rows'])<2e-5 and max(r['enclosure_error_m'] for r in a['rows'])<4e-5
  note='Actual73frame attachment-only derivative returned: raw source hand, working-window hand, rig and horse preserved, expected hand enclosed. This does not qualify the known body/arm temporal jumps or natural performance.'
  if a.get('pose_bridge'):
   assert a['working_window_pose_error']==0
   note='Actual bounded entry/exit-support derivative returned: declared entry/exit channels changed; protected working pose window and276..301hand, raw source hand and horse preserved. Attachment/enclosure checks passed against actual posed rig. Entry appearance/naturalness and exit remain unqualified.'
 elif name=='inspectBoundary':
  q=R/f'.runtime/factory-native/wrist528-c{N}-inspectBoundary/wrist528-inspection.json';a=json.loads(q.read_text())
  assert a['source_unchanged'] and len(a['rows'])==14 and all('bone_matrices' in r and 'objects' in r for r in a['rows'])
  note='Actual read-only source611boundary ownership/matrix evidence returned, raw source hand unchanged; no anatomical, continuity, motion or artistic qualification.'
 elif name=='wristDiagnosis':
  q=R/f'.runtime/factory-native/wrist528-c{N}-wristDiagnosis/wrist528-axis.json';a=json.loads(q.read_text())
  assert a['capture_only'] and a['guard_status'] in {'PASS','FAIL'}
  assert (a['guard_status']=='PASS') is (not a['known_failures'])
  assert max(r['hand_world_max_error_m'] for r in a['rows'])<=1e-6 and max(r['fist_surface_error_m'] for r in a['rows'])<=.00004 and max(r['arm_matrix_max_error'] for r in a['rows'])<=1e-6 and all(r['horse_unchanged'] for r in a['rows'])
  note='Diagnostic capture ONLY: outside-interface guard remainsFAILand is not waived. Exact visible clasp, upper/lower-arm poses and horse preserved. Readable scene and bound measurement/weight data may feed diagnostic image acquisition, never art/production acceptance.'
 elif name=='wristAxis':
  q=R/f'.runtime/factory-native/wrist528-c{N}-wristAxis/wrist528-axis.json';a=json.loads(q.read_text())
  assert a['frames']==list(range(276,302)) and all(r['horse_unchanged'] for r in a['rows'])
  assert max(r['after_joint_axis_angle_deg'] for r in a['rows'])<=25.01
  assert a['guard_status']=='PASS' and not a['known_failures']
  assert max(r['hand_world_max_error_m'] for r in a['rows'])<=1e-6 and all(r['outside_allowed_interface_max_error_m']<=r['outside_roundoff_limit_m']<=1e-5 for r in a['rows']) and max(r['arm_matrix_max_error'] for r in a['rows'])<=1e-6
  assert max(r['fist_surface_error_m'] for r in a['rows'])<=.00004
  note='Actual26frame distal wrist orientation/bridge derivative returned. Full evaluated source605visible clasp unchanged, upper/lower arm and horse frozen, outside wrist region unchanged and hand surface enclosed. Joint-axis target attained as an engineering check only; actual naturalness/reference motion remains unqualified.'
 elif name=='wristCurve':
  q=R/f'.runtime/factory-native/wrist528-c{N}-wristCurve/wrist528-curve.json';a=json.loads(q.read_text())
  assert a['frames']==list(range(276,302)) and a['raw_hand_unchanged'] and all(r['horse_unchanged'] for r in a['rows'])
  assert max(r['fist_surface_error_m'] for r in a['rows'])<=.00004 and max(r['outside_wrist_max_error_m'] for r in a['rows'])<=1e-6 and max(r['arm_matrix_max_error'] for r in a['rows'])<=1e-6
  assert min(r['heel_bend']['minimum_jacobian'] for r in a['rows'])>=.02 and max(r['heel_bend'].get('protected_max_displacement_m',0) for r in a['rows'])==0
  note='Actual26frame bounded wrist-heel/bridge derivative returned. Raw source hand basis and protected distal coordinates retained; horse and arm matrices unchanged, evaluated hand surface enclosed and outside anatomical wrist region unchanged. This is transport/preservation only: grip appearance, wrist naturalness, motion and interfaces remain unqualified.'
 else:
  q=R/run['artifacts']['frames']['path'];a=json.loads(q.read_text());assert a
  note='Actual saved/reopened diagnostic images returned with frame/view/source binding. Transport only; image visibility, original-reference correspondence, natural wrist and motion require actual separate observation. No art proof.'
 ev['actual_readback']=dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
 req=next(x['requirements'] for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
 v=dict(verdict='PASS',observation=note,comparison='Source/transport conditions only, no anatomy or DirectorAV judgment.',open_defects=[],evidence=ev,run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={r:dict(status=('FAIL' if name=='wristDiagnosis' and r=='preservation' and a.get('guard_status')=='FAIL' else ('PASS' if r=='preservation' else 'NOT_TESTED')),observation=note) for r in req})
 B.record_review(T,name,v);(D/f'{N}-{name}-transport.json').write_text(json.dumps(v,indent=2)+'\n');print(note)
