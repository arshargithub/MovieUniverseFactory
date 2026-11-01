"""Serial admitted controls, transport only between them; no artistic assertion."""
import subprocess,sys
from pathlib import Path
R=Path.cwd();py=R/'.venv/bin/python'
for name in sys.argv[1:]:
 for script in ['spear455_dispatch.py','spear455_transport.py']:
  subprocess.run([str(py),'scripts/'+script,name],check=True,cwd=R)
