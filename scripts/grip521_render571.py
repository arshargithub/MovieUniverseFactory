"""Serial already-admitted corrected proof views; one native worker at a time."""
import runpy,sys
from movie_factory.hash_validation479 import scope
for step in ['palm','back','reverseA','reverseB','filmA','filmB']:
 with scope():
  sys.argv=['scripts/grip521_dispatch.py',step]
  try:runpy.run_path('scripts/grip521_dispatch.py',run_name='__main__')
  except SystemExit as e:
   if e.code not in (None,0):raise
  sys.argv=['scripts/grip521_transport.py',step];runpy.run_path('scripts/grip521_transport.py',run_name='__main__')
 print('Corrected proof component complete:',step,flush=True)
