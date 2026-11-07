"""Serial existing565render recipes only; transport is not visual acceptance."""
import subprocess,sys
for step in ['reverseA','reverseB','filmA','filmB']:
 subprocess.run([sys.executable,'scripts/grip520_dispatch.py',step],check=True)
 subprocess.run([sys.executable,'scripts/grip520_transport.py',step],check=True)
 print('Contiguous component complete:',step,flush=True)
