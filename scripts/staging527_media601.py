"""Frame-exact grant-end failure/progress layouts, no native edits or retiming."""
import json,subprocess,shutil,hashlib
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
R=Path.cwd();D=R/'results/staging527';O=D/'media601';O.mkdir(exist_ok=True)
F=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',16);S=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',13)
FF=shutil.which('ffmpeg');FP=shutil.which('ffprobe')
def binding(p):return dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def frames(names):
 rows={}
 for name in names:
  d=R/f'.runtime/factory-native/staging527-c601-{name}'
  for row in json.loads((d/'frames.json').read_text()):
   assert row['source_clock']['rate']=='24'
   rows[row['frame']]=d/row['file']
 return rows
native=frames(['denseA','denseB']);reverse=frames(['reverseA','reverseB'])
failed=json.loads((R/'results/staging527/601-handles4-run.json').read_text())
assert failed['status']=='FAILED' and not (R/'.runtime/factory-native/staging527-c601-handles4/frames.json').exists()
context=frames(['handles'+str(i) for i in range(4)])
assert sorted(native)==sorted(reverse)==list(range(276,302))
assert sorted(context)==list(range(252,316))
refdir=D/'media596/reference';assert (refdir/'ref-0470.png').exists()
manifest=[]
for i,n in enumerate(sorted(native)):
 rf=438+round(i*30/24)
 ref=ImageOps.mirror(Image.open(refdir/f'ref-{rf:04d}.png').crop((230,335,460,565)))
 im=Image.new('RGB',(1280,738),'#111820');im.paste(ref.resize((640,640)),(0,44));im.paste(Image.open(native[n]).convert('RGB'),(640,44));t=ImageDraw.Draw(im)
 t.text((10,8),f'Reference F{rf} / 30fps / mirrored analysis',font=F,fill='white');t.text((650,8),f'Native600 F{n} / 24fps / original facing',font=F,fill='white')
 t.text((10,692),f'Elapsed {i/24:.3f}s | actual source rates; no retiming | reference resampled to output24fps',font=S,fill='white')
 t.text((10,713),'PROGRESS AUDIT: lower arm improved; wrist FAIL. No motion, artistic or production pass.',font=S,fill='#ffbf78');im.save(O/f'pair-{i:03d}.png')
 manifest.append(dict(output_frame=i,source_frame=n,reference_frame=rf,native=binding(native[n]),reference=binding(refdir/f'ref-{rf:04d}.png')))
for i,n in enumerate(sorted(context)):
 im=Image.new('RGB',(640,722),'#111820');im.paste(Image.open(context[n]).convert('RGB'),(0,42));t=ImageDraw.Draw(im)
 t.text((8,8),f'Native600 F{n} | 24fps | actual film route',font=F,fill='white')
 scope='EDITED276..301 / WRIST FAIL' if 276<=n<=301 else 'CONTEXT / UNQUALIFIED TRANSITION'
 t.text((8,688),scope,font=S,fill='#ffbf78');t.text((8,705),'Partial tail handle:316..324 missing. No art pass.',font=S,fill='white');im.save(O/f'context-{i:03d}.png')
def encode(stem,out):
 q=O/out;subprocess.run([FF,'-hide_banner','-loglevel','error','-framerate','24','-i',str(O/(stem+'-%03d.png')),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(q)],check=True)
 data=json.loads(subprocess.check_output([FP,'-v','error','-select_streams','v:0','-show_entries','stream=nb_frames,avg_frame_rate,width,height','-of','json',str(q)]));assert data['streams'][0]['avg_frame_rate']=='24/1';return dict(binding=binding(q),probe=data)
comparison=encode('pair','reference-progress.mp4');actual=encode('context','actual-context.mp4')
assert int(comparison['probe']['streams'][0]['nb_frames'])==26 and int(actual['probe']['streams'][0]['nb_frames'])==64
# Visibly retained low-arm progress, plus the failure that prevents admission.
sheet=Image.new('RGB',(1280,720),'#111820');t=ImageDraw.Draw(sheet)
for x,cycle,label in [(0,598,'Earlier plant / arm still folded'),(480,600,'New plant / lower opened arm')]:
 im=Image.open(R/f'.runtime/factory-native/staging527-c{cycle}-matched/frame-0296.png').convert('RGB');sheet.paste(im.resize((480,480)),(x,36));t.text((x+8,9),label,font=F,fill='white')
im=Image.open(R/'.runtime/factory-native/staging527-c600-dorsal/frame-0296.png').convert('RGB');sheet.paste(im.resize((320,320)),(960,36));t.text((966,9),'Wrist FAIL / revealing',font=F,fill='#ffbf78')
t.text((12,535),'F296 | Same view/source clock for earlier/new arm comparison.',font=F,fill='white');t.text((12,565),'Retained: body frame, lower hand and accepted fingers/horse. Not retained as ready: wrist.',font=S,fill='white');sheet.crop((0,0,1280,600)).save(D/'PROGRESS600.jpg',quality=93)
# Boundary grid preserves actual frames, no manufactured endpoint holds.
ids=[275,276,296,301,302,303];grid=Image.new('RGB',(960,708),'#111820')
for i,n in enumerate(ids):
 x=(i%3)*320;y=(i//3)*354;grid.paste(Image.open(context[n]).resize((320,320)),(x,y+26));dr=ImageDraw.Draw(grid);dr.text((x+5,y+5),f'Actual F{n}',font=F,fill='white')
grid.save(D/'BOUNDARIES601.jpg',quality=93)
for label,video,indices in [('comparison',O/'reference-progress.mp4',[0,15,25]),('context',O/'actual-context.mp4',[0,23,24,44,49,50,63])]:
 for i in indices:
  subprocess.run([FF,'-hide_banner','-loglevel','error','-i',str(video),'-vf',f'select=eq(n\\,{i})','-frames:v','1','-y',str(O/f'{label}-encoded-{i:03d}.png')],check=True)
(D/'MEDIA601.json').write_text(json.dumps(dict(status='PROGRESS_FAILURE_AUDIT_ONLY',comparison=comparison,context=actual,comparison_frame_map=manifest,native_frames=list(native),context_frames=list(context),missing_context_frames=list(range(316,325)),before_handle_seconds=1.,after_handle_seconds=14/24,missing_reason='Last native worker stopped during startup/file-open stall; no retry, no fabricated hold or reused mismatched frames.',source_fps=24,reference_fps=30,output_fps=24,retimed=False,reference_mirror='Analysis only',known_failure='Wrist/cuff bend; motion and boundary naturalness not passed.',hoist_flag='302onward unqualified',audio='Not included or judged.'),indent=2)+'\n');print('Produced complete comparison and partial-context progress clips; no acceptance.')
