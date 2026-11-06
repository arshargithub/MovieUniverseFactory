"""Sequential supported native steps, transport-only controls; no raw launcher."""
from pathlib import Path
import subprocess,sys
R=Path.cwd();n=int(sys.argv[1]);assert sys.argv[2:]
for name in sys.argv[2:]:
 assert name in {'inspectGrip','gripTarget','palmar','dorsal','axial','thumb','shotClose','shotMedium'}
 for action in ['dispatch','transport']:
  q=subprocess.run([str(R/'.venv/bin/python'),str(R/f'scripts/grip508_{action+"_r1" if action=="dispatch" else action}.py'),str(n),name],capture_output=True,text=True);print(n,name,action,q.returncode,q.stdout[-500:],flush=True)
  if q.returncode:print(q.stderr[-2200:],flush=True);raise SystemExit(q.returncode)
