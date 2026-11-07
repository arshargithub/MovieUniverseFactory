"""Compose only actual frozen frames; retain native timing and explicit review holds."""
import json,subprocess,shutil
from pathlib import Path
from fractions import Fraction
from PIL import Image,ImageDraw,ImageFont
from movie_factory import production_knowledge as p,review_metadata456 as meta
R=Path.cwd();D=R/'.runtime/art-direction/drop524-review';D.mkdir(parents=True,exist_ok=True);case=R/'results/drop523-initial-side';bind=lambda x:dict(path=str(x.relative_to(R)),sha256=p.file_hash(x));font=ImageFont.truetype('/System/Library/Fonts/SFNSMono.ttf',21)
def gather(names):
 out={};man=[]
 for name in names:
  base=R/f'.runtime/factory-native/drop524-c588-{name}';rows=json.loads((base/'frames.json').read_text());man.append(bind(base/'frames.json'))
  for row in rows:
   path=base/row['file'];assert p.file_hash(path)==row['sha256'] and row['source_clock']['rate']=='24' and row['engine']=='BLENDER_EEVEE';assert row['actual_ground524']['clearance']>=-.003
   assert row['frame'] not in out;out[row['frame']]=path
 assert sorted(out)==list(range(276,301));return out,man
full,fman=gather(['fullA','fullB']);rev,rman=gather(['reverseA','reverseB']);native=bind(R/'.runtime/factory-native/drop524-c588-saveWindow/scene.blend');ref=R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov';F=D/'native-pair';F.mkdir(exist_ok=True);C=D/'reference-pair';C.mkdir(exist_ok=True);RF=D/'reference-frames';RF.mkdir(exist_ok=True)
# Extract actual30fps reference438..468inclusive. This includes next-hoist onset at end.
subprocess.run([shutil.which('ffmpeg'),'-v','error','-n','-i',str(ref),'-vf','select=between(n\\,438\\,468),setpts=PTS-STARTPTS','-fps_mode','passthrough','-start_number','438',str(RF/'ref-%04d.png')],check=True)
for n in range(276,301):
 a=Image.open(full[n]).convert('RGB');b=Image.open(rev[n]).convert('RGB');assert a.size==b.size==(640,640)
 c=Image.new('RGB',(1280,684),(14,18,24));c.paste(a,(0,44));c.paste(b,(640,44));d=ImageDraw.Draw(c);d.text((12,9),'Fixed film view',font=font,fill='white');d.text((652,9),'Whole-arm reverse',font=font,fill='white');c.save(F/f'frame-{n:04d}.png')
 rf=438+round((n-276)*30/24);image=Image.open(RF/f'ref-{rf:04d}.png').convert('RGB');assert image.size==(576,1024)
 detail=image.crop((0,335,576,650)).resize((640,350),Image.Resampling.LANCZOS)
 c=Image.new('RGB',(1280,684),(14,18,24));c.paste(detail,(0,130));c.paste(b,(640,44));d=ImageDraw.Draw(c)
 d.text((12,9),f'Reference detail | src {rf} | 30fps',font=font,fill='white');d.text((652,9),f'New initial drop | src {n} | 24fps',font=font,fill='white');d.text((12,500),'Motion authority / original speed',font=font,fill='white');d.text((12,530),'Next hoist begins near ref468',font=font,fill='white');d.text((12,560),'Detail crop; original retained',font=font,fill=(190,190,190));c.save(C/f'frame-{n:04d}.png')
hold=24;order=[276]*hold+list(range(276,301))+[300]*hold
receipts={}
for ident,folder in [('drop-context',F),('drop-reference',C)]:
 clean=D/(ident+'-clean.mp4');subprocess.run([shutil.which('ffmpeg'),'-v','error','-n','-framerate','24','-start_number','276','-i',str(folder/'frame-%04d.png'),'-vf','tpad=start=24:stop=24:start_mode=clone:stop_mode=clone','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',str(clean)],check=True)
 mapping=dict(fps='24',scope='25actual native24fpsframes with1second labelled endpoint review holds; no slow motion, no hoist or full leader qualification.',frames=[dict(index=i,frame=n,source_id=native['path'],review_hold=i<24 or i>=49,views=dict(full=bind(full[n]),reverse=bind(rev[n])),reference_frame=438+round((n-276)*30/24),reference_source=bind(ref)) for i,n in enumerate(order)])
 mp=D/(ident+'-map.json');mp.write_text(json.dumps(mapping,indent=2)+'\n');out=D/(ident+'.mp4');receipts[ident]=meta.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str(out.relative_to(R)),clip_id='Initial side drop',revision='c587-proof588',status='DIRECTOR PHASE REVIEW')
# Create an uncluttered3pose strip from actual reverse frames, source IDs explicit.
strip=Image.new('RGB',(1280,460),(14,18,24));d=ImageDraw.Draw(strip)
for i,n in enumerate([276,288,300]):
 im=Image.open(rev[n]).convert('RGB').resize((420,420));strip.paste(im,(i*426,40));d.text((i*426+8,7),f'Native {n} / 24fps',font=font,fill='white')
strip.save(D/'drop-progress.png')
report=dict(candidate={k:v['candidate'] for k,v in receipts.items()},metadata={k:bind(D/(k+'.metadata.json')) for k in receipts},native=native,construction=bind(R/'.runtime/factory-native/drop524-c587-dropCompact/drop524-trial.json'),frame_range=[276,300],native_fps=24,endpoint_review_holds_seconds=1,full_manifests=fman,reverse_manifests=rman,reference=bind(ref),reference_frames=[438,468],reference_fps=30,reference_sampling='Native24fps chooses nearest original30fpsreferenceframe by elapsed time; detail crop only, no temporal warp. Reference next-hoist onset is context, not new scope.',artistic_acceptance=False,full_speed_av='AWAITING_DIRECTOR_AV',excluded=['hoist','flag simulation','whole leader','other arm performance','full sequence integration'],no_new_native_render_in_composition=True)
(case/'MEDIA_PROVENANCE588.json').write_text(json.dumps(report,indent=2)+'\n');print({k:v['candidate']['path'] for k,v in receipts.items()})
