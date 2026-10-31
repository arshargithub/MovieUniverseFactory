"""Serial admitted read-only controls, never concurrent Blender workers."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf
from movie_factory.native_admission import Bridge,BLENDER_BIN
R=Path.cwd();T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');B=Bridge(C)
for name in [f'preview440_{i}' for i in range(5)]:
 s=C.state(T);assert s['cycle']==365 and C.governance_status(T)['spent']<=101
 step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);runs=B.runs(s)
 parent=runs['preview_source440']['artifacts']['native']
 run=B.dispatch(T,name,f'leader429-c365-{name}',parent=parent,blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe'])
 p=R/'results/nihang429-leader/c365';p.mkdir(exist_ok=True);(p/(name+'-run.json')).write_text(json.dumps(run,indent=2))
 print(name,run['status'],run.get('error'),flush=True)
 if run['status']!='RETURNED':raise SystemExit(1)
