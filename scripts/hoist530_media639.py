"""Clear current reverse-arm motion paired at source clocks; no art verdict."""
import copy,json,shutil,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageOps,ImageFont
from movie_factory import production_knowledge as p,review_metadata456 as metadata
R=Path.cwd();D=R/'results/hoist530';O=D/'media639';O.mkdir(exist_ok=True);bind=lambda q:dict(path=str(q.relative_to(R)),sha256=p.file_hash(q));font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',13);ffmpeg=shutil.which('ffmpeg')
rows={}
for i in range(5):
 folder=R/f'.runtime/factory-native/hoist530-c639-reverse{i}';run=p.read_json(R,f'results/hoist530/c639/reverse{i}-run.json');assert run['status']=='RETURNED'
 for x in json.loads((folder/'frames.json').read_text()):
  q=folder/x['file'];assert p.file_hash(q)==x['sha256'] and x['frame'] not in rows
  rows[x['frame']]=q
assert sorted(rows)==list(range(301,377))
refs=O/'reference';refs.mkdir(exist_ok=True)
if len(list(refs.glob('ref-*.png')))!=95:subprocess.run([ffmpeg,'-v','error','-n','-i',str(R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov'),'-vf','select=between(n\\,480\\,574)','-fps_mode','vfr','-start_number','480',str(refs/'ref-%04d.png')],check=True)
folder=O/'pair';folder.mkdir(exist_ok=True);records=[];parent=p.read_json(R,'results/hoist530/c639/sourceRead-run.json')['artifacts']['native']
for i,(f,q) in enumerate(sorted(rows.items())):
 rf=480+round(i*30/24);ref=refs/f'ref-{rf:04d}.png';im=Image.new('RGB',(960,530),'#101720');dr=ImageDraw.Draw(im);im.paste(ImageOps.mirror(Image.open(ref).crop((230,335,460,565))).resize((480,480)),(0,28));im.paste(Image.open(q).resize((480,480)),(480,28));dr.text((8,6),f'Reference F{rf} / original30fps / mirrored',font=font,fill='white');dr.text((488,6),f'Clear rear angle F{f} / native24fps',font=font,fill='white');dr.text((8,512),'ARM MOTION / revealing angle | current637signal | high-pose alignment / no retiming',font=font,fill='#ffcc88');im.save(folder/f'frame-{i:03d}.png');records.append(dict(index=i,frame=f,source_id=parent['path'],native=bind(q),reference_frame=rf,reference=bind(ref)))
mp=O/'arm-frame-map.json';mp.write_text(json.dumps(dict(fps='24',frames=records),indent=2)+'\n');clean=O/'arm-clean.mp4';out=O/'arm-review.mp4'
if not clean.exists():subprocess.run([ffmpeg,'-v','error','-n','-framerate','24','-i',str(folder/'frame-%03d.png'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(clean)],check=True)
if not out.exists():metadata.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str(out.relative_to(R)),clip_id='Clear arm view',revision='530-639',status='PENDING')
for i in [0,16,29,47,51,75]:
 q=O/f'arm-decoded-{i:03d}.png'
 if not q.exists():subprocess.run([ffmpeg,'-v','error','-n','-i',str(out),'-vf',f'select=eq(n\\,{i})','-frames:v','1',str(q)],check=True)
for page,start in enumerate(range(301,377,12)):
 im=Image.new('RGB',(1024,828),'#101720');dr=ImageDraw.Draw(im)
 for j,f in enumerate(range(start,min(start+12,377))):
  x=j%4*256;y=j//4*276;im.paste(Image.open(rows[f]).resize((256,256)),(x,y+20));dr.text((x+4,y+2),f'F{f} / native24fps',font=font,fill='white')
 im.save(O/f'reverse-sheet-{page:02d}.jpg',quality=94)
media=copy.deepcopy(p.read_json(R,'results/hoist530/MEDIA638.json'));media['prior_media638']=bind(D/'MEDIA638.json');media['clips']['arm']=bind(out);media['arm_native']=parent;media['arm_frames']=[301,376];media['arm_alignment']=dict(native_frame=330,reference_frame=516,retimed=False,limitation='Revealing rear angle is deliberately different from the original front view; film camera is unchanged.');media['scope']='Current637hoist/physical flag in retained638film, plus current-source639clear reverse motion. Accepted grip/drop/head/rearing preserved. Silent scoped motion review; no whole leader/crowd/sequence or production acceptance.';(D/'MEDIA639.json').write_text(json.dumps(media,indent=2)+'\n');print('Built76frame clear current arm/reference comparison; no retiming or art acceptance.')
