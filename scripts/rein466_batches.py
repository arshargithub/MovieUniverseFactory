"""Serial admitted renders after manually cleared early controls; no native fallback."""
import subprocess,sys,json
from pathlib import Path
D=Path('results/arms466-rein-response');
# No view can follow a numerically intersecting hand response. This additional
# phase veto is separate from transport preservation and artistic judgment.
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
from movie_factory import production_knowledge as pk
C=Controller(Path.cwd(),'.runtime/factory-entry.sqlite3');state=C.state('sikh335-supporting-appearance');rr=Bridge(C).runs(state)['response466'];assert rr['status']=='RETURNED'
p=Path(rr['artifacts']['native']['path']);assert pk.file_hash(p)==rr['artifacts']['native']['sha256']
x=json.loads((p.parent/'rein466.json').read_text())
assert [r['frame'] for r in x['clearance']['rows']]==list(range(296,338))
assert all(r['closed_manifold'] and r['consistent_inside_over_3mm']==0 for r in x['clearance']['rows']),'HAND_HORSE_CLEARANCE_VETO'
for step in sys.argv[1:]:
 p=D/(step+'-batch.log')
 with p.open('w') as out:
  a=subprocess.run(['.venv/bin/python','scripts/rein466_dispatch.py',step],stdout=out,stderr=subprocess.STDOUT)
 if a.returncode:print('FAILED',step,str(p),flush=True);raise SystemExit(a.returncode)
 with p.open('a') as out:
  a=subprocess.run(['.venv/bin/python','scripts/rein466_transport.py',step],stdout=out,stderr=subprocess.STDOUT)
 print('RETURNED',step,flush=True)
 if a.returncode:raise SystemExit(a.returncode)
