"""Numbered original-speed opening cut, all pixels bound to current native."""
import json,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from movie_factory import production_knowledge as pk,review_metadata456 as md
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/spear471-side-drop';O=D/'media';O.mkdir(exist_ok=True);C=Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');runs=Bridge(C).runs(s)
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
native=runs['drop471']['artifacts']['native'];index={};controls={}
for name,run in runs.items():
 if run['status']!='RETURNED' or 'frames' not in run.get('artifacts',{}):continue
 mb=run['artifacts']['frames'];p=R/mb['path']
 for row in json.loads(p.read_text()):
  im=p.parent/row['file'];assert pk.file_hash(im)==row['sha256'];item=dict(frame=row['frame'],image=bind(im),native=native,frame_manifest=mb,view=row['view'],camera_matrix=row['camera_matrix'])
  if row['view']=='leader_fullrear455':index.setdefault(row['frame'],item)
  controls.setdefault(row['view'],{})[row['frame']]=item
for view,ix in controls.items():
 fs=sorted(ix);tw,th=(162,288) if view=='leader_fullrear455' else (216,216);cols=4;rows=(len(fs)+cols-1)//cols;im=Image.new('RGB',(tw*cols,(th+24)*rows),'#222');dr=ImageDraw.Draw(im)
 for i,f in enumerate(fs):
  a=Image.open(R/ix[f]['image']['path']).convert('RGB');a.thumbnail((tw,th));x,y=(i%cols)*tw,(i//cols)*(th+24);im.paste(a,(x,y+24));dr.text((x+4,y+5),str(f),fill='white')
 im.save(O/(view+'-full-sheet.jpg'),quality=92)
write(O/'source-index.json',dict(Film={str(f):v for f,v in index.items()},controls={v:{str(f):a for f,a in x.items()} for v,x in controls.items()}))
if set(index)!=set(range(275,325)):print('Control sheets only; dense50frames not yet complete.');raise SystemExit(0)
folder=O/'current';folder.mkdir(exist_ok=True);mapping=[];font=ImageFont.truetype('/System/Library/Fonts/SFNSMono.ttf',14)
for loop in range(3):
 for f in range(275,325):
  i=len(mapping);a=Image.open(R/index[f]['image']['path']).convert('RGB').resize((320,568),Image.Resampling.LANCZOS);w,h=a.size;im=Image.new('RGB',(w,h+28),'#171717');im.paste(a,(0,28));ImageDraw.Draw(im).text((6,6),f'{s["cycle"]} | 24fps | 3 loops',font=font,fill='white');im.save(folder/f'{i:04d}.png');mapping.append(dict(index=i,frame=f,source_id=native['path'],native=native))
clean=O/'current-clean.mp4';subprocess.run(['ffmpeg','-v','error','-n','-framerate','24','-i',str(folder/'%04d.png'),'-frames:v','150','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-threads','2','-movflags','+faststart',str(clean)],check=True)
mp=O/'current-map.json';write(mp,dict(fps=24,frames=mapping));md.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str((O/'current-numbered.mp4').relative_to(R)),clip_id='Spear opening',revision=str(s['cycle']),status='PHASE REVIEW')
for stem,indices in [('current',[0,75,149]),('reference-opening',[0,84,167])]:
 for i in indices:
  subprocess.run(['ffmpeg','-v','error','-i',str(O/(stem+'-numbered.mp4')),'-vf',f'select=eq(n\\,{i})','-frames:v','1','-y',str(O/f'{stem}-encoded{i}.png')],check=True)
print('50native film frames, exact24fps. Original reference30fps, declared crop. No retiming or AV qualification.')

view='leader_left_chain434';ix=controls[view];assert set(ix)==set(range(275,325))
folder=O/'side';folder.mkdir(exist_ok=True);mapping=[]
for loop in range(3):
 for f in range(275,325):
  i=len(mapping);a=Image.open(R/ix[f]['image']['path']).convert('RGB').resize((256,256),Image.Resampling.LANCZOS);im=Image.new('RGB',(a.width,a.height+28),'#171717');im.paste(a,(0,28));ImageDraw.Draw(im).text((5,6),f'{s["cycle"]} | 24fps | 3 loops',font=font,fill='white');im.save(folder/f'{i:04d}.png');mapping.append(dict(index=i,frame=f,source_id=native['path'],native=native))
clean=O/'side-clean.mp4';subprocess.run(['ffmpeg','-v','error','-n','-framerate','24','-i',str(folder/'%04d.png'),'-frames:v','150','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-threads','2','-movflags','+faststart',str(clean)],check=True)
mp=O/'side-map.json';write(mp,dict(fps=24,frames=mapping));md.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str((O/'side-numbered.mp4').relative_to(R)),clip_id='Spear side',revision=str(s['cycle']),status='PHASE REVIEW')
