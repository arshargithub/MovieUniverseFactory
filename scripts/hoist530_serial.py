"""Serial admitted operations; no automatic retry or artistic review/promotion."""
import subprocess,sys
for step in sys.argv[1:]:
 for script in ['hoist530_dispatch.py','hoist530_transport.py']:
  result=subprocess.run([sys.executable,'scripts/'+script,step])
  if result.returncode:raise SystemExit(result.returncode)
 print('COMPLETED_TRANSPORT_ONLY',step,flush=True)
