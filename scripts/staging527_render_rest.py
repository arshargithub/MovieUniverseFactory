"""Serial admitted renders; one native worker, no altered recipe/authority."""
import subprocess,sys
for name in sys.argv[1:]:
 if name not in {'reverse','film','context','matched','palm','dorsal','dense','denseA','denseB','handlesFilm','handlesReference'}:raise ValueError(name)
 subprocess.run([sys.executable,'scripts/staging527_dispatch.py',name],check=True)
 subprocess.run([sys.executable,'scripts/staging527_transport.py',name],check=True)
