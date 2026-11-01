"""Serial resumable admitted457final frames; no new cycles or automatic retries."""
import json,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang457-articulation';O=D/'final';O.mkdir(exist_ok=True);C=wf.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';B=Bridge(C);s=C.state(T);assert 386<=s['cycle']<=395 and s['max_corrections']==395;match=json.loads((D/'PROFILE_MATCH457.json').read_text());assert match['status']=='PASS_CALIBRATED_SOURCE_PROFILE' and match['max_rgb']<=1 and match['max_camera_entry_delta']==0;B.qualified(B.runs(s)['probe457']);done=[]
names=[x['id'] for x in s['planning_artifacts']['STRATEGIZING']['steps'] if x['id'].startswith('full457_')]
for i,name in enumerate(names):
 s=C.state(T);assert 386<=s['cycle']<=395;r=B.runs(s).get(name)
 if r is None:subprocess.run([str(R/'.venv/bin/python'),'scripts/articulation457_dispatch.py',name],check=True,cwd=R);r=B.runs(C.state(T))[name]
 assert r['status']=='RETURNED','Failed native run requires same-history replan, not automatic retry.'
 with C.connect() as con:review=con.execute('SELECT record FROM native_reviews WHERE run=?',(r['id'],)).fetchone()
 if review is None:subprocess.run([str(R/'.venv/bin/python'),'scripts/articulation457_transport.py',name],check=True,cwd=R)
 B.qualified(r);rows=pk.read_json(R,r['artifacts']['frames']['path']);base=R/Path(r['artifacts']['frames']['path']).parent;sheet=Image.new('RGB',(720,1112),(28,28,28));draw=ImageDraw.Draw(sheet)
 for j,row in enumerate(rows):
  im=Image.open(base/row['file']).convert('RGB').resize((144,256));x=j%5*144;y=j//5*278;sheet.paste(im,(x,y+20));draw.text((x+4,y+3),str(row['frame']),fill='white')
 sheet.save(O/f'batch-{i}.jpg');done.append(dict(step=name,frames=[x['frame'] for x in rows],run=r['id']));(O/'batch-progress.json').write_text(json.dumps(dict(cycle=s['cycle'],correction_ceiling=395,completed=done,source=match['source'],authority='Same457grant; no retries, newcycles, model calls or spend.'),indent=2)+'\n');print('Completed source-checked batch',i+1,'of'+str(len(names)),flush=True)
print('All finalnativeframes returned; artisticframe/AVreviewnotinferred.',flush=True)
