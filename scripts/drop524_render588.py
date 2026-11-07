"""Only admitted read-only evidence, serial heavy workers."""
import runpy,sys
for step in ['fullA','fullB','reverseA','reverseB','palm','axial']:
 sys.argv=['scripts/drop524_dispatch.py',step]
 try:runpy.run_path('scripts/drop524_dispatch.py',run_name='__main__')
 except SystemExit as e:
  if e.code not in (None,0):raise
 sys.argv=['scripts/drop524_evidence_transport588.py',step];runpy.run_path('scripts/drop524_evidence_transport588.py',run_name='__main__')
 print('Completed',step,flush=True)
