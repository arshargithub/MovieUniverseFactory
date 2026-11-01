"""Serial resumable admitted final frames; no new cycles or automatic retries."""
import json,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang455-spear-arm';O=D/'final';O.mkdir(exist_ok=True);C=wf.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';B=Bridge(C);s=C.state(T);assert s['cycle']==385 and s['max_corrections']==385;match=json.loads((D/'PROFILE_MATCH382.json').read_text());assert match['status']=='PASS_CALIBRATED_SOURCE_PROFILE' and match['max_rgb']==match['max_camera_entry_delta']==0;B.qualified(B.runs(s)['probe382']);done=[]
for i in range(9):
 name='full382_'+str(i);s=C.state(T);assert s['cycle']==385;r=B.runs(s).get(name)
 if r is None:subprocess.run([str(R/'.venv/bin/python'),'scripts/spear455_dispatch.py',name],check=True,cwd=R);r=B.runs(C.state(T))[name]
 assert r['status']=='RETURNED','Failed native run requires same-history replan, not automatic retry.'
 with C.connect() as con:review=con.execute('SELECT record FROM native_reviews WHERE run=?',(r['id'],)).fetchone()
 if review is None:subprocess.run([str(R/'.venv/bin/python'),'scripts/spear455_transport.py',name],check=True,cwd=R)
 B.qualified(r);rows=pk.read_json(R,r['artifacts']['frames']['path']);base=R/Path(r['artifacts']['frames']['path']).parent;sheet=Image.new('RGB',(720,1112),(28,28,28));draw=ImageDraw.Draw(sheet)
 for j,row in enumerate(rows):
  im=Image.open(base/row['file']).convert('RGB').resize((144,256));x=j%5*144;y=j//5*278;sheet.paste(im,(x,y+20));draw.text((x+4,y+3),str(row['frame']),fill='white')
 sheet.save(O/f'batch-{i}.jpg');done.append(dict(step=name,frames=[x['frame'] for x in rows],run=r['id']));(O/'batch-progress.json').write_text(json.dumps(dict(cycle=385,correction_ceiling=385,completed=done,source=match['source'],authority='Same455grant; no retries, newcycles, model calls or spend.'),indent=2)+'\n');print('Completed source-checked batch',i+1,'of9',flush=True)
print('All finalnativeframes returned; artisticframe/AVreviewnotinferred.',flush=True)
