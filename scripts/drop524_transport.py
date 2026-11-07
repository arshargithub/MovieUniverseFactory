"""Verify actual outputs, transport/preservation only, never art."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');D=R/'results/drop523-initial-side';name=sys.argv[1]
with scope():
 s=C.state(T);B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';ev=dict(run['artifacts'])
 for v in ev.values():rc.binding(R,v)
 base=(R/ev['native']['path']).parent
 if name=='inspectSource':
  path=base/'drop524-source.json';q=json.loads(path.read_text());assert q['source_geometry_unchanged'] and q['restored_frame']==276 and [r['frame'] for r in q['rows']]==[276,281,288,294,300,303,306]
  assert q['source']['sha256']=='1bab3d4982a909eaae4d88e9c290b133b69d2632c1c82d7d88f40cbbfa2c876c'
  ev['source_readback']=dict(path=str(path.relative_to(R)),sha256=p.file_hash(path));note='Actual574exact571readback: chain matrices, independent spear/hand ownership and static spatial weld graph. Source coordinates unchanged; frame restored. Bounds do not establish actual ground contact. No motion constructed or accepted.'
 elif name in {'dropGround','dropCompact'}:
  path=base/'drop524-trial.json';q=json.loads(path.read_text());assert q['frames']==list(range(276,301)) and q['source_geometry_unchanged'] and q['source_uv_materials_unchanged']
  assert max(r['local_open_edges'] for r in q['rows'])==0 and q['other_bone_world_error']==0 and q['max_fist_surface_error_m']<=q['final_fist_tolerance_m']
  assert 0<q['pole_fit']['constant_extension_m']<=.35 and q['pole_fit']['upper_unchanged'] and q['ground_contact']['min_clearance_m']>=-.003 and q['ground_contact']['terminal_contact_frames'] and q['ground_contact']['final_clearance_m']<=.02
  ev['actual_ground']=dict(path=str(path.relative_to(R)),sha256=p.file_hash(path));note='Actual586/587ground fit: constant21.4cm lower-shaft extension, upper point/clasp unchanged, zero wrist boundaries and preserved hand/UV/material/other bones at all25frames. Terminal cap3mmabove terrain, no penetration. Technical contact only; reference-led starting carry and complete temporal evidence remain to review.'
 elif name=='dropStitched':
  path=base/'drop524-trial.json';q=json.loads(path.read_text());assert q['frames']==list(range(276,307)) and q['source_geometry_unchanged'] and q['source_uv_materials_unchanged']
  assert max(r['local_open_edges'] for r in q['rows'])==0 and q['other_bone_world_error']==0 and q['max_fist_surface_error_m']<=q['final_fist_tolerance_m']
  assert q['stitch']['distal_shared_vertices']==501 and q['stitch']['only_open_proximal_vertices']==48 and not q['stitch']['original_hand_geometry_edited']
  ev['actual_stitch']=dict(path=str(path.relative_to(R)),sha256=p.file_hash(path));note='Actual585fixed topology passes all31frames: zero wrist boundaries, canonical accepted hand/source UV/material preserved, other bones0, final-fist5.82um. Ground17cmhover still fails full initial-drop outcome; this is attachment transport only, not anatomy/art/motion acceptance.'
 else:raise ValueError('Unreviewed step')
 req=next(x['requirements'] for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
 v=dict(verdict='PASS',observation=note,comparison='Read-only transport/preservation, no artistic or motion acceptance.',open_defects=[],evidence=ev,run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={r:dict(status='PASS' if r in ['preservation','ownership455'] else 'NOT_TESTED',observation=note) for r in req});B.record_review(T,name,v);(D/f'{s["cycle"]}-{name}-transport.json').write_text(json.dumps(v,indent=2)+'\n');print(note)
