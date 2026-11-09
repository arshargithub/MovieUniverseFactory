"""Constant-offset reference alignment around the high signal; no retiming."""
import copy,json,shutil,subprocess
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
from movie_factory import production_knowledge as p,review_metadata456 as metadata
R=Path.cwd();D=R/'results/hoist530';O=D/'media638';font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',13);ffmpeg=shutil.which('ffmpeg');bind=lambda q:dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
base=D/'MEDIA638-original.json'
if not base.exists():(D/'MEDIA638.json').rename(base)
media=json.loads(base.read_text());refs=O/'reference-phase';refs.mkdir(exist_ok=True)
if len(list(refs.glob('ref-*.png')))!=127:subprocess.run([ffmpeg,'-v','error','-n','-i',str(R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov'),'-vf','select=between(n\\,448\\,574)','-fps_mode','vfr','-start_number','448',str(refs/'ref-%04d.png')],check=True)
for kind in ['pair','arm']:
 folder=O/(kind+'-phase');folder.mkdir(exist_ok=True);records=copy.deepcopy(json.loads((O/(kind+'-frame-map.json')).read_text())['frames'])
 for i,row in enumerate(records):
  f=row['frame'];rf=448+round(i*30/24);ref=refs/f'ref-{rf:04d}.png';row.update(reference_frame=rf,reference=bind(ref));q=R/row['native']['path']
  im=Image.new('RGB',(960,530 if kind=='arm' else 690),'#101720');dr=ImageDraw.Draw(im)
  if kind=='arm':
   a=ImageOps.mirror(Image.open(ref).crop((230,335,460,565))).resize((480,480));im.paste(a,(0,28));im.paste(Image.open(q).resize((480,480)),(480,28));fy=512;footer='ARM DETAIL: retained634motion / cloth excluded | high-signal alignment / no speed change'
  else:
   a=ImageOps.mirror(Image.open(ref).crop((200,330,480,650))).resize((360,411));im.paste(a,(60,142));im.paste(Image.open(q).resize((360,640)),(540,28));fy=673;footer='HOIST + FLAG | aligned near high signal / original speeds | pending Director review'
  dr.text((8,6),f'Reference F{rf} / original30fps / mirrored',font=font,fill='white');dr.text((488,6),f'{"Retained arm" if kind=="arm" else "Current"} F{f} / native24fps',font=font,fill='white');dr.text((8,fy),footer,font=font,fill='#ffcc88');im.save(folder/f'frame-{i:03d}.png')
 mp=O/(kind+'-phase-frame-map.json');mp.write_text(json.dumps(dict(fps='24',frames=records),indent=2)+'\n');clean=O/(kind+'-phase-clean.mp4');out=O/(kind+'-phase-review.mp4')
 if not clean.exists():subprocess.run([ffmpeg,'-v','error','-n','-framerate','24','-i',str(folder/'frame-%03d.png'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(clean)],check=True)
 if not out.exists():metadata.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str(out.relative_to(R)),clip_id='Arm phase634' if kind=='arm' else 'Phase reference',revision='530-638',status='PENDING')
 media['clips'][kind]=bind(out)
 for i in [0,47,54,61,76,100]:
  q=O/f'{kind}-phase-decoded-{i:03d}.png'
  if not q.exists():subprocess.run([ffmpeg,'-v','error','-n','-i',str(out),'-vf',f'select=eq(n\\,{i})','-frames:v','1',str(q)],check=True)
media.update(original_comparison_manifest=bind(base),reference_start_frame=448,alignment=dict(type='constant reference start offset only',native_anchor_frame=330,reference_anchor_frame=516,retimed=False,limitation='Reference and accepted native horse pacing differ; no nonlinear phase warping or speed change. Picture/arm sourceframes and IDs remain explicit.'))
(D/'MEDIA638.json').write_text(json.dumps(media,indent=2)+'\n');print('Phase comparison aligns native330/reference516at original speeds; earlier comparisons retained.')
