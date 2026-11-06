"""Sequential registered fresh-image transport; never artist approval."""
from pathlib import Path
import subprocess,sys
R=Path.cwd();allowed={'dorsal','palmar','thumb','axial','shotClose','shotMedium'}
assert sys.argv[1:] and set(sys.argv[1:])<=allowed
for name in sys.argv[1:]:
    for action in ['dispatch','transport']:
        r=subprocess.run([str(R/'.venv/bin/python'),str(R/f'scripts/grip505_{action}537.py'),name],capture_output=True,text=True)
        print(name,action,r.returncode,r.stdout[-600:],flush=True)
        if r.returncode:
            print(r.stderr[-1600:],flush=True);raise SystemExit(r.returncode)
