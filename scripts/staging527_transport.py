"""Bind actual technical outputs; never source/hash success as reference-pose acceptance."""
import sys,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/staging527';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';name=sys.argv[1]
with scope():
 s=C.state(T);N=s['cycle'];B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';ev=dict(run['artifacts'])
 for v in ev.values():rc.binding(R,v)
 base=(R/ev.get('native',run['parent'])['path']).parent
 step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
 if p.read_json(R,step['native_recipe']['path'])['operation']=='nihang_save':
  q=base/'snapshot.json';a=json.loads(q.read_text());assert a['frame']==276
  note='Admitted no-edit save/reopen returned from '+(step.get('native_parent') or run.get('parent'))['path']+'. Transport only; no pose, artistic or expanded source qualification.'
 elif name=='inspectStage':
  q=base/'staging527-inspection.json';a=json.loads(q.read_text());assert a['source_geometry_unchanged'] and a['restored_frame']==276 and [r['frame'] for r in a['rows']]==[276,294,300,303,333,339,367]
  assert a['source']['sha256']=='1bab3d4982a909eaae4d88e9c290b133b69d2632c1c82d7d88f40cbbfa2c876c';note='Actual read-only mounted inventory complete. Head accessories are object-parented, clothes are rigged, reins are separate world curves; torso posing must update these coupled owners. Source coordinates/frame restored; no pose/art acceptance.'
 elif name=='stageBody':
  q=base/'staging527-body.json';a=json.loads(q.read_text());assert a['source']['sha256']=='1bab3d4982a909eaae4d88e9c290b133b69d2632c1c82d7d88f40cbbfa2c876c'
  assert a['source_geometry_max_error_m']<=1e-7 and a['source_uv_materials_unchanged'] and a['accepted_horse_unchanged']
  deferred=a.get('deferred_wrist_frames',[]);guarded=[r for r in a['rows'] if r['frame'] not in deferred]
  assert max(r['wrist_boundaries'] for r in guarded)==0 and max(r['final_fist_surface_error_m'] for r in guarded)<=a['final_fist_tolerance_m']
  assert max(r['gaze_error_deg'] for r in a['rows'])<=2 and max(r['seat_anchor_error_m'] for r in a['rows'])<=1e-5
  if deferred:assert deferred==[301] and (base/'pose527.json').is_file()
  note='Actual body staging completed: source fist geometry/UV/materials preserved, horse probes unchanged, pelvis fixed, wrist closed and measured eye axis aimed at motorcycle proxy. This permits diagnostic renders only; natural pose and reference correspondence remain untested.'
  if (base/'pose527.json').exists():
   q=base/'pose527.json';a=json.loads(q.read_text());assert a['raw_geometry_max_error_m']<=1e-7 and a['surface_unchanged'] and a['accepted_horse_unchanged']
   assert max(r['fist_surface_error_m'] for r in a['rows'])<=a['fist_tolerance_m'] and max(r['wrist_boundaries'] for r in a['rows'])==0 and max(r['other_bones_max_error'] for r in a['rows'])<=1e-4 and min(r['ground_clearance_m'] for r in a['rows'])>=-.001
   assert set(deferred)<=set(a['frames']) and max(r.get('plant_world_matrix_error',0) for r in a['rows'])<=1e-5
   note='Actual carry/plant pose range returned: unchanged accepted hand and source surfaces, all'+str(len(a['frames']))+'horse hashes unchanged, non-arm bone transforms preserved, wrist closed and fixed spear endpoint grounded. Transport/preservation only; natural anatomy and motion still require actual paired evidence.'
 else:
  q=R/run['artifacts']['frames']['path'];a=json.loads(q.read_text());assert a
  note='Saved/reopened diagnostic images returned for '+name+'. Transport only: image observations/reference correspondence must be assessed separately; no pose/art acceptance.'
 ev['actual_readback']=dict(path=str(q.relative_to(R)),sha256=p.file_hash(q));req=next(x['requirements'] for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
 verdict=dict(verdict='PASS',observation=note,comparison='Source/transport evidence only; reference alignment and natural performance remain unqualified.',open_defects=[],evidence=ev,run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={r:dict(status='PASS' if r in ['preservation','ownership455'] else 'NOT_TESTED',observation=note) for r in req});B.record_review(T,name,verdict);(D/f'{N}-{name}-transport.json').write_text(json.dumps(verdict,indent=2)+'\n');print(note)
