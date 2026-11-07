"""Serial admitted diagnostic components; per-operation identity-checked hash scope."""
import runpy,sys
from movie_factory.hash_validation479 import scope
for step in ['reverseFail','palmControls','backControls','axialFail']:
 with scope():
  sys.argv=['scripts/grip521_dispatch.py',step]
  try:runpy.run_path('scripts/grip521_dispatch.py',run_name='__main__')
  except SystemExit as e:
   if e.code not in (0,None):raise
  sys.argv=['scripts/grip521_transport.py',step]
  runpy.run_path('scripts/grip521_transport.py',run_name='__main__')
 print('Actual diagnostic component complete:',step,flush=True)
