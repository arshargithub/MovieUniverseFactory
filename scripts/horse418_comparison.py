"""Encode existing native evidence only; no Blender, new poses, or art approval."""
from pathlib import Path
import json,hashlib,subprocess
import numpy as np
from PIL import Image,ImageDraw,ImageFont
r=Path(__file__).resolve().parents[1];o=r/'results/horse418';o.mkdir(exist_ok=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def native_image(folder,f):
 d=r/'.runtime/factory-native'/folder;row=next(x for x in json.loads((d/'frames.json').read_text()) if x['frame']==f);p=d/row['file'];assert digest(p)==row['sha256'];return p,row
src=np.load(r/'.runtime/factory-native/horse412-c271-source/forward412.npz');actual=np.load(r/'.runtime/factory-native/horse416-c315-apply/manual412.npz');old336=np.load(r/'.runtime/factory-native/horse416-c312-apply/manual412.npz');case=json.loads((r/'results/horse417/cases/c315.json').read_text());ids=case['primary_witnesses'];records=[];images={};boxes={}
for f in range(333,342):
 before,brow=native_image('horse412-c279-side',f)
 folder='horse416-c312-side' if f==336 else 'horse416-c315-side' if f>=337 else 'horse412-c279-side'
 after,arow=native_image(folder,f);assert np.max(abs(np.array(brow['camera_matrix'])-arow['camera_matrix']))<1e-7
 j=list(actual['times']).index(f)
 if f in [333,334,335,339,340,341]:assert np.max(abs(actual['after'][j]-actual['before'][j]))<3e-6
 if f==336:assert np.max(abs(actual['after'][j]-old336['after'][j]))<3e-6
 if f>=339:assert np.array_equal(np.array(Image.open(before)),np.array(Image.open(after)))
 records.append(dict(frame=f,before=dict(path=str(before.relative_to(r)),sha256=digest(before)),after=dict(path=str(after.relative_to(r)),sha256=digest(after)),corrected=f in [336,337,338]))
 images[f]=[Image.open(before).convert('RGB'),Image.open(after).convert('RGB')];k=list(src['times']).index(f);M=np.linalg.inv(np.array(brow['camera_matrix']))@src['horse_world'][k];p=M@np.r_[src['posed'][k,ids].mean(0),1];cx=480+p[0]*200;cy=480-p[1]*200;boxes[f]=tuple(map(int,(cx-130,cy-65,cx+130,cy+95)))
font=ImageFont.load_default(size=24);small=ImageFont.load_default(size=19);big=ImageFont.load_default(size=34)
def canvas(f,mode):
 im=Image.new('RGB',(1280,960),(20,24,30));d=ImageDraw.Draw(im);d.line((640,45,640,908),fill=(100,110,120),width=2);d.text((25,8),'BEFORE',font=font,fill='white');d.text((665,8),'AFTER - partial corrections',font=font,fill='white')
 for col,a in enumerate(images[f]):
  full=a.copy();full.thumbnail((600,470));im.paste(full,(col*640+(640-full.width)//2,48));detail=a.crop(boxes[f]).resize((585,360));im.paste(detail,(col*640+27,550));d.text((col*640+27,523),'Tracked chest detail',font=small,fill=(210,220,230))
 d.text((25,919),f'{mode}  |  source frame {f} of 333-341',font=small,fill='white');state='CORRECTED FRAME' if 336<=f<=338 else 'UNCHANGED' if f<336 else 'LATER FRAME - STILL UNCORRECTED';color=(255,211,80) if 336<=f<=338 else (235,155,130) if f>=339 else (190,200,215);d.text((680,919),state,font=small,fill=color)
 if 336<=f<=338:d.rectangle((665,548,1254,911),outline=(255,211,80),width=3)
 return im
normal={f:canvas(f,'Normal speed: 24 fps') for f in images};slow={f:canvas(f,'Quarter-speed inspection: 0.25x') for f in images};freeze=canvas(338,'Still comparison: frame 338')
def card(title,sub):
 im=Image.new('RGB',(1280,960),(20,24,30));d=ImageDraw.Draw(im);d.text((70,330),title,font=big,fill='white');d.text((70,405),sub,font=font,fill=(220,225,230));d.text((70,470),'Only frames 336-338 have retained chest corrections.',font=font,fill=(255,211,80));d.text((70,520),'This is a comparison of unfinished work, not a production pass.',font=small,fill=(210,220,230));return im
intro=card('Before / after: original horse','Existing frames 333-341: 0.375 seconds at native speed')
transition=card('Quarter-speed inspection','Same nine source frames; repeated frames, no invented poses')
clip=o/'horse-before-after-full-context.mp4';cmd=['/opt/homebrew/bin/ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x960','-r','24','-i','pipe:0','-an','-c:v','libx264','-preset','veryfast','-crf','18','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart',str(clip)];count=0
with (o/'encode.stderr').open('wb') as err:
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=err)
 try:
  def emit(image,n=1):
   global count
   raw=image.tobytes()
   for _ in range(n):proc.stdin.write(raw);count+=1
  emit(intro,24)
  for _ in range(3):
   for f in range(333,342):emit(normal[f])
  emit(transition,12)
  for _ in range(3):
   for f in range(333,342):emit(slow[f],4)
  emit(freeze,48);proc.stdin.close();assert proc.wait()==0
 finally:
  if proc.poll() is None:proc.terminate();proc.wait()
probe=json.loads(subprocess.check_output(['/opt/homebrew/bin/ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=codec_name,pix_fmt,width,height,r_frame_rate,nb_frames,duration','-of','json',str(clip)]));v=probe['streams'][0];assert v['codec_name']=='h264' and v['pix_fmt']=='yuv420p' and int(v['nb_frames'])==count and v['r_frame_rate']=='24/1';subprocess.run(['/opt/homebrew/bin/ffmpeg','-v','error','-i',str(clip),'-f','null','-'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
normal[338].save(o/'full-context-frame338.jpg');normal[339].save(o/'full-context-unfinished339.jpg');manifest=dict(scope='Explicitly requested before/after comparison of unfinished work; no production admission or new native work.',canonical_task='sikh335-supporting-appearance',native_cycle=315,native_allowance_remaining=0,source_frames=[333,341],changed_integer_frames=[336,337,338],source_fps=24,source_fps_evidence=dict(path='results/sikh373/encoded-profile80.json',sha256=digest(r/'results/sikh373/encoded-profile80.json')),source_duration_seconds=9/24,output_frames=count,output_duration_seconds=count/24,layout='Matched wholehorse views above; identical source-tracked chest crops below.',presentation=['1 second scope card','three native-speed replays','0.5 second speed-change card','three quarter-speed replays by 4x frame repetition','2 second frame338 still comparison'],frame_sources=records,clip=dict(path=str(clip.relative_to(r)),sha256=digest(clip)),probe=probe,checks=['Source image hashes verified','Matched native camera matrices','315actualcage equals retained336cage','Unchanged source poses verified outside336..338','Later315renderedframes pixel-identical to original','H264/yuv420p/24fps/framecount verified','Full decode succeeded'],audiovisual_judgment='AWAITING_DIRECTOR_AV; encoding and still inspection are not motion approval.')
(o/'full-context-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print(json.dumps(dict(path=str(clip),frames=count,duration=count/24,source_duration=9/24)))
