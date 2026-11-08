"""Serial admitted evidence operations; no authoring, recipe or authority change."""
import subprocess,sys
subprocess.run([sys.executable,'scripts/staging527_transport.py','stageBody'],check=True)
for step in ['denseA','denseB','handlesFilm','handlesReference']:
 subprocess.run([sys.executable,'scripts/staging527_dispatch.py',step],check=True)
 subprocess.run([sys.executable,'scripts/staging527_transport.py',step],check=True)
