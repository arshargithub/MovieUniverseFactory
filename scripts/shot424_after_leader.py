import time,subprocess
from pathlib import Path
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
R=Path.cwd();c=Controller(R,'.runtime/factory-entry.sqlite3');t='sikh335-supporting-appearance';cycle=c.state(t)['cycle'];expected=[x['id'] for x in c.state(t)['planning_artifacts']['STRATEGIZING']['steps'] if x['id'].startswith('leader-finish-')];started=time.monotonic()
while True:
 s=c.state(t)
 if s['cycle']!=cycle:raise RuntimeError('Task changed; no automatic continuation')
 runs=Bridge(c).runs(s)
 if any(runs.get(k,{}).get('status')=='FAILED' for k in expected):raise RuntimeError('Leader render failed; review required')
 if all(runs.get(k,{}).get('status')=='RETURNED' for k in expected):break
 if time.monotonic()-started>3600:raise RuntimeError('Bounded scheduler wait exhausted')
 time.sleep(10)
def call(script,*args):subprocess.run([str(R/'.venv/bin/python'),'scripts/'+script,*args],check=True)
call('shot424_dispatch.py','approach-source');call('shot424_review.py','approach-source','Original source saved at96; no actor changes. Named camera proof remains separate.');call('shot424_dispatch.py','approach-proof');print('APPROACH_PROOF_AWAITING_ACTUAL_IMAGE_REVIEW',flush=True)
