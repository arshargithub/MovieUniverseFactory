"""Serial admitted transport/view jobs; stops before any artistic verdict."""
import subprocess,sys,json
from pathlib import Path
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
R=Path.cwd();C=Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
def call(file,*args):subprocess.run([sys.executable,str(R/'scripts'/file),*args],cwd=R,check=True)
s=C.state(T);runs=Bridge(C).runs(s)
for step in s['planning_artifacts']['STRATEGIZING']['steps']:
 name=step['id'];s=C.state(T);B=Bridge(C);run=B.runs(s).get(name)
 if name.startswith('cloth') and name!='clothProbe':
  inspection=json.loads((R/'results/workflow463-outcome-review/CLOTH_PROBE_INSPECTION463.json').read_text());source=B.runs(s)['flag463']['artifacts']['native'];assert inspection['source']==source and inspection['status']=='PASS_TECHNICAL_FRAMING'
 if name.startswith('full463_') and name!='full463_0':
  match=json.loads((R/'results/workflow463-outcome-review/PROFILE_MATCH463.json').read_text());inspection=json.loads((R/'results/workflow463-outcome-review/PROFILE_INSPECTION463.json').read_text());source=B.runs(s)['source463']['artifacts']['native'];assert match['status']=='PASS_CALIBRATED_SOURCE_PROFILE' and match['source']==source and inspection['source']==source and inspection['status']=='PASS_TECHNICAL_FRAMING'

 if run is None:call('arms463_dispatch.py',name);s=C.state(T);run=Bridge(C).runs(s)[name]
 assert run['status']=='RETURNED',(name,run['status'])
 if name=='clothFilm':
  with C.connect() as con:reviewed=con.execute('SELECT record FROM native_reviews WHERE run=?',(run['id'],)).fetchone()
  if reviewed is None or 'pose_form' not in json.loads(reviewed[0]).get('proof_kinds397',[]):
   print('Cloth/arm controls returned. STOP for actual paired visual judgment.',flush=True);break
 if (name=='clothProbe' and not (R/'results/workflow463-outcome-review/CLOTH_PROBE_INSPECTION463.json').exists()) or name=='viewFilm' or (name=='full463_0' and not (R/'results/workflow463-outcome-review/PROFILE_INSPECTION463.json').exists()):print('Control returned. STOP for actual source-bound visual judgment.',flush=True);break
 with C.connect() as con:prior=con.execute('SELECT record FROM native_reviews WHERE run=?',(run['id'],)).fetchone()
 if prior is None:call('arms463_transport.py',name)
 else:Bridge(C).qualified(run)
 print('Transport only:',name,flush=True)
