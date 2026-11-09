"""Actual native guard/transport reconciliation, explicitly not visual approval."""
import json,sys
from pathlib import Path
from PIL import Image
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';name=sys.argv[1]
with scope():
 s=C.state(T);N=s['cycle'];E=R/f'results/hoist530/c{N}';B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';ev=dict(run['artifacts'])
 for value in ev.values():rc.binding(R,value)
 if name in {'ownersBefore','ownersAfter'}:
  q=R/f'.runtime/factory-native/hoist530-c{N}-{name}/owners530.json';a=json.loads(q.read_text())
  assert a['source']['sha256']==run['parent']['sha256'] and a['frame']==330 and a['source_unchanged'] and a['frozen_before']==a['frozen_after']
  assert set(a['owners'])=={'MF coherent Nihang body','502 UNBOUND static fist target','504 static wrist bridge input','leader spear shaft','horse.rig','leader spear point','MF363 physically solved tied pennant'}
  note='Actual exact-source seven-owner330readback and unchanged source returned. Metadata/source transport only; before/current comparison and visible/moving review remain separate. Read-only native alias is not artistic acceptance.'
 elif name=='flag':
  import numpy as np,hashlib
  q=R/f'.runtime/factory-native/hoist530-c{N}-flag/flag530.json';a=json.loads(q.read_text())
  assert a['source']['sha256']=='1b32cdb0ac68d94da9b81a8c6566b0a9d5a72debfa75159e8f0d0b84d9a90007'
  assert a['guard_status']=='PASS' and a['raw_before']==a['raw_after'] and a['point_geometry_unchanged'] and len(a['rows'])==140
  assert all(v is not False for row in a['rows'] for k,v in row.items() if k!='frame')
  assert a['maximum_pin_error']<=.006 and a['maximum_edge_stretch']<=1.7
  cache=q.parent/'flag363-cache.npz'
  with np.load(cache) as z:
   assert z['frames'].tolist()==list(range(230,377)) and np.isfinite(z['local_points']).all() and np.isfinite(z['pole_matrices']).all()
   assert hashlib.sha256(np.asarray(z['pole_matrices'],dtype='<f8').tobytes()).hexdigest()==a['new_provenance']['pole_matrix_sha256']
  ev['cache']=dict(path=str(cache.relative_to(R)),sha256=p.file_hash(cache))
  note='Actual current634pole Blender CLOTH230..376returned with original pin/stretch limits,140frame actor/horse/hand/pole/point/shape/mask preservation and11actual posed surface controls. Editable solver and current-input sampled cache retained. Transport only: cloth silhouette/attachment/clearance/full-speed and complete signal still require visual review.'
 elif name=='props':
  import numpy as np
  q=R/f'.runtime/factory-native/hoist530-c{N}-props/props530.json';a=json.loads(q.read_text())
  assert a['source']['sha256']=='1b32cdb0ac68d94da9b81a8c6566b0a9d5a72debfa75159e8f0d0b84d9a90007'
  assert a['raw_unchanged'] and a['raw_before']==a['raw_after']
  assert [r['frame'] for r in a['rows']]==[252,276,301,310,317,323,330,337,348,352,367,376,391]
  for r in a['rows']:
   assert len(r['objects'])==6 and np.isfinite(r['pole']).all()
   assert all(o['vertex_count']>0 and np.isfinite(o['pole_local_bounds']).all() for o in r['objects'])
  note='Actual13frame source634prop geometry/visibility/ownership readback returned; raw data unchanged. Diagnostic transport only: cause interpretation, assembly repair, flag rebake and all artistic qualification remain separate.'
 elif name=='inspect':
  q=R/f'.runtime/factory-native/hoist530-c{N}-inspect/hoist530-inspection.json';a=json.loads(q.read_text());assert a['source_unchanged'] and a['frames']==[276,286,296,300,301,302,306,310,314,318,322,326,330,334,340,348,360,367]
  assert a['source']['sha256']=='18d2736df0427fc54658125c531a198fe5476c103e29dc6b3ff1039157504eb0' and all('bones' in r and 'objects' in r and 'pre_topology' in r for r in a['rows'])
  import numpy as np
  arrays=R/f'.runtime/factory-native/hoist530-c{N}-inspect/hoist530-readback.npz'
  with np.load(arrays) as data:
   assert all(f'{label}_{f}' in data and np.isfinite(data[f'{label}_{f}']).all() for f in a['frames'] for label in ['hand','bridge','carrier','pre'])
  ev['arrays']=dict(path=str(arrays.relative_to(R)),sha256=p.file_hash(arrays))
  note='Actual18pose source624read-only joint/contact/owner study and evaluated hand/bridge/carrier/prejoin arrays returned; raw source unchanged. This is transport/ownership evidence only, no hoist pose or performance qualification.'
 elif name=='pose':
  q=R/f'.runtime/factory-native/hoist530-c{N}-pose/hoist530.json';a=json.loads(q.read_text());assert a['guard_status']=='PASS' and not a['known_failures'] and a['continuous_motion'] is False
  assert a['poses']==[314,330,348] and len(a['rows'])==140 and a['raw_geometry_surfaces_unchanged']
  assert all(r['nonarm_matrix_error']<1e-6 and r['horse_unchanged'] and r['source_hand_unchanged_outside_poses'] is not False and r['hand_expected_error_m']<2e-5 and r['enclosure_error_m']<4e-5 for r in a['rows'])
  for label in ['before','after']:
   f=q.parent/(label+'-owners530.json');ev['owner_'+label]=dict(path=str(f.relative_to(R)),sha256=p.file_hash(f))
  note='Actual3diagnostic hoist poses returned, with140frame frozen non-arm/head/right-hand/horse and outside-pose hand checks. Source raw geometry/surfaces preserved; accepted sampled hand surface carried rigidly and body/wrist enclosure checked. This is transport only: actual anatomy/reference review remains unqualified and sparse scene cannot qualify motion.'
  if a.get('source_wrist_corrective'):note='Actual3diagnostic poses returned with accepted301/276/286posed hand/bridge wrist-corrective surfaces, proper rigid prop transform and140frame protected-domain/raw/contact guards. The wrist surface articulates; the whole hand mesh is not claimed rigid. Transport only; actual cuff, clasp, arm/reference and later motion review remain unqualified.'
 elif name=='motion':
  import numpy as np
  from hoist530_clock import clock
  q=R/f'.runtime/factory-native/hoist530-c{N}-motion/hoist530.json';a=json.loads(q.read_text())
  assert a['guard_status']=='PASS' and not a['known_failures'] and a['continuous_motion'] is True and a['source_wrist_corrective']
  assert a['poses']==list(range(302,377)) and len(a['rows'])==140 and a['declared_motion_clip']==[276,376] and a['raw_geometry_surfaces_unchanged']
  assert all(r['nonarm_matrix_error']<1e-6 and r['horse_unchanged'] and r['source_hand_unchanged_outside_poses'] is not False and r['hand_expected_error_m']<2e-5 and r['enclosure_error_m']<4e-5 and r['outside_authored_arm_matrix_error']<1e-6 and r['outside_object_matrix_error']<1e-6 and r['outside_carrier_affine_bound_m']<2e-5 and r['outside_mask_error']<1e-6 and r['outside_source_shape_values_unchanged'] for r in a['rows'])
  prior=p.read_json(R,'.runtime/factory-native/hoist530-c633-pose/hoist530.json');current={r['frame']:r for r in a['pose_rows']};control={}
  for old in prior['pose_rows']:
   f=old['frame'];control[str(f)]=max(float(np.linalg.norm(np.array(current[f][k])-np.array(old[k]))) for k in ['shoulder','elbow','wrist','head'])
  assert max(control.values())<2e-5,control
  clocks=clock(a);clocks['static633_regression_error_m']=control;clocks['native_report']=dict(path=str(q.relative_to(R)),sha256=p.file_hash(q));cf=E/'actual-clock.json';cf.write_text(json.dumps(clocks,indent=2)+'\n');ev['clock']=dict(path=str(cf.relative_to(R)),sha256=p.file_hash(cf))
  for label in ['before','after']:
   f=q.parent/(label+'-owners530.json');ev['owner_'+label]=dict(path=str(f.relative_to(R)),sha256=p.file_hash(f))
  note='Actual75pose continuous24fpshoist clip276..376returned.140frame source/non-arm/horse, outside-arm/object/carrier/mask/source-shape and actual hand/enclosure/raw guards passed;314/330/348match633staticcontrols. Actual encoded geometry clocks are '+('within' if clocks['clock_pass'] else 'OUTSIDE')+' registered reference intervals. Transport only, not naturalness, Director motion, flag or production acceptance.'
 elif name=='sourceRead':
  q=R/run['artifacts']['snapshot']['path'];a=json.loads(q.read_text());assert a and run['artifacts'].get('native')
  assert p.read_json(R,run['recipe']['path'])['operation']=='nihang_save'
  note='Actual current-source read-only save/reopen and snapshot returned. No authoring operation, source promotion or artistic qualification; diagnostic images consume this same-package transport only.'
 else:
  q=R/run['artifacts']['frames']['path'];a=json.loads(q.read_text());folder=q.parent
  for row in a:
   f=folder/row['file'];assert p.file_hash(f)==row['sha256']
   with Image.open(f) as im:im.verify()
  note='Actual saved/reopened source-bound head-facing diagnostic frames returned. Image hash/transport only; actual revealing/intended/reference observations precede any pending Director queue. No artistic qualification.'
 ev['actual_readback']=dict(path=str(q.relative_to(R)),sha256=p.file_hash(q));requirements=next(x['requirements'] for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
 v=dict(verdict='PASS',observation=note,comparison='Declared native/source/transport conditions only; no anatomy or full-speed AVpass.',open_defects=[],evidence=ev,run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={r:dict(status=('FAIL' if name=='headAlign' and a.get('guard_status')=='FAIL' else 'PASS') if r=='preservation' else 'NOT_TESTED',observation=note) for r in requirements})
 if name=='motion':v['requirement_outcomes']['hoist_clock530']=dict(status='PASS' if clocks['clock_pass'] else 'FAIL',observation='Actual geometry-read phase clocks: '+json.dumps(clocks['events'])+'; timing arithmetic only, not naturalness.')
 B.record_review(T,name,v);(E/(name+'-transport.json')).write_text(json.dumps(v,indent=2)+'\n');print(note)
