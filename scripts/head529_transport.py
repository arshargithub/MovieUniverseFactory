"""Actual native guard/transport reconciliation, explicitly not visual approval."""
import json,sys
from pathlib import Path
from PIL import Image
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';name=sys.argv[1]
with scope():
 s=C.state(T);N=s['cycle'];E=R/f'results/head529/c{N}';B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';ev=dict(run['artifacts'])
 for value in ev.values():rc.binding(R,value)
 if name=='headAlign':
  q=R/f'.runtime/factory-native/head529-c{N}-headAlign/head529.json';a=json.loads(q.read_text())
  capture=a.get('capture_failed_guard') is True
  assert a['raw_geometry_and_surfaces_unchanged'] and a['frames']==([276,296,301,302] if capture else list(range(252,392)))
  assert (a['guard_status']=='PASS') is (not a['known_failures'])
  assert all(r['horse_unchanged'] and r['hand_world_unchanged'] and r['non_head_bone_matrix_error']<1e-6 and r['protected_object_matrix_error']<1e-6 for r in a['rows'])
  if not capture:assert a['guard_status']=='PASS' and all(r['outside_skinning_pixel_upper_bound']<.25 for r in a['rows']) and a['skin_coupling529']['maximum_projected_upper_bound_px']==.25
  note='Actual140frame head-yaw/carried-owner derivative returned. Raw geometry/materials, non-head bones, protected hand/shaft/bridge owners, evaluated hand and horse preserved; head/neck and17head owners move, with separately measured sub-quarter-pixel source-skinned shoulder response at640/.82. Original roundoff failures remain explicitly recorded; no literal evaluated-skin freeze is claimed. Numeric facing/preservation guard is transport only; neck naturalness, reference match and motion remain unqualified.'
  if capture:note='FAILED-GUARD DIAGNOSTIC ONLY: actual four-pose head trial and worst-point coordinates returned. Outside-head guard retainsFAIL; frozen non-head bones, hand/shaft/horse verified only. Saved artifact may feed explicit diagnostic images, never readiness, art or a qualified prerequisite. No failed guard was waived.'
  ev['head_guard']=dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
  for label,filename in a['owner_readbacks'].items():
   if label not in {'before','after'}:continue
   f=q.parent/filename;ev['owner_'+label]=dict(path=str(f.relative_to(R)),sha256=p.file_hash(f))
 elif name=='sourceRead':
  q=R/run['artifacts']['snapshot']['path'];a=json.loads(q.read_text());assert a and run['artifacts'].get('native')
  assert p.read_json(R,run['recipe']['path'])['operation']=='nihang_save'
  note='Actual624read-only save/reopen and snapshot returned. No authoring operation, source promotion or artistic qualification;625images consume this same-package transport only.'
 else:
  q=R/run['artifacts']['frames']['path'];a=json.loads(q.read_text());folder=q.parent
  for row in a:
   f=folder/row['file'];assert p.file_hash(f)==row['sha256']
   with Image.open(f) as im:im.verify()
  note='Actual saved/reopened source-bound head-facing diagnostic frames returned. Image hash/transport only; actual revealing/intended/reference observations precede any pending Director queue. No artistic qualification.'
 ev['actual_readback']=dict(path=str(q.relative_to(R)),sha256=p.file_hash(q));requirements=next(x['requirements'] for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
 v=dict(verdict='PASS',observation=note,comparison='Declared native/source/transport conditions only; no anatomy or full-speed AVpass.',open_defects=[],evidence=ev,run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={r:dict(status=('FAIL' if name=='headAlign' and a.get('guard_status')=='FAIL' else 'PASS') if r=='preservation' else 'NOT_TESTED',observation=note) for r in requirements})
 B.record_review(T,name,v);(E/(name+'-transport.json')).write_text(json.dumps(v,indent=2)+'\n');print(note)
