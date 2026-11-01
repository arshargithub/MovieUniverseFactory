"""Bounded existing-task441dispatch through canonical admitted bridge only."""
import json,sys
from pathlib import Path
from movie_factory import production_workflow as wf
from movie_factory.native_admission import Bridge,BLENDER_BIN
R=Path.cwd();D=R/'results/nihang454-native-resume/preview373';T='sikh335-supporting-appearance';c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state(T);assert 366<=s['cycle']<=375 and s['max_corrections']==375 and c.governance_status(T)['spent']<=110,'Existing439authority only';name=sys.argv[1];br=Bridge(c);step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);runs=br.runs(s);parent=step.get('native_parent') or (runs[step['depends_on'][0]]['artifacts'].get('native') or runs[step['depends_on'][0]]['parent']);run=br.dispatch(T,name,f'leader454-c{s["cycle"]}-previewr2-{name}',parent=parent,blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe']);O=D/f'c{s["cycle"]}';O.mkdir(exist_ok=True);(O/(name+'-run.json')).write_text(json.dumps(run,indent=2));print(run['status'],run.get('error'));print({k:v['path'] for k,v in run.get('artifacts',{}).items()});raise SystemExit(0 if run['status']=='RETURNED' else 1)
