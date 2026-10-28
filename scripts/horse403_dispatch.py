"""Dispatch only the existing admitted402source proof through Bridge."""
from pathlib import Path
import json,sys
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge,BLENDER_BIN
r=Path(__file__).resolve().parents[1];c=wf.Controller(r,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');name=sys.argv[1]
step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
bridge=Bridge(c)
if name=='import':
 p='.runtime/factory-native/sikh373-motion-c80-contact/scene.blend';parent=dict(path=p,sha256=pk.file_hash(r/p))
else:parent=bridge.runs(s)['import']['artifacts']['native']
result=bridge.dispatch(s['task'],name,'horse403-recovered-'+name,parent=parent,blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe'])
(r/f'results/horse402/recovered-{name}-run.json').write_text(json.dumps(result,indent=2)+'\n');print(result['status'],result.get('error'))
