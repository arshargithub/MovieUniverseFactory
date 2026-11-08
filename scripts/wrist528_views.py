"""Serial execution of named views already present in the admitted plan."""
import subprocess,sys
for name in sys.argv[1:]:
 subprocess.run([sys.executable,'scripts/wrist528_dispatch.py',name],check=True)
 subprocess.run([sys.executable,'scripts/wrist528_transport.py',name],check=True)
 print('Completed diagnostic view:',name,flush=True)
