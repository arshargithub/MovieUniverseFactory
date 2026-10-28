from pathlib import Path
import json,sys
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge,BLENDER_BIN
r=Path(__file__).resolve().parents[1];c=wf.Controller(r,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');name=sys.argv[1];step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);bridge=Bridge(c)
parent=pk.read_json(r,'results/horse402/neutral403-proof.json')['evidence']['source_native'] if name=='retarget' else bridge.runs(s)['retarget']['artifacts']['native']
run=bridge.dispatch(s['task'],name,'horse404-c269-'+name,parent=parent,blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe']);(r/f'results/horse402/final269-{name}-run.json').write_text(json.dumps(run,indent=2)+'\n');print(run['status'],run.get('error'))
