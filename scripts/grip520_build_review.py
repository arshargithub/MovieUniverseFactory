"""Compose actual frozen native frames and frame-exact review derivatives."""
import json,subprocess,shutil
from fractions import Fraction
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from movie_factory import production_knowledge as p,review_metadata456 as meta
R=Path.cwd();D=R/'.runtime/art-direction/grip520-review-prefix';D.mkdir(parents=True,exist_ok=True);F=D/'composite';F.mkdir(exist_ok=True)
bind=lambda path:dict(path=str(path.relative_to(R)),sha256=p.file_hash(path))
def frames(names):
 out={};clocks=set();parents=[]
 for name in names:
  base=R/f'.runtime/factory-native/grip520-c565-{name}';rows=json.loads((base/'frames.json').read_text());parents.append(bind(base/'frames.json'))
  for row in rows:
   if row['frame']<276:continue
   path=base/row['file'];assert p.file_hash(path)==row['sha256'];assert row['engine']=='BLENDER_EEVEE';assert row['frame'] not in out
   clocks.add(row['source_clock']['rate']);out[row['frame']]=path
 assert sorted(out)==list(range(276,289)) and len(clocks)==1
 return out,next(iter(clocks)),parents
film,rate,film_manifests=frames(['filmA','filmB']);reverse,rate2,reverse_manifests=frames(['reverseA','reverseB']);assert rate==rate2
font=ImageFont.truetype('/System/Library/Fonts/SFNSMono.ttf',25)
for n in range(276,289):
 a=Image.open(film[n]);b=Image.open(reverse[n]);a.load();b.load();assert a.size==b.size==(640,640)
 canvas=Image.new('RGB',(1280,680),(14,18,24));canvas.paste(a,(0,40));canvas.paste(b,(640,40));draw=ImageDraw.Draw(canvas);draw.text((16,7),'Film sightline',font=font,fill='white');draw.text((656,7),'Whole-arm reverse',font=font,fill='white');canvas.save(F/f'frame-{n:04d}.png')
# Native movement keeps its actual clock. One-second endpoint holds only give
# review time; they are explicitly represented by repeated source-frame IDs.
hold=round(float(Fraction(rate)));order=[276]*hold+list(range(276,289))+[288]*hold
source=D/'connection-clean.mp4';subprocess.run([shutil.which('ffmpeg'),'-v','error','-n','-framerate',rate,'-start_number','276','-i',str(F/'frame-%04d.png'),'-vf',f'tpad=start={hold}:stop={hold}:start_mode=clone:stop_mode=clone','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',str(source)],check=True)
native=bind(R/'.runtime/factory-native/grip520-c565-saveConnection/scene.blend');mapping=dict(fps=rate,scope='Small connection test only; one-second endpoint review holds, not a retimed reference action.',frames=[dict(index=i,frame=f,source_id=native['path'],views=dict(film=bind(film[f]),reverse=bind(reverse[f]))) for i,f in enumerate(order)]);mp=D/'connection-frame-map.json';mp.write_text(json.dumps(mapping,indent=2)+'\n')
receipt=meta.annotate(R,str(source.relative_to(R)),str(mp.relative_to(R)),str((D/'connection-two-view.mp4').relative_to(R)),clip_id='Grip connection',revision='c562-prefix',status='PROOF ONLY')
# Preserve the original motion authority separately; no phase-alignment or
# identity/style copying is implied by this small mechanical attachment test.
ref=R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov';stream=next(s for s in meta.probe(ref)['streams'] if s['codec_type']=='video');assert Fraction(stream['r_frame_rate'])==30
refclean=D/'reference-clean.mp4';subprocess.run([shutil.which('ffmpeg'),'-v','error','-n','-i',str(ref),'-vf','select=between(n\\,420\\,569),setpts=PTS-STARTPTS','-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(refclean)],check=True)
refmap=D/'reference-frame-map.json';refmap.write_text(json.dumps(dict(fps='30',frames=[dict(index=i,frame=f,source_id=str(ref.relative_to(R))) for i,f in enumerate(range(420,570))]),indent=2)+'\n');rr=meta.annotate(R,str(refclean.relative_to(R)),str(refmap.relative_to(R)),str((D/'reference-command.mp4').relative_to(R)),clip_id='Nihang reference',revision='Original',status='MOTION AUTHORITY')
report=dict(candidate=receipt['candidate'],reference=rr['candidate'],native=native,native_movement_frames=[276,288],actual_native_fps=rate,endpoint_hold_frames=hold,film_manifests=film_manifests,reverse_manifests=reverse_manifests,source_shape='Exact509local hand preserved by actual562carry; this is not drop/hoist/full-action acceptance.',metadata_status='Visual labels require actual image inspection before PASS.',no_new_native_render_in_composition=True)
(R/'results/grip520-continuation/MEDIA_PROVENANCE.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
