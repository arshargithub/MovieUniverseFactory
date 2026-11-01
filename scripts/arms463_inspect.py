"""Build source-bound inspection controls only; no verdict is generated."""
import json
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/workflow463-outcome-review';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');O=D/f'c{s["cycle"]}';O.mkdir(exist_ok=True);runs=Bridge(C).runs(s)
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
rows=[]
for name,run in runs.items():
 if 'frames' not in run.get('artifacts',{}):continue
 for row in pk.read_json(R,run['artifacts']['frames']['path']):
  p=R/run['artifacts']['frames']['path'];im=p.parent/row['file'];sample=dict(frame=row['frame'],view=row['view'],native=run['parent'],image=bind(im),frame_manifest=run['artifacts']['frames']);sp=O/f'{name}-{row["frame"]}-sample.json';sp.write_text(json.dumps(sample,indent=2)+'\n');rows.append(dict(step=name,image=bind(im),sample=bind(sp),frame=row['frame'],view=row['view']))
 # All phase images per actual view, no interpolation or fabricated poses.
 ims=[r for r in rows if r['step']==name];sheet=Image.new('RGB',(360*min(3,len(ims)),390*((len(ims)+2)//3)),(45,45,45));draw=ImageDraw.Draw(sheet)
 for i,r in enumerate(ims):
  im=Image.open(R/r['image']['path']).convert('RGB');im=ImageOps.contain(im,(350,350));x=(i%3)*360;y=(i//3)*390;sheet.paste(im,(x+(360-im.width)//2,y+22));draw.text((x+8,y+4),f'{name} native {r["frame"]}',fill='white')
 sheet.save(O/(name+'-sheet.jpg'),quality=93)
(O/'samples.json').write_text(json.dumps(rows,indent=2)+'\n');print('Built inspection sheets:',[(n,str((O/(n+'-sheet.jpg')).relative_to(R))) for n in runs if 'frames' in runs[n].get('artifacts',{})])
