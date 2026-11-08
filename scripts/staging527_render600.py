"""Sequential admitted evidence; one heavy worker, no artistic qualification."""
import subprocess,sys
for name in ['palm','matched','reverse','dorsal','film']:
 subprocess.run([sys.executable,'scripts/staging527_dispatch.py',name],check=True)
 subprocess.run([sys.executable,'scripts/staging527_transport.py',name],check=True)
