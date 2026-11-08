import subprocess,sys
subprocess.run([sys.executable,'scripts/staging527_transport.py','stageBody'],check=True)
for name in ['matched','reverse','palm','dorsal','film','context']:
 subprocess.run([sys.executable,'scripts/staging527_dispatch.py',name],check=True)
 subprocess.run([sys.executable,'scripts/staging527_transport.py',name],check=True)
