"""Sequential admitted read-only batches after actual pose/source review."""
import subprocess
from pathlib import Path
D=Path('results/nihang454-native-resume/repair375')
for name in ['preview375_'+str(i) for i in range(5)]:
 with (D/(name+'-dispatch.log')).open('w') as f:r=subprocess.run(['.venv/bin/python','scripts/rein454_repair375_dispatch.py',name],stdout=f,stderr=subprocess.STDOUT)
 print(name,'native_exit',r.returncode,flush=True)
 if r.returncode:raise SystemExit(r.returncode)
 with (D/(name+'-transport.log')).open('w') as f:r=subprocess.run(['.venv/bin/python','scripts/rein454_repair375_preview_transport.py',name],stdout=f,stderr=subprocess.STDOUT)
 print(name,'transport_exit',r.returncode,flush=True)
 if r.returncode:raise SystemExit(r.returncode)
