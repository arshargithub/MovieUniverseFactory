"""Local evidence layout: no native changes, no temporal retiming."""
import json,subprocess,shutil
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
R=Path.cwd();D=R/'results/staging527';out=D/'media596';out.mkdir(exist_ok=True);refs=out/'reference';refs.mkdir(exist_ok=True)
font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',17);small=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',14)
subprocess.run([shutil.which('ffmpeg'),'-hide_banner','-loglevel','error','-i',str(R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov'),'-vf',r'select=between(n\,438\,470)','-fps_mode','passthrough','-start_number','438','-y',str(refs/'ref-%04d.png')],check=True)
frames={}
for step in ['denseA','denseB']:
 folder=R/f'.runtime/factory-native/staging527-c596-{step}'
 for row in json.loads((folder/'frames.json').read_text()):
  assert row['source_clock']['rate']=='24';frames[row['frame']]=folder/row['file']
assert sorted(frames)==list(range(276,301))
for i,(n,p) in enumerate(sorted(frames.items())):
 rf=438+round(i*30/24);ref=ImageOps.mirror(Image.open(refs/f'ref-{rf:04d}.png').crop((230,319,460,549))).resize((640,640));cur=Image.open(p).convert('RGB');canvas=Image.new('RGB',(1280,752),'#111820');canvas.paste(ref,(0,48));canvas.paste(cur,(640,48));d=ImageDraw.Draw(canvas);d.text((12,12),f'Reference F{rf} / 30fps / mirrored analysis',font=font,fill='white');d.text((652,12),f'Candidate F{n} / 24fps / original facing',font=font,fill='white');d.text((14,704),f'Elapsed {i/24:.3f}s | actual source rates; no retiming | comparison audit, not production acceptance',font=small,fill='white');canvas.save(out/f'pair-{i:03d}.png')
subprocess.run([shutil.which('ffmpeg'),'-hide_banner','-loglevel','error','-framerate','24','-i',str(out/'pair-%03d.png'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','-y',str(out/'reference-drop-comparison.mp4')],check=True)
sheet=Image.new('RGB',(1280,752*3),'#111820')
for j,i in enumerate([0,12,24]):sheet.paste(Image.open(out/f'pair-{i:03d}.png'),(0,j*752))
sheet.resize((960,1692)).save(out/'pose-comparison.jpg',quality=92)
(D/'MEDIA596.json').write_text(json.dumps(dict(native_frames=[276,300],native_fps=24,reference_frames=[438,468],reference_fps=30,mirror='Reference analysis only; native unmirrored.',retimed=False,audio='Not claimed/tested.',scope='Initial drop comparison. Boundaries and hoist/flag remain separate unqualified claims.'),indent=2)+'\n');print(str(out/'reference-drop-comparison.mp4'))
