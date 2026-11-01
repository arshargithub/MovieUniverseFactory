"""Serial admitted control renders; final art proof stays for actual inspection."""
import json,subprocess,sys
from pathlib import Path
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge

R=Path.cwd();T='sikh335-supporting-appearance';C=Controller(R,'.runtime/factory-entry.sqlite3')
prefix=sys.argv[1];assert prefix in {'target','pose','cloth'}
steps=[x['id'] for x in C.state(T)['planning_artifacts']['STRATEGIZING']['steps'] if x['id'].startswith(prefix) and x['id']!='target457']
assert steps
if prefix=='cloth':
    from articulation457_coverage import require_flag_views,require_probe
    state=C.state(T);planned=state['planning_artifacts']['STRATEGIZING']['steps'];require_flag_views([json.loads((R/x['native_recipe']['path']).read_text()) for x in planned]);probe=Bridge(C).runs(state).get('clothProbe');assert probe and probe['status']=='RETURNED','Inspect the single clothProbe before phase batches.'
    receipt=json.loads((R/'results/nihang457-articulation'/f'PROBE{state["cycle"]}.json').read_text());require_probe(R,receipt,probe['artifacts']['frame_333'])
for name in steps:
    s=C.state(T);runs=Bridge(C).runs(s)
    if name not in runs:
        subprocess.run([str(R/'.venv/bin/python'),str(R/'scripts/articulation457_dispatch.py'),name],check=True)
    else:
        assert runs[name]['status']=='RETURNED','No replay of failed/reserved native step.'
    run_id=Bridge(C).runs(C.state(T))[name]['id']
    with C.connect() as con:
        reviewed=con.execute('SELECT 1 FROM native_reviews WHERE run=?',(run_id,)).fetchone() is not None
    if name!=steps[-1] and not reviewed:
        subprocess.run([str(R/'.venv/bin/python'),str(R/'scripts/articulation457_transport.py'),name],check=True)
    print(name,'returned; final art proof pending' if name==steps[-1] else 'transport only',flush=True)
