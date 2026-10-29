import sys,json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge,BLENDER_BIN
R=Path.cwd();c=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');name=sys.argv[1];b=Bridge(c);steps={x['id']:x for x in s['planning_artifacts']['STRATEGIZING']['steps']};step=steps[name];runs=b.runs(s);parent=step.get('native_parent') or (runs[step['depends_on'][0]]['artifacts'].get('native') or runs[step['depends_on'][0]]['parent']);run=b.dispatch(s['task'],name,f'shot424-c{s["cycle"]}-{name}',parent=parent,blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe']);o=R/'results/shot424'/f'c{s["cycle"]}';o.mkdir(exist_ok=True);(o/(name+'-run.json')).write_text(json.dumps(run,indent=2));print(run['status'],run.get('error'));print({k:v['path'] for k,v in run.get('artifacts',{}).items()})
