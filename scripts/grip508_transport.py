"""Verify returned source/control transport only; never art qualification."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();N=int(sys.argv[1]);name=sys.argv[2];T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 s=C.state(T);assert s['cycle']==N;B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';assert set(next(x for x in s['brief']['production_contract397']['operations'] if x['id']==name)['produces'])=={'transport'}
 for value in run['artifacts'].values():rc.binding(R,value)
 assert not p.read_json(R,run['artifacts']['scripts']['path']).get('known_source_defects')
 if name=='gripTarget':
  folder=R/Path(run['artifacts'].get('native',run['parent'])['path']).parent;x=p.read_json(R,str((folder/'alignment508.json').relative_to(R)));assert x['frame']==276 and x['unbound'] and not x['artistic_acceptance']
  if x.get('diagnostic'):assert x['geometry_unchanged'] and x['materials_restored'] and x['normal_modifier_restored']
  else:assert x['protected_coordinate_error']==0 and x['shaft_contact_error_m']<=1e-6 and x['other_meshes_rig_and_bridge_unchanged'] and x['materials_unchanged'] and x['new_degenerate_faces']==0 and x['pose_error']<=1e-5 and x['shaft_matrix_error']==0
 note='Exact returned bindings/script diagnostic and restored/frozen-domain technical controls only. No anatomical/appearance/motion acceptance.';v=dict(verdict='PASS',observation=note,comparison='Technical transport only; no visual authority.',open_defects=[],evidence=run['artifacts'],run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']});B.record_review(T,name,v);(R/f'results/grip508-wrist-alignment/c{N}'/(name+'-transport.json')).write_text(json.dumps(v,indent=2)+'\n');print(name,'transport verified; no art pass')
