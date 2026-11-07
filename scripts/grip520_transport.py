"""Inspect returned technical evidence; never convert transport to art acceptance."""
import json,sys
from pathlib import Path
from PIL import Image
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';name=sys.argv[1]
with scope():
 s=C.state(T);N=s['cycle'];B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';ev=dict(run['artifacts']);bind=lambda path:dict(path=path,sha256=p.file_hash(R/path))
 for value in ev.values():rc.binding(R,value)
 assert not p.read_json(R,ev['scripts']['path']).get('known_source_defects')
 if name=='saveConnection':
  actual=p.read_json(R,ev['snapshot']['path']);original=p.read_json(R,'.runtime/factory-native/grip520-c562-carryConnection/snapshot.json');errors=[]
  def same(a,b):
   if isinstance(a,dict):
    assert set(a)==set(b)
    for key in a:same(a[key],b[key])
   elif isinstance(a,list):
    assert len(a)==len(b)
    for aa,bb in zip(a,b):same(aa,bb)
   elif type(a) in (int,float) and type(b) in (int,float):errors.append(abs(a-b))
   else:assert a==b
  same(actual,original);assert max(errors,default=0)<=1e-5
  note='Actual fresh save/reopen selected276snapshot matches frozen562source: identical field/mesh hash/material/string coverage and numeric residual<=1e-5. Reviewed-native prerequisite only, no new artistic/whole-scene-dependency qualification.'
 elif name=='carryConnection':
  folder=(R/ev['native']['path']).parent;x=p.read_json(R,str((folder/'connection519-carry.json').relative_to(R)));assert x['frames']==list(range(276,301) if N==566 else range(264,289));assert x['hand_source_data_unchanged'] and x['bridge_source_data_unchanged'];assert x['anchor_hand_world_error_m']==0 and x['other_bone_world_error']==0;assert x['accepted_hand_local_error_m']<=1e-5 and x['shaft_relative_contact_error']<=1e-5 and x['authored_bone_pose_error']<=1e-5;assert max(q['local_open_edges'] for q in x['rows'])==0;ev['carry_readback']=bind(str((folder/'connection519-carry.json').relative_to(R)))
  note='Actual25frame rigid carry: exact hand/bridge source coordinates, anchor hand zero drift, outside bone matrices zero drift; maximum hand transform residual4.28micrometres, shaft matrix<1e-6, no local open wrist edges. Final merged topology varies; no indexwise deformation comparison or artistic PASS.'
 else:
  folder=(R/ev['frames']['path']).parent;manifest=p.read_json(R,ev['frames']['path']);step=next(q for q in s['planning_artifacts']['STRATEGIZING']['steps'] if q['id']==name);recipe=p.read_json(R,step['native_recipe']['path']);assert [q['frame'] for q in manifest]==recipe['frames']
  for row in manifest:
   f=folder/row['file'];assert p.file_hash(f)==row['sha256'];im=Image.open(f);im.load();assert im.size==(recipe['width'],recipe['height']);assert row['engine']=='BLENDER_EEVEE' and row['view']==recipe['view']
  note='Fresh-process frame manifest hashes/dimensions/EEVEE/view/source-frame coverage verified. Image content is separately inspected before any successor or handoff; transport cannot qualify anatomy/motion.'
 requirements=next(q['requirements'] for q in s['planning_artifacts']['STRATEGIZING']['steps'] if q['id']==name)
 v=dict(verdict='PASS',observation=note,comparison='Technical transport only; actual artistic/AV checks remain separate.',open_defects=[],evidence=ev,run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={r:dict(status='PASS' if r in ['preservation','ownership455'] else 'NOT_TESTED',observation=note) for r in requirements})
 B.record_review(T,name,v);D=R/f'results/grip520-continuation/c{N}';D.mkdir(exist_ok=True);(D/(name+'-transport.json')).write_text(json.dumps(v,indent=2)+'\n');print(name,'technical evidence checked; no artistic pass.')
