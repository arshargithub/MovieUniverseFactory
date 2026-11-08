"""Admitted grant-end diagnostic evidence, preserving known visible failures."""
import subprocess,sys
subprocess.run([sys.executable,'scripts/staging527_transport.py','stageBody'],check=True)
for name in ['denseA','denseB','reverseA','reverseB','handlesReference','handles0','handles1','handles2','handles3','handles4']:
 subprocess.run([sys.executable,'scripts/staging527_dispatch.py',name],check=True)
 subprocess.run([sys.executable,'scripts/staging527_transport.py',name],check=True)
