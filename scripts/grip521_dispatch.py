"""Named current connection step, canonical admitted Bridge only."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.native_admission import Bridge,BLENDER_BIN,timeout_limit
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3');name=sys.argv[1]
with scope():
 s=C.state(T);assert s['stage']=='EXECUTING';N=s['cycle'];B=Bridge(C);step=next(q for q in s['planning_artifacts']['STRATEGIZING']['steps'] if q['id']==name);runs=B.runs(s)
 parent=step.get('native_parent')
 if parent is None:
  dep=runs[step['depends_on'][0]];parent=dep['artifacts'].get('native',dep['parent'])
 recipe=p.read_json(R,step['native_recipe']['path'])
 run=B.dispatch(T,name,f'grip521-c{N}-{name}',parent=parent,blender_bin=BLENDER_BIN,timeout=timeout_limit(recipe,task=T,unit='grip475'),recipe=step['native_recipe'])
 folder=R/f'results/grip521-connection-interface/c{N}';folder.mkdir(exist_ok=True);(folder/(name+'-run.json')).write_text(json.dumps(run,indent=2)+'\n')
 print(json.dumps(dict(status=run['status'],error=run.get('error'),artifacts=list(run.get('artifacts',{})))))
 raise SystemExit(0 if run['status']=='RETURNED' else 1)
