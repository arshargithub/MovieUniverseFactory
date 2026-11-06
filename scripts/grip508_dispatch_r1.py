"""One source-admitted native operation, canonical database/Bridge only."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.native_admission import Bridge,BLENDER_BIN,timeout_limit
from movie_factory.hash_validation479 import scope
R=Path.cwd();N=int(sys.argv[1]);name=sys.argv[2];D=R/f'results/grip508-wrist-alignment/c{N}';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 s=C.state(T);assert s['cycle']==N;B=Bridge(C);step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);runs=B.runs(s);parent=step.get('native_parent') or (runs[step['depends_on'][0]]['artifacts'].get('native') or runs[step['depends_on'][0]]['parent']);run=B.dispatch(T,name,f'grip508-r1-c{N}-{name}',parent=parent,blender_bin=BLENDER_BIN,timeout=timeout_limit(p.read_json(R,step['native_recipe']['path']),task=T,unit='grip475'),recipe=step['native_recipe']);(D/(name+'-run.json')).write_text(json.dumps(run,indent=2)+'\n');print(run['status'],run.get('error'));raise SystemExit(0 if run['status']=='RETURNED' else 1)
