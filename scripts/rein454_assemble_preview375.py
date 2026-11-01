"""Assemble actual74native frames and contact sheets, without retiming."""
import json,shutil,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume/repair375';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==375;B=Bridge(C);runs=B.runs(s);index=[];F=D/'frames';F.mkdir(exist_ok=True)
controls=[]
for f in range(294,368):
 matches=[r for key,r in runs.items() if (key.startswith('preview375_') or key=='probe375') and r['status']=='RETURNED' and 'frame_'+str(f) in r['artifacts']];assert matches,f
 r=next((x for x in matches if x['step']=='probe375'),matches[0]);b=r['artifacts']['frame_'+str(f)];assert pk.file_hash(R/b['path'])==b['sha256'];im=Image.open(R/b['path']);assert im.size==(320,320);p=F/f'frame-{f-294:04d}.png';shutil.copyfile(R/b['path'],p);index.append(dict(frame=f,run=r['id'],source=b,assembled=dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))))
 if len(matches)>1:
  import numpy as np
  base=np.asarray(im.convert('RGB'),dtype='int16')
  for other in matches:
   if other['id']==r['id']:continue
   q=other['artifacts']['frame_'+str(f)];err=abs(base-np.asarray(Image.open(R/q['path']).convert('RGB'),dtype='int16'));controls.append(dict(frame=f,first=b,other=q,max_rgb=int(err.max()),mean_rgb=float(err.mean()),scope='Observed duplicate control, not general replay qualification.'))
(D/'duplicate-controls454.json').write_text(json.dumps(controls,indent=2)+'\n')
(D/'native-frame-index454.json').write_text(json.dumps(dict(fps=24,native_frames=74,first=294,last=367,no_interpolation=True,no_speed_change=True,frames=index),indent=2)+'\n')
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',14);sheets=[]
for n,start in enumerate(range(0,74,20)):
 out=Image.new('RGB',(1080,944),(22,22,24));draw=ImageDraw.Draw(out)
 for j,row in enumerate(index[start:start+20]):
  im=Image.open(R/row['source']['path']).convert('RGB').resize((216,216));x=(j%5)*216;y=(j//5)*236;out.paste(im,(x,y+20));draw.text((x+6,y+2),str(row['frame']),font=font,fill='white')
 p=D/f'contact-sheet{n+1:02d}.jpg';out.save(p,quality=93);sheets.append(dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p),frames=[x['frame'] for x in index[start:start+20]]))
(D/'contact-sheets454.json').write_text(json.dumps(sheets,indent=2)+'\n')
clip=D/'contact-motion454.mp4';cmd=['ffmpeg','-hide_banner','-loglevel','error','-y','-framerate','24','-i',str(F/'frame-%04d.png'),'-frames:v','74','-an','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',str(clip)];subprocess.run(cmd,check=True)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_entries','stream=codec_type,width,height,avg_frame_rate,nb_read_frames,pix_fmt:format=duration','-of','json',str(clip)],text=True));v=next(x for x in probe['streams'] if x['codec_type']=='video');assert v['nb_read_frames']=='74' and v['avg_frame_rate']=='24/1' and v['pix_fmt']=='yuv420p';assert abs(float(probe['format']['duration'])-74/24)<.01
subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-i',str(clip),'-f','null','-'],check=True)
(D/'encoding454.json').write_text(json.dumps(dict(candidate=dict(path=str(clip.relative_to(R)),sha256=pk.file_hash(clip)),probe=probe,full_decode='PASS',scope='Silent contact-motion review preview, not final film camera, full sequence or release master.'),indent=2)+'\n');print('74actual native frames, four chronological contact sheets, decoded24fpscontact preview assembled.')
