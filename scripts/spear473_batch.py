"""Serial admitted native transports, never an artistic-review substitute."""
import subprocess,sys
from pathlib import Path
D=Path('results/spear471-side-drop/recovery1');D.mkdir(exist_ok=True)
for name in sys.argv[1:]:
 p=D/(name+'-batch.log')
 with p.open('w') as log:
  r=subprocess.run(['.venv/bin/python','scripts/spear473_dispatch.py',name],stdout=log,stderr=subprocess.STDOUT)
 if r.returncode:print('FAILED',name,str(p),flush=True);raise SystemExit(r.returncode)
 with p.open('a') as log:r=subprocess.run(['.venv/bin/python','scripts/spear471_transport.py',name],stdout=log,stderr=subprocess.STDOUT)
 print(name,'transport returned' if not r.returncode else 'REVIEW FAILED',flush=True)
 if r.returncode:raise SystemExit(r.returncode)
