"""Reuse unaffected422 frames/audio; insert only admitted camera424 renders."""
from pathlib import Path
import json,hashlib,subprocess,time
from movie_factory.production_workflow import Controller
from movie_factory.native_admission import Bridge
R=Path.cwd();O=R/'.runtime/art-direction/sikh424-continuity';D=R/'results/shot424';O.mkdir(exist_ok=True);F=O/'frames';F.mkdir(exist_ok=True);FF='/opt/homebrew/bin/ffmpeg';FP='/opt/homebrew/bin/ffprobe';jobs=[]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p):return dict(path=str(Path(p).relative_to(R)),sha256=sha(p))
def save(n,v):(D/n).write_text(json.dumps(v,indent=2)+'\n')
def call(args):
 t=time.monotonic();epoch=time.time();p=subprocess.run([FF,'-y','-v','error',*args],capture_output=True,text=True);jobs.append(dict(args=args,start_epoch=epoch,end_epoch=time.time(),seconds=time.monotonic()-t,exit=p.returncode));save('encode-jobs.json',jobs)
 if p.returncode:raise RuntimeError(p.stderr[-4000:])
c=Controller(R,'.runtime/factory-entry.sqlite3');s=c.state('sikh335-supporting-appearance');br=Bridge(c);runs=br.runs(s);new={};duplicates=[]
for name,run in runs.items():
 if '-finish-' not in name:continue
 assert run['status']=='RETURNED',(name,run.get('error'))
 br.qualified(run)
 profile=name.split('-')[0];bounds={'approach':(84,108),'bridge':(276,293),'leader':(294,367)}[profile]
 for row in json.loads((R/run['artifacts']['frames']['path']).read_text()):
  frame=row['frame'];p=R/run['artifacts']['frames']['path'];p=p.parent/row['file'];assert sha(p)==row['sha256']
  if frame not in range(bounds[0],bounds[1]+1):continue
  if frame in new:duplicates.append(dict(frame=frame,identical=sha(p)==sha(new[frame])))
  else:new[frame]=p
required=set(range(84,109))|set(range(276,368));assert set(new)==required,(sorted(required-set(new)))
old=json.loads((R/'results/horse422/timeline.json').read_text())['frames'];timeline=[]
for f in range(1,708):
 p=new.get(f,R/'.runtime/art-direction/sikh422-context/frames'/f'{f:04d}.png');assert p.exists();
 if f not in new:assert sha(p)==old[f-1]['source']['sha256'],('UNEXPECTED_OLD_SOURCE_CHANGE',f)
 dest=F/f'{f:04d}.png'
 if dest.is_symlink():assert dest.resolve()==p.resolve()
 else:dest.symlink_to(p.resolve())
 timeline.append(dict(output_frame=f,source=bind(p),new_camera=f in new))
save('timeline.json',dict(fps=24,count=707,new_camera_frames=len(required),frames=timeline,duplicate_controls=duplicates,accepted_action_frames_unchanged=True,unchanged_audio=True))
label="drawtext=fontfile=/System/Library/Fonts/Supplemental/Arial.ttf:text='CAMERA REVIEW | RIDER PROXY | TAIL PENDING':fontsize=21:fontcolor=white@0.85:box=1:boxcolor=black@0.4:x=18:y=h-40"
pic=O/'sikh-picture.mp4';sikh=O/'sikh-continuity-with-music.mp4';full=O/'pashtun-sikh-continuity-with-music.mp4'
call(['-threads','2','-framerate','24','-start_number','1','-i',str(F/'%04d.png'),'-frames:v','707','-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,setsar=1,'+label,'-an','-c:v','libx264','-threads','2','-preset','fast','-crf','18','-pix_fmt','yuv420p','-level:v','5.0','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-movflags','+faststart',str(pic)])
sa=R/'.runtime/art-direction/sikh422-context/sikh-context.wav';fa=R/'.runtime/art-direction/sikh422-context/combined-context.wav';call(['-i',str(pic),'-i',str(sa),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',str(sikh)])
pp=R/'.runtime/art-direction/sikh422-context/pashtun-picture-copy.mp4';assert pp.exists();li=O/'join.ffconcat';li.write_text("ffconcat version 1.0\nfile '"+str(pp)+"'\nfile '"+str(pic)+"'\n")
call(['-f','concat','-safe','0','-i',str(li),'-i',str(fa),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',str(full)])
media={}
for p,n in [(sikh,707),(full,1187)]:
 q=json.loads(subprocess.check_output([FP,'-v','error','-count_frames','-show_entries','stream=codec_name,codec_type,width,height,avg_frame_rate,nb_read_frames,pix_fmt,start_time,color_space,color_transfer,color_primaries','-show_entries','format=duration','-of','json',str(p)]));v=next(x for x in q['streams'] if x['codec_type']=='video');assert int(v['nb_read_frames'])==n;assert v['start_time']=='0.000000';call(['-xerror','-i',str(p),'-f','null','-']);media[p.name]=dict(binding=bind(p),profile=q,full_decode='PASS')
save('outputs.json',dict(media=media,new_camera_frames=117,no_pashtun_render=True,unaffected_sikh_frames_reused=590,audio_sources=[bind(sa),bind(fa)],limitations='Camera-continuity review only; protagonist proxy, leader/crowd finish and tail remain separate. Direct AV pending Director.'))
print(json.dumps(media,indent=2))
