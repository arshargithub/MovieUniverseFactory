"""Exact-source review composites; no new native render or retiming."""
import json,subprocess,shutil
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
from movie_factory import production_knowledge as pk,review_metadata456 as meta
R=Path.cwd();D=R/'results/wrist528';O=D/'media617';O.mkdir(exist_ok=True)
FF=shutil.which('ffmpeg');font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',15);small=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',12)
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p))

def read(prefix,count):
 rows={};manifests=[]
 for i in range(count):
  folder=R/f'.runtime/factory-native/wrist528-c617-{prefix}{i}';p=folder/'frames.json';manifest=json.loads(p.read_text());manifests.append(bind(p))
  for row in manifest:
   assert row['source_clock']['rate']=='24' and row['engine']=='BLENDER_EEVEE'
   p=folder/row['file'];assert pk.file_hash(p)==row['sha256'] and row['frame'] not in rows
   with Image.open(p) as im:im.verify()
   rows[row['frame']]=p
 return rows,manifests

matched,mm=read('dense',5);film,fm=read('film',5);reverse,rm=read('reverse',2)
assert sorted(matched)==sorted(film)==list(range(252,326))
assert sorted(reverse)==list(range(276,302))
ref=R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov'
assert pk.file_hash(ref)=='78d0d691e8712c02931876cf0bc405e4869de357f337f531708be7a7da4898e2'
refs=O/'reference';refs.mkdir(exist_ok=True)
if not (refs/'ref-0470.png').exists():
 subprocess.run([FF,'-v','error','-i',str(ref),'-vf','select=between(n\\,438\\,470)','-vsync','0','-start_number','438',str(refs/'ref-%04d.png')],check=True)
source_native=R/'.runtime/factory-native/wrist528-c617-sourceRead/scene.blend'
original_native=R/'.runtime/factory-native/wrist528-c616-boundaryOwner/scene.blend'
comparison=[];context=[];revealing=[]
for i,n in enumerate(range(276,302)):
 rf=438+round(i*30/24)
 a=ImageOps.mirror(Image.open(refs/f'ref-{rf:04d}.png').crop((230,335,460,565)))
 im=Image.new('RGB',(960,534),'#101720');im.paste(a.resize((480,480)),(0,28));im.paste(Image.open(matched[n]).resize((480,480)),(480,28));draw=ImageDraw.Draw(im)
 draw.text((7,5),f'Reference F{rf} | 30fps | mirrored analysis',font=small,fill='white');draw.text((487,5),f'Current F{n} | native24fps | source616',font=small,fill='white')
 draw.text((7,514),'INITIAL SIDE DROP ONLY | later hoist/flag/leader appearance unfinished',font=small,fill='#ffcc88');im.save(O/f'pair-{i:03d}.png')
 comparison.append(dict(index=i,frame=n,source_id=str(source_native.relative_to(R)),reference_frame=rf,reference=bind(refs/f'ref-{rf:04d}.png'),native=bind(matched[n])))
 im=Image.new('RGB',(1280,668),'#101720');im.paste(Image.open(matched[n]),(0,28));im.paste(Image.open(reverse[n]),(640,28));draw=ImageDraw.Draw(im);draw.text((8,5),f'Current F{n} | matched view',font=font,fill='white');draw.text((648,5),'Reverse / interface evidence',font=font,fill='white');im.save(O/f'reverse-{i:03d}.png')
 revealing.append(dict(index=i,frame=n,source_id=str(source_native.relative_to(R))))
for i,n in enumerate(range(252,326)):
 im=Image.new('RGB',(640,690),'#101720');im.paste(Image.open(film[n]),(0,28));draw=ImageDraw.Draw(im)
 draw.text((8,5),f'Actual film route | native F{n} | 24fps',font=font,fill='white')
 text='INITIAL DROP276..301' if 276<=n<=301 else ('CONTEXT BEFORE DROP' if n<276 else 'CONTEXT AFTER DROP / HOIST UNFINISHED')
 draw.text((8,670),text,font=small,fill='#ffcc88');im.save(O/f'context-{i:03d}.png')
 context.append(dict(index=i,frame=n,source_id=str(source_native.relative_to(R)),native=bind(film[n])))

def encode(prefix,rows,title):
 clean=O/f'{prefix}-clean.mp4';output=O/f'{prefix}-review-v2.mp4';mp=O/f'{prefix}-frame-map.json'
 mp.write_text(json.dumps(dict(fps='24',frames=rows),indent=2)+'\n')
 if not clean.exists():subprocess.run([FF,'-v','error','-framerate','24','-i',str(O/(prefix+'-%03d.png')),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(clean)],check=True)
 receipt=output.with_suffix('.metadata.json')
 if receipt.exists():
  r=json.loads(receipt.read_text());assert r['candidate']==bind(output) and r['frame_map']==bind(mp)
 else:r=meta.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str(output.relative_to(R)),clip_id=title,revision='617/616',status='PENDING')
 return r

pair=encode('pair',comparison,'Drop vs ref');actual=encode('context',context,'Drop context');rear=encode('reverse',revealing,'Drop reverse')
# Visible retained attachment progress: same frame, same reference camera.
progress=Image.new('RGB',(1024,562),'#101720');draw=ImageDraw.Draw(progress)
old=R/'.runtime/factory-native/wrist528-c612-boundaryMatched/frame-0275.png'
for x,p,label in [(0,old,'Before / detached face and hand'),(512,matched[275],'Current / connected face and hand')]:
 progress.paste(Image.open(p).resize((512,512)),(x,28));draw.text((x+8,6),label,font=small,fill='white')
draw.text((8,544),'Native F275 | matched view | visible progress, not whole-leader acceptance',font=small,fill='#ffcc88');progress.save(D/'PROGRESS617.jpg',quality=94)
record=dict(status='SCOPED_INTERNAL_REVIEW_PENDING',native=bind(source_native),parent_native=bind(original_native),reference_source=bind(ref),comparison=pair,context=actual,reverse=rear,frame_maps=dict(comparison=bind(O/'pair-frame-map.json'),context=bind(O/'context-frame-map.json')),native_manifests=mm+fm+rm,
 source_fps=24,reference_fps=30,retimed=False,actual_handles=dict(before_frames=[252,275],drop_frames=[276,301],after_frames=[302,325]),
 exclusions=['Later hoist and flag choreography','Whole leader appearance','Crowd and environment','Sound and full sequence acceptance'],
 limits='Exact frame composition and full decode do not qualify anatomical naturalness or full-speed AV. Original reference mirrored only for analysis; source images and native masters unchanged.')
(D/'MEDIA617.json').write_text(json.dumps(record,indent=2)+'\n');print('Built exact26frame reference/drop,74frame actual handles and revealing clip; no acceptance.')
