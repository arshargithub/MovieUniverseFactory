"""Only admitted serial steps; source guards are not artistic approval."""
import subprocess,sys,json
from pathlib import Path
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
from movie_factory import production_knowledge as pk
R=Path.cwd();D=Path('results/spear469-opening-fix');C=Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');run=Bridge(C).runs(s)['carry469'];assert run['status']=='RETURNED'
x=pk.read_json(R,str(Path(run['artifacts']['native']['path']).parent/'spear469.json'));assert all(v['value']<=v['threshold'] for v in x['guard'].values())
for step in sys.argv[1:]:
 with (D/(step+'-batch.log')).open('w') as out:
  a=subprocess.run(['.venv/bin/python','scripts/spear469_dispatch.py',step],stdout=out,stderr=subprocess.STDOUT)
 if a.returncode:print('FAILED',step,flush=True);raise SystemExit(a.returncode)
 with (D/(step+'-batch.log')).open('a') as out:
  a=subprocess.run(['.venv/bin/python','scripts/spear469_transport.py',step],stdout=out,stderr=subprocess.STDOUT)
 print('RETURNED',step,flush=True)
 if a.returncode:raise SystemExit(a.returncode)
