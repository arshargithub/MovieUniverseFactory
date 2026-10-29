from pathlib import Path
import subprocess,json,hashlib
from PIL import Image,ImageDraw
R=Path.cwd();D=R/'results/shot424';O=R/'.runtime/art-direction/sikh424-continuity';FF='/opt/homebrew/bin/ffmpeg';FP='/opt/homebrew/bin/ffprobe'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p):return dict(path=str(Path(p).relative_to(R)),sha256=sha(p))
old=R/'.runtime/art-direction/series01-finish248/delivery01/pashtun-20s.mp4';full=O/'pashtun-sikh-continuity-with-music.mp4';sikh=O/'sikh-continuity-with-music.mp4'
# Decode in RGB after selecting time to avoid color metadata/concat frame-counter
# resets from the earlier422 verification. Validate every frame, not samples.
def hashes(path,offset=0,count=None):
 cmd=[FF,'-v','error','-i',str(path)]
 if offset:cmd+=['-ss',str(offset)]
 if count:cmd+=['-frames:v',str(count)]
 cmd+=['-map','0:v:0','-an','-pix_fmt','rgb24','-f','rawvideo','-']
 p=subprocess.Popen(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE);out=[];n=1080*1920*3
 while True:
  data=p.stdout.read(n)
  if not data:break
  assert len(data)==n;out.append(hashlib.sha256(data).hexdigest())
 err=p.stderr.read();assert p.wait()==0,err[-2000:];return out
pa=hashes(old);first=hashes(full,0,480);si=hashes(sikh);joined=hashes(full,20,707);assert len(pa)==480 and pa==first;assert len(si)==707 and si==joined
def audio_hash(p):
 data=subprocess.check_output([FF,'-v','error','-i',str(p),'-map','0:a:0','-f','f32le','-ar','48000','-ac','2','-'])
 return hashlib.sha256(data).hexdigest()
old_sikh=R/'.runtime/art-direction/sikh422-context/sikh-context-with-music.mp4';old_full=R/'.runtime/art-direction/sikh422-context/pashtun-sikh-context-with-music.mp4'
audio_sikh_same=audio_hash(old_sikh)==audio_hash(sikh);audio_full_same=audio_hash(old_full)==audio_hash(full)
assert audio_sikh_same and audio_full_same,'Audio changed unexpectedly'
proof=dict(pashtun480_decoded_frames_exact=True,sikh707_frames_exact_in_join=True,protected_pashtun=bind(old),unchanged_audio_source=True,sikh_decoded_audio_exact=audio_sikh_same,combined_decoded_audio_exact=audio_full_same,new_media=[bind(full),bind(sikh)])
(D/'reuse-proof.json').write_text(json.dumps(proof,indent=2))
# Actual encoded frames at cuts and response phases.
indices=[82,83,84,96,108,109,274,275,276,283,293,294,306,314,333,339,342,367,368,380]
sheet=Image.new('RGB',(5*216,4*408),'#ddd');d=ImageDraw.Draw(sheet);dest=D/'encoded-controls';dest.mkdir(exist_ok=True)
for i,f in enumerate(indices):
 p=dest/f'{f:04d}.png';subprocess.run([FF,'-y','-v','error','-ss',str((f-1)/24),'-i',str(sikh),'-frames:v','1',str(p)],check=True);im=Image.open(p).convert('RGB');im.thumbnail((216,384));x=i%5*216;y=i//5*408;sheet.paste(im,(x,y+24));d.text((x+4,y+6),str(f),fill='black')
sheet.save(D/'encoded-review.jpg',quality=94);print('Protected480 and joined707 frames verified; encoded boundary sheet ready')
