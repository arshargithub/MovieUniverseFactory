"""Sequential admitted inspection/control/target; no artistic assertion."""
from pathlib import Path
import subprocess
R=Path.cwd()
for action,step in [('dispatch','inspectGrip'),('transport','inspectGrip'),('dispatch','gripTarget')]:
    r=subprocess.run([str(R/'.venv/bin/python'),str(R/f'scripts/grip505_{action}539.py'),step],capture_output=True,text=True)
    print(action,step,r.returncode,r.stdout[-1200:],flush=True)
    if r.returncode:
        print(r.stderr[-1800:],flush=True);raise SystemExit(r.returncode)
