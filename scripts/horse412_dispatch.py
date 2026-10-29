from pathlib import Path
import sys,json
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.native_admission import Bridge,BLENDER_BIN
from movie_factory.adapters.blender.horse_forward412 import SOURCE
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';s=c.state(t);name=sys.argv[1];step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
parent=dict(path=SOURCE[0],sha256=SOURCE[1]) if name=='source' else p.read_json(r,'results/horse412/source-run.json')['artifacts']['native']
run=Bridge(c).dispatch(t,name,'horse412-c271-'+name,parent=parent,blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe']);(r/f'results/horse412/{name}-run.json').write_text(json.dumps(run,indent=2)+'\n');print(run['status'],run.get('error'))
