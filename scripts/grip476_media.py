"""Assemble only returned frames; frame maps, source-paired normal speed and456gutters."""
import json,subprocess,os,sys
from pathlib import Path
from movie_factory import production_knowledge as pk,review_metadata456 as md
R=Path.cwd();O=R/'results/grip476-moving/media/final';O.mkdir(parents=True,exist_ok=True);F='/opt/homebrew/bin/ffmpeg';P='/opt/homebrew/bin/ffprobe';bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));write=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n');run=lambda a:subprocess.run([F,'-v','error','-n',*map(str,a)],check=True)
frames=list(range(276,392));maps={}
for kind,label,view in [('film','Film','leader_fullrear455'),('close','Close','spear477_review_LB')]:
 if kind=='close' and '--film-only' in sys.argv:continue
 n=json.loads((R/f'results/grip476-moving/RENDER_{label}.json').read_text())['cycle']
 rows=[];seq=O/(kind+'-frames');seq.mkdir(exist_ok=True)
 for i in range(8):
  d=R/f'.runtime/factory-native/grip476-c{n}-{kind}{i:02d}';manifest=d/'frames.json'
  for x in json.loads(manifest.read_text()):
   image=d/x['file'];assert pk.file_hash(image)==x['sha256'] and x['view']==view;rows.append(dict(**x,path=str(image.relative_to(R)),frame_manifest=bind(manifest),native=bind(R/f'.runtime/factory-native/grip476-c{n}-sourceRender/scene.blend')))
 rows.sort(key=lambda r:r['frame']);assert [r['frame'] for r in rows]==frames
 for i,x in enumerate(rows):
  x.update(index=i,source_id=x['native']['path']);dest=seq/f'{i:04d}.png';source=R/x['path']
  if not dest.exists():dest.symlink_to(source)
  else:assert dest.resolve()==source.resolve()
 m=dict(fps=24,frames=rows,scope='Actual contiguous native frames, no interpolation or retiming.');mp=O/(kind+'-map.json');write(mp,m);maps[kind]=m
 clean=O/(kind+'-clean.mp4')
 if not clean.exists():
  args=['-framerate','24','-i',seq/'%04d.png']
  if kind=='film':args+=['-ss','1','-i',R/'results/nihang455-spear-arm/final/rearing-current-hands-arm455.mp4','-map','0:v:0','-map','1:a:0','-c:a','copy']
  args+=['-frames:v',str(len(frames)),'-t',str(len(frames)/24),'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',clean];run(args)
 out=O/(kind+'-numbered.mp4')
 if not out.exists():md.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str(out.relative_to(R)),clip_id='Nihang film' if kind=='film' else 'Spear grip close',revision='c430',status='AV PENDING')
if '--film-only' in sys.argv:
 print('Current film assembled; close/reference pair still pending.');raise SystemExit(0)
# Original supplied reference at native30fps; compare the same elapsed time, not the same frame count.
ref=R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov';assert pk.file_hash(ref)=='78d0d691e8712c02931876cf0bc405e4869de357f337f531708be7a7da4898e2';rclean=O/'reference-clean.mp4';rm=O/'reference-map.json';rframes=list(range(450,595));write(rm,dict(fps=30,frames=[dict(index=i,frame=f,source_id=str(ref.relative_to(R))) for i,f in enumerate(rframes)],reference_source=bind(ref),scope='Original active-video crop[0,330,576,340], no native-speed timing change; captions excluded from mechanics-only comparison.'))
if not rclean.exists():run(['-i',ref,'-vf','trim=start_frame=450:end_frame=595,setpts=PTS-STARTPTS,crop=576:340:0:330','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',rclean])
rout=O/'reference-numbered.mp4'
if not rout.exists():md.annotate(R,str(rclean.relative_to(R)),str(rm.relative_to(R)),str(rout.relative_to(R)),clip_id='Original reference',revision='450-594',status='30FPS')
pair=O/'reference-film-clean.mp4';pairmap=O/'reference-film-map.json';pairrows=[dict(index=i,frame=f,source_id=maps['film']['frames'][i]['native']['path'],reference_frame=450+(i*30)//24,reference_fps=30) for i,f in enumerate(frames)];write(pairmap,dict(fps=24,frames=pairrows,reference_source=bind(ref),timing='Both normal elapsed speed; reference30fpsresampled to24without interpolation for simultaneous display. Individual native30fpsreference also retained.',crop=[0,330,576,340]))
if not pair.exists():
 filt="[0:v]fps=24,scale=432:254,pad=432:768:0:257:black[l];[1:v][l]hstack=inputs=2,drawtext=fontfile=/System/Library/Fonts/SFNSMono.ttf:fontsize=18:fontcolor=white:x=8:y=8:text='Current - source frame in gutter',drawtext=fontfile=/System/Library/Fonts/SFNSMono.ttf:fontsize=18:fontcolor=white:x=440:y=8:text='Original - same elapsed speed',drawtext=fontfile=/System/Library/Fonts/SFNSMono.ttf:fontsize=16:fontcolor=white:x=440:y=35:text='Ref %{eif\\:450+floor(n*30/24)\\:d\\:04}'[v]"
 run(['-i',rclean,'-i',O/'film-clean.mp4','-filter_complex',filt,'-map','[v]','-map','1:a:0','-c:a','copy','-frames:v',len(frames),'-r','24','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',pair])
pout=O/'reference-film-numbered.mp4'
if not pout.exists():md.annotate(R,str(pair.relative_to(R)),str(pairmap.relative_to(R)),str(pout.relative_to(R)),clip_id='Current left / Reference right',revision='c430',status='AV PENDING')
write(O/'media-provenance.json',dict(film=bind(O/'film-numbered.mp4'),close=bind(O/'close-numbered.mp4'),reference=bind(rout),paired=bind(pout),audio_source=bind(R/'results/nihang455-spear-arm/final/rearing-current-hands-arm455.mp4'),audio_source_frame_map=bind(R/'results/nihang455-spear-arm/final/native-frame-index455.json'),audio_cut_start_seconds=1,audio_scope='Existing455mix, copied AACpackets starting at one second for source276. No new scoring/mixing/listening approval.',reference_source=bind(ref),motion='Director AVpending; encoded frames and maps do not prove naturalness.'))
print('Media assembled; labels/frames still need actual visual checks.')
