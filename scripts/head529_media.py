"""Source-clock review copies from actual624native frames; no new animation."""
import json,shutil,subprocess,os
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
from movie_factory import production_knowledge as p,review_metadata456 as m
R=Path.cwd();D=R/'results/head529';O=D/'media625';O.mkdir(exist_ok=True)
bind=lambda q:dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',12)
def read(prefix,count):
 rows={}
 for i in range(count):
  folder=R/f'.runtime/factory-native/head529-c625-{prefix}{i}'
  for row in json.loads((folder/'frames.json').read_text()):
   f=folder/row['file'];assert p.file_hash(f)==row['sha256'] and row['frame'] not in rows
   with Image.open(f) as im:im.verify()
   rows[row['frame']]=f
 return rows
matched=read('dense',2);reverse=read('revDense',2);portrait=read('portrait',5)
assert sorted(matched)==sorted(reverse)==list(range(276,302));assert sorted(portrait)==list(range(252,326))
native=R/'.runtime/factory-native/head529-c624-headAlign/scene.blend';refdir=R/'results/wrist528/media617/reference';maps={}
for kind,rows in [('pair',matched),('reverse',reverse),('portrait',portrait)]:
 folder=O/kind;folder.mkdir(exist_ok=True);frames=[]
 for i,(f,q) in enumerate(sorted(rows.items())):
  out=folder/f'frame-{i:03d}.png';record=dict(index=i,frame=f,source_id=str(native.relative_to(R)),native=bind(q))
  if kind=='portrait':
   if not out.exists():os.link(q,out)
  else:
   im=Image.new('RGB',(960,530),'#101720');draw=ImageDraw.Draw(im)
   if kind=='pair':
    rf=438+round(i*30/24);a=ImageOps.mirror(Image.open(refdir/f'ref-{rf:04d}.png').crop((230,335,460,565)));record['reference_frame']=rf;record['reference']=bind(refdir/f'ref-{rf:04d}.png');label=f'Reference F{rf} / 30fps / mirrored'
   else:a=Image.open(matched[f]);label=f'Matched / native F{f}'
   im.paste(a.resize((480,480)),(0,28));im.paste(Image.open(q).resize((480,480)),(480,28));draw.text((8,5),label,font=font,fill='white');draw.text((488,5),f'Current F{f} / 24fps / '+('head aligned' if kind=='pair' else 'reverse'),font=font,fill='white');draw.text((8,512),'HEAD FACING + APPROVED DROP | later hoist unfinished',font=font,fill='#ffcc88');im.save(out)
  frames.append(record)
 mp=O/(kind+'-frame-map.json');mp.write_text(json.dumps(dict(fps='24',frames=frames),indent=2)+'\n');clean=O/(kind+'-clean.mp4');out=O/(kind+'-review.mp4')
 if not clean.exists():subprocess.run([shutil.which('ffmpeg'),'-v','error','-n','-framerate','24','-i',str(folder/'frame-%03d.png'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(clean)],check=True)
 if not out.exists():m.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str(out.relative_to(R)),clip_id={'pair':'Head vs ref','reverse':'Head reverse','portrait':'Head context'}[kind],revision='529-625',status='PENDING')
 maps[kind]=bind(out)
 # Actual decoded metadata controls, not claimed reviewed by this script.
 for i in [0,len(frames)//2,len(frames)-1]:
  subprocess.run([shutil.which('ffmpeg'),'-v','error','-n','-i',str(out),'-vf',f'select=eq(n\\,{i})','-frames:v','1',str(O/f'{kind}-decoded-{i}.png')],check=True)
 for page,start in enumerate(range(0,len(rows),12)):
  items=list(sorted(rows.items()))[start:start+12];thumb=(240,426) if kind=='portrait' else (240,240);sheet=Image.new('RGB',(thumb[0]*4,(thumb[1]+24)*3),'#101720');dr=ImageDraw.Draw(sheet)
  for j,(f,q) in enumerate(items):
   x=(j%4)*thumb[0];y=(j//4)*(thumb[1]+24);sheet.paste(Image.open(q).resize(thumb),(x,y+24));dr.text((x+5,y+5),f'F{f} / native24fps',font=font,fill='white')
  sheet.save(O/f'{kind}-sheet{page}.jpg',quality=94)
# Same-camera actual before/current, whole head and upper torso.
before=R/'.runtime/factory-native/wrist528-c617-dense2/frame-0296.png';after=matched[296]
im=Image.new('RGB',(1024,548),'#101720');dr=ImageDraw.Draw(im)
for x,q,label in [(0,before,'Before / accepted drop, old head aim'),(512,after,'Current / head faces with torso')]:
 im.paste(Image.open(q).resize((512,512)),(x,28));dr.text((x+6,6),label,font=font,fill='white')
im.save(D/'PROGRESS625.jpg',quality=94)
(D/'MEDIA625.json').write_text(json.dumps(dict(clips=maps,native=bind(native),fps=24,retimed=False,frames=dict(drop=[276,301],context=[252,325]),scope='Head-facing correction only; original reference mirrored solely for analysis. Real continuity footage, source clocks unchanged; later hoist/flag and full leader remain unfinished. Director full-speed judgment pending.'),indent=2)+'\n');print('Built source-clock comparison, reverse and portrait context; labels await inspection.')
