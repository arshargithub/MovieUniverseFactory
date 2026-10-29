from pathlib import Path
import json,sys
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.native_admission import Bridge,BLENDER_BIN
from movie_factory.adapters.blender.horse_forward412 import SOURCE
r=Path(__file__).resolve().parents[1];c=w.Controller(r,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');name=sys.argv[1];step=next(x for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id']==name)
bridge=Bridge(c);previous=bridge.runs(s);recipe_data=p.read_json(r,step['native_recipe']['path'])
manual=any(e.get('kind') in ['mounted_manual412_field','mounted_pivot416'] for e in recipe_data.get('edits',[]))
if step.get('native_parent'):parent=step['native_parent']
elif manual or not step['depends_on']:parent=dict(path=SOURCE[0],sha256=SOURCE[1])
else:parent=previous[step['depends_on'][0]]['artifacts']['native']
if recipe_data['operation'] in {'nihang_frames','nihang_render'}:
 source_run=next(v for v in previous.values() if v.get('artifacts',{}).get('native')==parent)
 selected=p.read_json(r,source_run['artifacts']['snapshot']['path'])['frame']
 if selected!=recipe_data['frame']:raise ValueError('SAVE_RENDER_SELECTED_FRAME_MISMATCH_BEFORE_WORKER')
run=bridge.dispatch(s['task'],name,f'horse416-c{s["cycle"]}-{name}',parent=parent,blender_bin=BLENDER_BIN,timeout=600,recipe=step['native_recipe']);out=r/f'results/horse416/c{s["cycle"]}';out.mkdir(exist_ok=True);(out/(name+'-run.json')).write_text(json.dumps(run,indent=2)+'\n');print(run['status'],run.get('error'))
