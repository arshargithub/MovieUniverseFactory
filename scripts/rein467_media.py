"""Mixed-provenance review using only verified unchanged late frames."""
import json,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from movie_factory import production_knowledge as pk,review_metadata456 as md
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/rein467-start-reach';O=D/'media';O.mkdir(exist_ok=True);C=Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');assert s['cycle']==409
runs=Bridge(C).runs(s);bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n');font=ImageFont.truetype('/System/Library/Fonts/SFNSMono.ttf',14)
old=pk.read_json(R,'results/arms466-rein-response/c408-media/source-index.json');native=runs['start467']['artifacts']['native'];report=pk.read_json(R,str(Path(native['path']).parent/'rein466.json'));assert report['preserved_after_frame']==310
assert all(report['guard'][k]['value']<=report['guard'][k]['threshold'] for k in ['outside','outside_reins','frozen','horse','pole','local_hand','segments'])
controls=pk.read_json(R,'results/rein467-start-reach/CACHE_CONTROLS.json');assert {r['frame'] for r in controls['rows']}=={310,331}
# Same source geometry/materials; exact film camera and existing1RGB/64pixel
# repeat control. Diagnostic Rcamera sub-micrometre drift is disclosed, not
# promoted to strict pixel replay. Source-pose guards govern that physical reuse.
for row in controls['rows']:
 if row['view']=='Film':assert row['camera_delta']==0 and row['max_rgb']<=1 and row['changed_pixels']<=64
 else:assert row['camera_delta']<=1e-6
indices={};frames=list(range(296,332));dups=[]
for kind in ['R','Film']:
 idx={int(f):dict(v,reused_from408=True) for f,v in old[kind].items() if 310<=int(f)<=331}
 for name in ['phase'+kind,'dense'+kind]:
  run=runs[name];assert run['status']=='RETURNED';mb=run['artifacts']['frames'];p=R/mb['path'];rows=json.loads(p.read_text())
  for row in rows:
   f=row['frame'];im=p.parent/row['file'];assert pk.file_hash(im)==row['sha256'];item=dict(frame=f,image=bind(im),native=native,frame_manifest=mb,view=row['view'],camera_matrix=row['camera_matrix'],reused_from408=False)
   if f in idx and not idx[f].get('reused_from408'):dups.append(dict(view=kind,frame=f,first=idx[f]['image'],repeat=item['image']));continue
   idx[f]=item
 assert set(idx)==set(frames);indices[kind]=idx
 folder=O/('current'+kind);folder.mkdir(exist_ok=True);mapping=[]
 for loop in range(3):
  for f in frames:
   i=len(mapping);a=Image.open(R/idx[f]['image']['path']).convert('RGB');w,h=a.size;im=Image.new('RGB',(w,h+28),'#171717');im.paste(a,(0,28));ImageDraw.Draw(im).text((6,6),'409 - initial reach - 3 normal-speed loops',font=font,fill='white');im.save(folder/f'{i:04d}.png');mapping.append(dict(index=i,frame=f,source_id=idx[f]['native']['path'],native=idx[f]['native'],reused_from408=idx[f]['reused_from408']))
 clean=O/f'current-{kind}-clean.mp4';subprocess.run(['ffmpeg','-v','error','-n','-framerate','24','-i',str(folder/'%04d.png'),'-frames:v','108','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-threads','2','-movflags','+faststart',str(clean)],check=True)
 mp=O/f'current-{kind}-map.json';write(mp,dict(fps=24,frames=mapping,late_reuse_controls=bind(D/'CACHE_CONTROLS.json')));md.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str((O/f'current-{kind}-numbered.mp4').relative_to(R)),clip_id='Nihang rein phase',revision='409',status='PROGRESS - AV PENDING')
 for j in range(3):
  fs=frames[j*12:j*12+12];tw,th=(216,216) if kind=='R' else (162,288);sheet=Image.new('RGB',(tw*4,(th+22)*3),'#222');dr=ImageDraw.Draw(sheet)
  for k,f in enumerate(fs):
   a=Image.open(R/idx[f]['image']['path']).convert('RGB');a.thumbnail((tw,th));x,y=(k%4)*tw,(k//4)*(th+22);sheet.paste(a,(x,y+22));dr.text((x+4,y+4),str(f)+(' reused' if idx[f]['reused_from408'] else ''),fill='white')
  sheet.save(O/f'{kind}-sheet{j}.jpg',quality=92)
write(O/'source-index.json',{k:{str(f):v for f,v in vv.items()} for k,vv in indices.items()});write(O/'duplicate-controls.json',dict(duplicates=dups,scope='Retain raw controls; canonical first current303used. No strict whole-profile replay qualification.'))
# Clear before/after starting view; view follows arm, so do not claim same camera.
a=Image.open(R/old['R']['296']['image']['path']).convert('RGB');b=Image.open(R/indices['R'][296]['image']['path']).convert('RGB');im=Image.new('RGB',(864,460),'#222');im.paste(a,(0,28));im.paste(b,(432,28));dr=ImageDraw.Draw(im);dr.text((8,6),'Previous408 - start296',font=font,fill='white');dr.text((440,6),'Revised409 - start296',font=font,fill='white');im.save(O/'starting-before-after.jpg',quality=94)
print('Current clips assembled; source/native/cached ownership explicit. Human motion judgment pending.')
