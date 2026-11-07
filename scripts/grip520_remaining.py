"""Serial already-admitted image diagnostics; no artistic assertions."""
import subprocess,sys
for step in ['dorsal','axial','whole']:
 if step!='dorsal':subprocess.run([sys.executable,'scripts/grip520_dispatch.py',step],check=True)
 subprocess.run([sys.executable,'scripts/grip520_transport.py',step],check=True)
 print('Finished technical component',step,flush=True)
