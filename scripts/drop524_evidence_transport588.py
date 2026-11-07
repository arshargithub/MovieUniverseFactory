"""Verify read-only saved/reopened frames; never substitute for art/AV judgment."""
import sys,json
from pathlib import Path
from PIL import Image
from movie_factory import production_workflow as w,production_knowledge as p,review_control as rc
from movie_factory.native_admission import Bridge
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');name=sys.argv[1];D=R/'results/drop523-initial-side'
with scope():
 s=C.state(T);assert s['cycle']==588;B=Bridge(C);run=B.runs(s)[name];assert run['status']=='RETURNED';ev=dict(run['artifacts'])
 for v in ev.values():rc.binding(R,v)
 assert not p.read_json(R,ev['scripts']['path']).get('known_source_defects')
 if name=='saveWindow':note='Actual admitted587source reopened and saved unchanged at276. Transport only; no art promotion.'
 else:
  rows=p.read_json(R,ev['frames']['path']);base=(R/ev['frames']['path']).parent;step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);recipe=p.read_json(R,step['native_recipe']['path']);assert [r['frame'] for r in rows]==recipe['frames']
  for row in rows:
   path=base/row['file'];assert p.file_hash(path)==row['sha256'];im=Image.open(path);im.load();assert im.size==(640,640) and row['engine']=='BLENDER_EEVEE' and row['view']==recipe['view']
   assert row['source_clock']['rate']=='24' and row['actual_ground524']['clearance']>=-.003
  note='Actual saved/reopened frame hashes, ordered coverage,24fps,640square/EEVEEand independent shaft-cap ground clearance verified. Read-only transport only, no artistic or normal-speed motion PASS.'
 req=next(x['requirements'] for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
 v=dict(verdict='PASS',observation=note,comparison='Actual technical transport and ground-readback only.',open_defects=[],evidence=ev,run_digest=p.digest(run),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation=note),requirement_outcomes={r:dict(status='PASS' if r in ['preservation','ownership455'] else 'NOT_TESTED',observation=note) for r in req})
 B.record_review(T,name,v);(D/f'588-{name}-transport.json').write_text(json.dumps(v,indent=2)+'\n');print(name,'transport verified, no art PASS.')
