"""Frame-labeled current film and original-clock reference; no art verdict."""
import json,shutil,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
from movie_factory import production_knowledge as p,review_metadata456 as metadata
R=Path.cwd();D=R/'results/hoist530';O=D/'media638';O.mkdir(exist_ok=True)
bind=lambda q:dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',13)
ffmpeg=shutil.which('ffmpeg')
def read(prefix,count,cycle=638):
 rows={}
 for i in range(count):
  folder=R/f'.runtime/factory-native/hoist530-c{cycle}-{prefix}{i}'
  for x in json.loads((folder/'frames.json').read_text()):
   q=folder/x['file'];assert x['frame'] not in rows and p.file_hash(q)==x['sha256']
   with Image.open(q) as im:im.verify()
   rows[x['frame']]=q
 assert sorted(rows)==list(range(276,377))
 return rows
rows=read('film',7);arm=read('dense',7,634)
reference=R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov';refdir=O/'reference';refdir.mkdir(exist_ok=True)
if len(list(refdir.glob('ref-*.png')))!=127:
 subprocess.run([ffmpeg,'-v','error','-n','-i',str(reference),'-vf','select=between(n\\,438\\,564)','-fps_mode','vfr','-start_number','438',str(refdir/'ref-%04d.png')],check=True)
native=R/'.runtime/factory-native/hoist530-c637-flag/scene.blend';alias=R/'.runtime/factory-native/hoist530-c638-ownersAfter/scene.blend';outputs={}
for kind in ['pair','portrait','arm']:
 folder=O/kind;folder.mkdir(exist_ok=True);records=[]
 for i,(f,q) in enumerate(sorted((arm if kind=='arm' else rows).items())):
  owner=R/'.runtime/factory-native/hoist530-c634-motion/scene.blend' if kind=='arm' else native
  dest=folder/f'frame-{i:03d}.png';record=dict(index=i,frame=f,source_id=str(owner.relative_to(R)),native=bind(q))
  if kind=='portrait':
   if not dest.exists():shutil.copyfile(q,dest)
  else:
   rf=438+round(i*30/24);ref=refdir/f'ref-{rf:04d}.png';record.update(reference_frame=rf,reference=bind(ref))
   # Both crops retain aspect ratio. No temporal warping to match phases.
   if kind=='arm':
    a=ImageOps.mirror(Image.open(ref).crop((230,335,460,565))).resize((480,480));im=Image.new('RGB',(960,530),'#101720');dr=ImageDraw.Draw(im);im.paste(a,(0,28));im.paste(Image.open(q).resize((480,480)),(480,28));footer='ARM DETAIL: retained634motion, cloth excluded | original speeds | pending';fy=512
   else:
    a=ImageOps.mirror(Image.open(ref).crop((200,330,480,650))).resize((360,411));im=Image.new('RGB',(960,690),'#101720');dr=ImageDraw.Draw(im);im.paste(a,(60,142));im.paste(Image.open(q).resize((360,640)),(540,28));footer='HOIST + CURRENT-POLE FLAG | original speeds | Director review pending';fy=673
   dr.text((8,6),f'Reference F{rf} / original30fps / mirrored',font=font,fill='white');dr.text((488,6),f'{"Retained arm" if kind=="arm" else "Current"} F{f} / native24fps',font=font,fill='white');dr.text((8,fy),footer,font=font,fill='#ffcc88');im.save(dest)
  records.append(record)
 mp=O/(kind+'-frame-map.json');mp.write_text(json.dumps(dict(fps='24',frames=records),indent=2)+'\n');clean=O/(kind+'-clean.mp4');review=O/(kind+'-review.mp4')
 if not clean.exists():subprocess.run([ffmpeg,'-v','error','-n','-framerate','24','-i',str(folder/'frame-%03d.png'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(clean)],check=True)
 if not review.exists():metadata.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str(review.relative_to(R)),clip_id='Arm detail634' if kind=='arm' else 'Hoist flag' if kind=='portrait' else 'Reference comparison',revision='530-638',status='PENDING')
 outputs[kind]=bind(review)
 for i in [0,25,47,61,76,100]:
  dest=O/f'{kind}-decoded-{i:03d}.png'
  if not dest.exists():subprocess.run([ffmpeg,'-v','error','-n','-i',str(review),'-vf',f'select=eq(n\\,{i})','-frames:v','1',str(dest)],check=True)
 for page,start in enumerate(range(276,377,12)):
  if kind!='portrait':continue
  im=Image.new('RGB',(960,1350),'#101720');dr=ImageDraw.Draw(im)
  for j,f in enumerate(range(start,min(start+12,377))):
   x=j%4*240;y=j//4*450;im.paste(Image.open(rows[f]).resize((240,427)),(x,y+23));dr.text((x+4,y+4),f'F{f} / native24fps',font=font,fill='white')
  im.save(O/f'portrait-sheet-{page:02d}.jpg',quality=94)
(D/'MEDIA638.json').write_text(json.dumps(dict(clips=outputs,native=bind(native),read_only_alias=bind(alias),arm_native=bind(R/'.runtime/factory-native/hoist530-c634-motion/scene.blend'),arm_preservation_guard=bind(R/'.runtime/factory-native/hoist530-c637-flag/flag530.json'),frames=[276,376],fps=24,reference_fps=30,reference_start_frame=438,retimed=False,audio=False,scope='Current physical flag and retained hoist with accepted drop/head/rearing. Arm detail uses634motion, preserved by637guards; cloth excluded. Original reference cropped/mirrored only for analysis; source clocks preserved, not exact phase alignment. Pending Director motion; no whole leader/crowd/sequence or production acceptance.'),indent=2)+'\n')
print('Built actual101frame intended and reference comparison with source/frame/FPS/revision/status metadata; no artistic verdict.')
