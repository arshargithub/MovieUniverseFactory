"""Build portrait delivery-route continuity evidence from actual618frames."""
import json,os,shutil,subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from movie_factory import production_knowledge as p,review_metadata456 as m
R=Path.cwd();D=R/'results/wrist528';O=D/'media618';O.mkdir(exist_ok=True)
bind=lambda q:dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
rows={};manifests=[]
for i in range(5):
 folder=R/f'.runtime/factory-native/wrist528-c618-portrait{i}';mp=folder/'frames.json';manifests.append(bind(mp))
 for row in json.loads(mp.read_text()):
  q=folder/row['file'];assert row['frame'] not in rows and row['view']=='connection519_audit_handles527' and p.file_hash(q)==row['sha256']
  with Image.open(q) as im:assert im.size==(720,1280);im.verify()
  rows[row['frame']]=q
assert sorted(rows)==list(range(252,326))
frames=[];folder=O/'frames';folder.mkdir(exist_ok=True)
native=R/'.runtime/factory-native/wrist528-c618-qualityAfter/scene.blend'
for i,(f,q) in enumerate(sorted(rows.items())):
 target=folder/f'frame-{i:03d}.png'
 if target.exists():assert p.file_hash(target)==p.file_hash(q)
 else:os.link(q,target)
 frames.append(dict(index=i,frame=f,source_id=str(native.relative_to(R)),native=bind(q)))
mapping=O/'portrait-frame-map.json';mapping.write_text(json.dumps(dict(fps='24',frames=frames),indent=2)+'\n')
clean=O/'portrait-clean.mp4';out=O/'portrait-review.mp4'
if not clean.exists():subprocess.run([shutil.which('ffmpeg'),'-v','error','-n','-framerate','24','-i',str(folder/'frame-%03d.png'),'-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(clean)],check=True)
if not out.exists():m.annotate(R,str(clean.relative_to(R)),str(mapping.relative_to(R)),str(out.relative_to(R)),clip_id='Drop context',revision='618/616',status='PENDING')
font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',14)
for j,ff in enumerate([[274,275,276,277],[292,293,294,295],[298,299,300,301],[302,303,304,305],[312,316,320,325]]):
 im=Image.new('RGB',(1008,478),'#101720');draw=ImageDraw.Draw(im)
 for i,f in enumerate(ff):
  im.paste(Image.open(rows[f]).resize((252,448)),(i*252,28));draw.text((i*252+4,5),f'F{f} / native24fps',font=font,fill='white')
 im.save(O/f'portrait-strip{j}.jpg',quality=94)
record=dict(status='DIRECTOR_AV_PENDING',picture_profile=[720,1280],frames=[252,325],fps=24,retimed=False,source_native=bind(native),parent_native=bind(R/'.runtime/factory-native/wrist528-c617-sourceRead/scene.blend'),manifests=manifests,clip=bind(out),metadata=bind(out.with_suffix('.metadata.json')),scope='Existing camera route, real one-second handles around276..301initial drop; no editorial/camera/scene alteration. Close matched proof is617pair/reverse. Later hoist and whole scene remain unqualified.')
(D/'MEDIA618.json').write_text(json.dumps(record,indent=2)+'\n')
print('Built74portrait context frames at native24fps; labels require actual inspection.')
