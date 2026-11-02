"""Original reference playback at source rate, with explicit crop/frame clocks."""
import json,subprocess
from pathlib import Path
from movie_factory import production_knowledge as pk,review_metadata456 as md
R=Path.cwd();D=R/'results/spear469-opening-fix';O=D/'media';O.mkdir(exist_ok=True)
src=R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov';assert pk.file_hash(src)=='78d0d691e8712c02931876cf0bc405e4869de357f337f531708be7a7da4898e2'
probe=md.probe(src);v=next(x for x in probe['streams'] if x['codec_type']=='video');assert v['r_frame_rate']=='30/1'
clip=O/'reference-opening-once.mp4';subprocess.run(['ffmpeg','-v','error','-n','-i',str(src),'-vf','select=between(n\\,450\\,495),crop=400:312:100:336,setpts=N/(30*TB)','-an','-r','30','-frames:v','46','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-threads','2','-map_metadata','-1',str(clip)],check=True)
loop=O/'reference-opening-clean.mp4';subprocess.run(['ffmpeg','-v','error','-n','-stream_loop','2','-i',str(clip),'-an','-frames:v','138','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-threads','2','-movflags','+faststart',str(loop)],check=True)
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));source_binding=bind(src);mp=O/'reference-opening-map.json';mp.write_text(json.dumps(dict(fps=30,source=bind(src),crop_pixels=[100,336,400,312],role='Original spear carry/plant mechanics; no caption/story/style adoption or time warping.',frames=[dict(index=i,frame=450+i%46,source_id='original-reference-b',reference_source=source_binding) for i in range(138)]),indent=2)+'\n');md.annotate(R,str(loop.relative_to(R)),str(mp.relative_to(R)),str((O/'reference-opening-numbered.mp4').relative_to(R)),clip_id='Nihang ref',revision='b',status='REF 30fps crop')
print('Reference450..495at30fps, three exact-speed loops; no interpolation or retiming.')
