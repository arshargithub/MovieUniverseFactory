"""Serial execution of the already prepared canonical plan. No new allowance."""
import subprocess,sys
for args in [('scripts/wrist528_stage.py',),('scripts/wrist528_challenge.py',),('scripts/wrist528_dispatch.py',sys.argv[1]),('scripts/wrist528_transport.py',sys.argv[1])]:
 subprocess.run([sys.executable,*args],check=True)
 print('Completed:',args[0],flush=True)
