import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf
from movie_factory.native_admission import Bridge,BLENDER_BIN
R=Path.cwd();D=R/'results/nihang429-leader';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state(T);name=sys.argv[1];assert 362<=s['cycle']<=366 and c.governance_status(T)['spent']<=101,'Director440five-cycle cap';br=Bridge(c);step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);runs=br.runs(s);parent=step.get('native_parent') or (runs[step['depends_on'][0]]['artifacts'].get('native') or runs[step['depends_on'][0]]['parent']);run=br.dispatch(T,name,f'leader429-c{s["cycle"]}-{name}',parent=parent,blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe']);O=D/f'c{s["cycle"]}';O.mkdir(exist_ok=True);(O/(name+'-run.json')).write_text(json.dumps(run,indent=2));print(run['status'],run.get('error'));print({k:v['path'] for k,v in run.get('artifacts',{}).items()})
raise SystemExit(0 if run['status']=='RETURNED' else 1)
