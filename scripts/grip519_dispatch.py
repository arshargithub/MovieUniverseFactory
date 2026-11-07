"""Exact admitted519step through canonical Bridge, never raw Blender."""
import json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.native_admission import Bridge,BLENDER_BIN
from movie_factory.hash_validation479 import scope
R=Path.cwd();T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 s=C.state(T);assert s['stage']=='EXECUTING';step=s['planning_artifacts']['STRATEGIZING']['steps'][0];assert step['id']=='inspectConnection';N=s['cycle'];B=Bridge(C)
 run=B.dispatch(T,step['id'],f'grip519-c{N}-inspect',parent=step['native_parent'],blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe'])
 path=R/f'results/grip519-moving-connection/c{N}/inspect-run.json';path.write_text(json.dumps(run,indent=2)+'\n');print(json.dumps(dict(status=run['status'],error=run.get('error'),artifacts=list(run.get('artifacts',{})))))
 raise SystemExit(0 if run['status']=='RETURNED' else 1)
