"""Canonical serial native dispatch for the already admitted head529plan."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.native_admission import Bridge,BLENDER_BIN,timeout_limit
from movie_factory.hash_validation479 import scope
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';name=sys.argv[1]
hold=R/'results/hoist530/DISPATCH_HOLD.json'
if hold.exists():raise SystemExit('SCOPED_HOLD: '+hold.read_text()[:400])
with scope():
 s=C.state(T);assert s['stage']=='EXECUTING';N=s['cycle'];E=R/f'results/hoist530/c{N}';B=Bridge(C);step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);parent=step.get('native_parent')
 if parent is None:parent=B.runs(s)[step['depends_on'][0]]['artifacts']['native']
 recipe=p.read_json(R,step['native_recipe']['path']);run=B.dispatch(T,name,f'hoist530-c{N}-{name}',parent=parent,blender_bin=BLENDER_BIN,timeout=timeout_limit(recipe,task=T,unit='grip475'),recipe=step['native_recipe']);(E/(name+'-run.json')).write_text(json.dumps(run,indent=2)+'\n');print(dict(status=run['status'],error=run.get('error'),artifacts=list(run.get('artifacts',{}))));raise SystemExit(0 if run['status']=='RETURNED' else 1)
