"""One serial native worker; guard checks do not consume typed artistic review."""
import runpy,sys
for step in sys.argv[1:]:
 for script in ['scripts/grip481j_dispatch.py','scripts/grip481j_transport.py']:
  if step=='formGate' and script.endswith('transport.py'):continue
  sys.argv=[script,step]
  try:runpy.run_path(script,run_name='__main__')
  except SystemExit as e:
   if e.code not in (None,0):raise
 print('Typed image review pending:' if step=='formGate' else 'Transport complete:',step,flush=True)
