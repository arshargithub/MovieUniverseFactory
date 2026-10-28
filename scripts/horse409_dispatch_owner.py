from pathlib import Path
import json,sys
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge,BLENDER_BIN
from movie_factory.adapters.blender.horse_causal409 import SOURCES
r=Path(__file__).resolve().parents[1];c=wf.Controller(r,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');name=sys.argv[1];step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name);source='old42' if name=='old_export' else 'new80';path,sha,_=SOURCES[source];run=Bridge(c).dispatch(s['task'],name,'horse409-owner-'+name,parent=dict(path=path,sha256=sha),blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe']);(r/f'results/horse409/{name}-owner-run.json').write_text(json.dumps(run,indent=2)+'\n');print(run['status'],run.get('error'))
