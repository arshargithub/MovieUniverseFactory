import subprocess,sys,json
from pathlib import Path
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
R=Path.cwd();c=Controller(R,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');prefix=sys.argv[1];br=Bridge(c)
for step in s['planning_artifacts']['STRATEGIZING']['steps']:
 name=step['id']
 if not name.startswith(prefix+'-finish-'):continue
 runs=br.runs(c.state(s['task']))
 if name not in runs:subprocess.run([str(R/'.venv/bin/python'),'scripts/shot424_dispatch.py',name],check=True)
 r=br.runs(c.state(s['task']))[name]
 if r['status']!='RETURNED':raise RuntimeError(name+': '+r.get('error','worker failed'))
 # Do not claim visual pass automatically. Independent chunks share the already
 # reviewed pose proof and source; all actual frames are reviewed before handoff.
 print('UNREVIEWED dense camera chunk',name,flush=True)
