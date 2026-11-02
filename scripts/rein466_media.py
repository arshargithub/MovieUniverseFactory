"""Exact current phase media, no native edits, interpolation or art qualification."""
import json,subprocess,shutil,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from movie_factory import production_knowledge as pk,review_metadata456 as md
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/arms466-rein-response';N=int(sys.argv[1]) if len(sys.argv)>1 else 408;O=D/f'c{N}-media';O.mkdir(exist_ok=True)
C=Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');assert s['cycle']==N
runs=Bridge(C).runs(s);bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
font=ImageFont.truetype('/System/Library/Fonts/SFNSMono.ttf',16)
frames=list(range(296,332));indices={};repeats=[]
for kind in ['R','Film']:
 idx={}
 for j in range(3):
  run=runs[f'full{kind}{j}'];assert run['status']=='RETURNED'
  mb=run['artifacts']['frames'];m=json.loads((R/mb['path']).read_text())
  for row in m:
   f=row['frame'];p=R/mb['path'];im=p.parent/row['file'];assert pk.file_hash(im)==row['sha256']
   item=dict(frame=f,image=bind(im),native=runs['response466']['artifacts']['native'],frame_manifest=mb,view=row['view'],camera_matrix=row['camera_matrix'])
   if f in idx:
    a=np.array(Image.open(R/idx[f]['image']['path']).convert('RGB')).astype(int);b=np.array(Image.open(im).convert('RGB')).astype(int);delta=np.abs(a-b);camera=float(np.abs(np.array(idx[f]['camera_matrix'])-np.array(item['camera_matrix'])).max());assert camera==0
    repeats.append(dict(view=kind,frame=f,first=idx[f]['image'],repeat=item['image'],max_rgb=int(delta.max()),different_pixels=int((delta>0).any(axis=2).sum()),mean_absolute_rgb=float(delta.mean()),camera_delta=camera))
    continue  # Canonical first rendered303; never replace with another run.
   idx[f]=item
 assert set(frames)<=set(idx)
 indices[kind]=idx
(O/'repeat-controls.json').write_text(json.dumps(dict(repeats=repeats,strict_pixel_replay='NOT_QUALIFIED',observation='Rdecoded303controls are identical;Film303has sparse low-sample differences. Source/camera unchanged. Exact release replay is not claimed or waived; raw controls retained.'),indent=2)+'\n')
old=json.loads((R/'results/workflow463-outcome-review/final/native-frame-index463.json').read_text())['frames'];old={x['frame']:x for x in old}
for typ in ['comparison','revealing']:
 out=O/typ;out.mkdir(exist_ok=True);mapping=[]
 for loop in range(3):
  for f in frames:
   n=len(mapping)
   if typ=='comparison':
    a=R/old[f]['path'];assert pk.file_hash(a)==old[f]['sha256'];b=R/indices['Film'][f]['image']['path']
    ai,bi=Image.open(a).convert('RGB'),Image.open(b).convert('RGB');assert ai.size==bi.size
    w,h=ai.size;im=Image.new('RGB',(w*2,h+32),'#171717');im.paste(ai,(0,32));im.paste(bi,(w,32));dr=ImageDraw.Draw(im);dr.text((8,8),'Rejected404 - spear unchanged',font=font,fill='white');dr.text((w+8,8),f'{N} - rein phase only',font=font,fill='white')
    owners=[old[f]['native'],indices['Film'][f]['native']]
   else:
    a=R/indices['R'][f]['image']['path'];ai=Image.open(a).convert('RGB');w,h=ai.size;im=Image.new('RGB',(w,h+32),'#171717');im.paste(ai,(0,32));ImageDraw.Draw(im).text((8,8),f'{N} - rein arm - 3 real-speed loops',font=font,fill='white');owners=[indices['R'][f]['native']]
   p=out/f'{n:04d}.png';im.save(p);mapping.append(dict(index=n,frame=f,source_id='rein466-phase296-331',owners=owners,loop=loop))
 p=O/(typ+'-clean.mp4');subprocess.run(['ffmpeg','-v','error','-n','-framerate','24','-i',str(out/'%04d.png'),'-frames:v','108','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(p)],check=True)
 mp=O/(typ+'-map.json');mp.write_text(json.dumps(dict(fps=24,frames=mapping),indent=2)+'\n')
 md.annotate(R,str(p.relative_to(R)),str(mp.relative_to(R)),str((O/(typ+'-numbered.mp4')).relative_to(R)),clip_id='Nihang rein phase',revision=str(N),status='PROGRESS - AV PENDING')
(O/'source-index.json').write_text(json.dumps({k:{str(f):v for f,v in idx.items()} for k,idx in indices.items()},indent=2)+'\n')
# Every actual frame is retained in readable chronological sheets for image review.
for kind in ['R','Film']:
 for block in range(3):
  fs=frames[block*12:block*12+12];tw,th=(216,216) if kind=='R' else (162,288)
  sheet=Image.new('RGB',(tw*4,(th+24)*3),'#222222');dr=ImageDraw.Draw(sheet)
  for j,f in enumerate(fs):
   im=Image.open(R/indices[kind][f]['image']['path']).convert('RGB');im.thumbnail((tw,th));x,y=(j%4)*tw,(j//4)*(th+24);sheet.paste(im,(x,y+24));dr.text((x+5,y+3),str(f),font=font,fill='white')
  sheet.save(O/f'{kind}-allframes-{block}.jpg',quality=92)
print(str(O))
