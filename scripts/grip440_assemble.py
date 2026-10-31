"""Assemble actual native frames; decoding/transport checks, no AV judgment."""
import json,shutil,subprocess
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang440-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==365
B=Bridge(C);runs=B.runs(s);assert all(runs[f'preview440_{i}']['status']=='RETURNED' for i in range(5))
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))
staging=D/'preview_frames';staging.mkdir(exist_ok=True);rows=[];images=[];duplicates=[]
for i in range(5):
 run=runs[f'preview440_{i}'];folder=R/Path(run['artifacts']['frame']['path']).parent;duplicates.append(np.asarray(Image.open(folder/'frame.png').convert('RGB'),dtype=np.int16))
for f in range(294,368):
 i=(f-294)//15;run=runs[f'preview440_{i}'];key=f'frame_{f}';source=R/run['artifacts'][key]['path'];assert pk.file_hash(source)==run['artifacts'][key]['sha256']
 im=Image.open(source).convert('RGB');assert im.size==(320,320);images.append(im.copy());out=staging/f'{f-294:04d}.png';shutil.copy2(source,out);rows.append(dict(frame=f,source=run['artifacts'][key],staged=bind(out),run=run['id']))
for group in range(5):
 members=list(range(group*15,min(group*15+15,len(images))));sheet=Image.new('RGB',(880,976),(20,24,29));draw=ImageDraw.Draw(sheet)
 for j,index in enumerate(members):
  x=j%4*220;y=j//4*244;crop=images[index].crop((70,75,260,255)).resize((220,220));sheet.paste(crop,(x,y+24));draw.text((x+8,y+6),str(index+294),fill='white')
 sheet.save(D/f'preview-contact-sheet-{group}.jpg',quality=94)
comparison=[dict(batch=i,max_rgb_difference=int(np.abs(x-duplicates[0]).max()),mean_rgb_difference=float(np.abs(x-duplicates[0]).mean()),changed_rgb_values=int(np.count_nonzero(x-duplicates[0]))) for i,x in enumerate(duplicates)]
clip=D/'grip-24fps.mp4'
subprocess.run(['/opt/homebrew/bin/ffmpeg','-v','error','-n','-framerate','24','-i',str(staging/'%04d.png'),'-frames:v','74','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','-an',str(clip)],check=True)
probe=json.loads(subprocess.check_output(['/opt/homebrew/bin/ffprobe','-v','error','-count_frames','-show_streams','-show_format','-of','json',str(clip)]));stream=probe['streams'][0]
assert stream['codec_name']=='h264' and stream['pix_fmt']=='yuv420p' and stream['r_frame_rate']=='24/1' and int(stream['nb_read_frames'])==74
assert len(probe['streams'])==1 and abs(float(probe['format']['duration'])-74/24)<.002
subprocess.run(['/opt/homebrew/bin/ffmpeg','-v','error','-i',str(clip),'-f','null','-'],check=True)
manifest=dict(status='TECHNICAL_ASSEMBLY_PASS_NOT_AV_ACCEPTANCE',candidate=bind(clip),native_source=runs['preview_source440']['artifacts']['native'],fps=24,frame_count=74,native_range=[294,367],duration_seconds=74/24,audio=False,retimed=False,interpolated=False,frames=rows,duplicate333_pixel_comparison=comparison,fps_authority=bind(R/'results/shot425/timeline.json'),limits='Grip-only diagnostic camera,320square4samples; not a new production camera/profile or completed leader. Actual full-speed Director AV judgment pending. Known elbow/right hand/leader appearance remain outside scope.')
(D/'PREVIEW_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n');(D/'FFPROBE.json').write_text(json.dumps(probe,indent=2)+'\n')
print(json.dumps({k:manifest[k] for k in ['status','candidate','fps','frame_count','duration_seconds','duplicate333_pixel_comparison']},indent=2))
