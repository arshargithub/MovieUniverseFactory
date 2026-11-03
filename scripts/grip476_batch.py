"""Serial admitted steps; only actual numeric/source transport is recorded here."""
import runpy,sys
for step in sys.argv[1:]:
 for script in ['scripts/grip476_dispatch.py','scripts/grip476_transport.py']:
  # This node has one immutable review and must receive its actual typed
  # source-form proof after image inspection. A generic transport receipt
  # would consume that slot and cannot later be upgraded.
  if step=='formGate' and script.endswith('transport.py'):continue
  sys.argv=[script,step]
  try:runpy.run_path(script,run_name='__main__')
  except SystemExit as e:
   if e.code not in (None,0):raise
 print('Typed image review pending:' if step=='formGate' else 'Transport complete:',step,flush=True)
