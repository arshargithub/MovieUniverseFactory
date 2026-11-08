"""Serial execution of the admitted read-only boundary proof."""
import subprocess,sys
for step in ['stageBody','handlesFilm','handlesReference']:
 subprocess.run([sys.executable,'scripts/staging527_dispatch.py',step],check=True)
 subprocess.run([sys.executable,'scripts/staging527_transport.py',step],check=True)
