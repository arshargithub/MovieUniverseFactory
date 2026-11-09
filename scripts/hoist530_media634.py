"""Actual native frames and unretimed original reference; no artistic verdict."""
import json, shutil, subprocess
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
from movie_factory import production_knowledge as p, review_metadata456 as metadata

R=Path.cwd(); O=R/'results/hoist530/c634/media'; O.mkdir(exist_ok=True)
font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',13)
bind=lambda q:dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
rows={}
for i in range(7):
    folder=R/f'.runtime/factory-native/hoist530-c634-dense{i}'
    for row in json.loads((folder/'frames.json').read_text()):
        q=folder/row['file']; assert p.file_hash(q)==row['sha256']
        assert row['frame'] not in rows
        with Image.open(q) as im: im.verify()
        rows[row['frame']]=q
assert sorted(rows)==list(range(276,377))
for page,start in enumerate(range(276,377,12)):
    frames=list(range(start,min(start+12,377)))
    sheet=Image.new('RGB',(1024,828),'#101720'); dr=ImageDraw.Draw(sheet)
    for j,f in enumerate(frames):
        x=j%4*256;y=j//4*276
        sheet.paste(Image.open(rows[f]).resize((256,256)),(x,y+20))
        dr.text((x+4,y+2),f'F{f} / native24fps',font=font,fill='white')
    sheet.save(O/f'sheet-{page:02d}.jpg',quality=94)
folder=O/'sequence';folder.mkdir(exist_ok=True);mapping=[]
native=R/'.runtime/factory-native/hoist530-c634-motion/scene.blend'
for i,(f,q) in enumerate(sorted(rows.items())):
    dest=folder/f'frame-{i:03d}.png'
    if not dest.exists():shutil.copyfile(q,dest)
    mapping.append(dict(index=i,frame=f,source_id=str(native.relative_to(R)),native=bind(q)))
mp=O/'frame-map.json';mp.write_text(json.dumps(dict(fps='24',frames=mapping),indent=2)+'\n')
ffmpeg=shutil.which('ffmpeg');clean=O/'hoist-clean.mp4';review=O/'hoist-review.mp4'
if not clean.exists():subprocess.run([ffmpeg,'-v','error','-n','-framerate','24','-i',str(folder/'frame-%03d.png'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(clean)],check=True)
if not review.exists():metadata.annotate(R,str(clean.relative_to(R)),str(mp.relative_to(R)),str(review.relative_to(R)),clip_id='Hoist diagnostic',revision='530-634',status='PENDING')
reference=R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov'
ref=O/'reference-original-clock.mp4'
# Crop away unrelated source captions, retain the actual image aspect ratio.
# Original 30fps and current24fps play unretimed; phase clocks are not warped.
if not ref.exists():subprocess.run([ffmpeg,'-v','error','-n','-i',str(reference),'-ss','14.6','-t',str(101/24),'-an','-vf','crop=576:308:0:340,hflip,scale=768:-2,pad=768:512:0:(oh-ih)/2:color=0x101720','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(ref)],check=True)
(O/'manifest.json').write_text(json.dumps(dict(native=bind(native),candidate=bind(review),reference=bind(ref),source_reference=bind(reference),frames=[276,376],fps=24,reference_fps=30,retimed=False,scope='Diagnostic moving hoist only. Bare spear/old hidden flag; no complete action or production qualification. Original reference mirrored for analysis, crop preserves source proportions, independent original clocks.'),indent=2)+'\n')
print('Built actual101frame candidate and unretimed original reference; no artistic acceptance.')
