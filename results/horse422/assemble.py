"""Reuse rendered frames/audio in two requested context cuts. No native work."""
from pathlib import Path
import hashlib, json, subprocess, time
import numpy as np
from PIL import Image, ImageDraw
from scipy.io import wavfile
from scipy import signal, ndimage
from movie_factory.production_workflow import Controller

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'.runtime/art-direction/sikh422-context'
REC=ROOT/'results/horse422'
FF='/opt/homebrew/bin/ffmpeg'; FP='/opt/homebrew/bin/ffprobe'; SR=48000
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p):return dict(path=str(Path(p).relative_to(ROOT)),sha256=sha(p))
def save(name,data): (REC/name).write_text(json.dumps(data,indent=2)+'\n')
def call(args):
    tick=time.monotonic();start=time.time()
    p=subprocess.run(args,capture_output=True,text=True)
    jobs.append(dict(command=args,start_epoch=start,seconds=time.monotonic()-tick,exit_code=p.returncode))
    save('encode-jobs.json',jobs)
    if p.returncode:raise RuntimeError(p.stderr[-5000:])
def load(p):
    b=subprocess.check_output([FF,'-v','error','-i',str(p),'-f','f32le','-ar',str(SR),'-ac','2','-'])
    return np.frombuffer(b,dtype='<f4').reshape(-1,2).copy()
def fade(x,a=.003,b=.035):
    x=x.copy();na=min(len(x),round(a*SR));nb=min(len(x),round(b*SR))
    x[:na]*=np.linspace(0,1,na)[:,None];x[-nb:]*=np.linspace(1,0,nb)[:,None];return x

state=Controller(ROOT,'.runtime/factory-entry.sqlite3').state('sikh422-frozen-context-edit')
assert state['stage']=='EXECUTING' and state['mode']=='frozen_evidence'
assert not OUT.exists(),'Preserve prior exports'
OUT.mkdir(parents=True);sequence=OUT/'frames';sequence.mkdir();jobs=[]
oldbase=ROOT/'.runtime/art-direction/series01-sikh319/movie-19/frames'
oldmanifest=json.loads((ROOT/'.runtime/art-direction/series01-sikh319/delivery-19/verification.json').read_text())
oldhash={x['name']:x['sha256'] for x in oldmanifest['frames']}
rear=json.loads((ROOT/'results/sikh373/media-manifest80.json').read_text())
timeline=[]
for f in range(1,276):timeline.append(('old',f,oldbase/f'frame-{f:04d}.png'))
for f in range(276,368):timeline.append(('rear80',f,ROOT/rear['source_frames'][str(f)]['path']))
for f in range(357,697):timeline.append(('old',f,oldbase/f'frame-{f:04d}.png'))
assert len(timeline)==707
proof=[]
for index,(kind,f,p) in enumerate(timeline,1):
    expected=oldhash[p.name] if kind=='old' else rear['source_frames'][str(f)]['sha256']
    assert sha(p)==expected,(f,p)
    dst=sequence/f'{index:04d}.png'
    if kind=='old':dst.symlink_to(p)
    else:
        im=Image.open(p).convert('RGB');assert im.size==(576,576)
        im.crop((126,0,450,576)).resize((720,1280),Image.Resampling.LANCZOS).save(dst)
    proof.append(dict(output_frame=index,kind=kind,source_frame=f,source=bind(p)))
save('timeline.json',dict(fps=24,count=707,old_replaced=[276,356],inserted=[276,367],added_frames=11,frames=proof))

# Boundary aid: full portrait images, no new scene render.
indices=[272,275,276,277,313,333,339,342,367,368,369,375]
sheet=Image.new('RGB',(4*270,3*504),'#ddd');draw=ImageDraw.Draw(sheet)
for i,f in enumerate(indices):
    im=Image.open(sequence/f'{f:04d}.png').convert('RGB');im.thumbnail((270,480));x=i%4*270;y=i//4*504
    sheet.paste(im,(x,y+24));row=proof[f-1];draw.text((x+4,y+5),f"Out {f} | {row['kind']} {row['source_frame']}",fill='#111')
sheet.save(REC/'edit-boundaries.jpg',quality=94)

audio=ROOT/'.runtime/art-direction/series01-sikh318/audio-04'
am=json.loads((audio/'manifest.json').read_text())
for name,h in am['files'].items():assert sha(audio/name)==h
oldmusic=load(audio/'sikh-music.wav'); song=load(ROOT/'artifacts/imports/suno-theme-01/original/Harmonic Release.wav')
master=json.loads((ROOT/'.runtime/art-direction/series01-finish245/audio02/manifest.json').read_text())['master_gain']
n=707*2000; start=round(60.18*SR)
music=song[start:start+n]*(.66*master)
assert len(music)==n
music_error=float(np.max(np.abs(music[:len(oldmusic)]-oldmusic)))
assert music_error<2e-6,music_error

# Shift downstream effects by exactly eleven frames. Extend only idle motor
# under the enlarged rear; no time stretch or looping of the selected song.
old_end=356*2000; delta=11*2000
engine0=load(audio/'engine-stem.wav'); friction0=load(audio/'friction-stem.wav')
engine=np.concatenate((engine0[:old_end],engine0[old_end-delta:old_end],engine0[old_end:]))
friction=np.concatenate((friction0[:old_end],np.zeros((delta,2),np.float32),friction0[old_end:]))
assert len(engine)==len(friction)==n
for cut in [old_end,old_end+delta]:
    # Tiny supported splice blend, not a new engine/speed performance.
    w=240; a=cut-w; b=cut+w
    if b<len(engine):engine[a:b]=np.linspace(engine[a],engine[b-1],b-a)

src=ROOT/'.runtime/art-direction/series01-sikh305/sound-sources'
hoof=load(src/'hoof-foley.mp3'); horse=np.zeros((n,2),np.float32);events=[]
def put(x,frame,gain,label):
    at=(frame-1)*2000; end=min(n,at+len(x));horse[at:end]+=x[:end-at]*gain
    events.append(dict(event=label,source_frame=frame,output_seconds=(frame-1)/24,gain=gain))
def hit(peak):
    x=fade(hoof[round((peak-.018)*SR):round((peak+.22)*SR)])
    x/=max(1e-8,float(np.max(np.abs(x))));t=np.arange(len(x))/SR
    body=np.sin(2*np.pi*(88*t-26*t*t))*np.exp(-17*t)*(1-np.exp(-800*t))
    x=.65*x+.65*body[:,None];return (x/max(1e-8,float(np.max(np.abs(x))))).astype(np.float32)
for f,g,label,p in [(294,.15,'spear plant',8.05),(306,.10,'single preparatory brace',9.45),(314,.13,'hind drive',10.06),(342,.34,'left forehoof landing',8.05),(343,.289,'right forehoof landing',9.45)]:put(hit(p),f,g,label)
neigh=load(src/'horse-neigh.wav');neigh=fade(neigh,.008,.07);neigh/=max(1e-8,float(np.max(np.abs(neigh))));put(neigh,313,.31,'neigh on drive')
pre=music+engine+friction+horse
peak=ndimage.maximum_filter1d(np.max(np.abs(pre),axis=1),481)
gain=ndimage.minimum_filter1d(np.minimum(1,.94/np.maximum(peak,1e-9)),241)
mixed=pre*gain[:,None];t=np.arange(n)/SR;mixed*=np.clip((n/SR-t)/.35,0,1)[:,None]
accepted=load(ROOT/'.runtime/art-direction/series01-finish248/audio02/unfaded-trailer-join.wav')
assert len(accepted)==20*SR
joined=np.concatenate((accepted,mixed)).astype(np.float32)
wavfile.write(OUT/'sikh-context.wav',SR,mixed.astype(np.float32))
wavfile.write(OUT/'combined-context.wav',SR,joined)
assert np.array_equal(wavfile.read(OUT/'combined-context.wav')[1][:20*SR],accepted)
assert float(np.max(np.abs(joined)))<.99
save('audio-timing.json',dict(events=events,music_source_interval=[60.18,60.18+n/SR],music_gain=.66*master,music_prefix_max_error=music_error,downstream_fx_shift_frames=11,engine_idle_extension='11-frame adjacent idle segment; 10ms boundary smoothing',pashtun_join_pcm_exact=True,peak=float(np.max(np.abs(joined))),direct_listening='NOT_RUN_DIRECTOR313',new_paid_calls=0))

picture=OUT/'sikh-context-picture.mp4';sikh=OUT/'sikh-context-with-music.mp4';combined=OUT/'pashtun-sikh-context-with-music.mp4'
label="drawtext=fontfile=/System/Library/Fonts/Supplemental/Arial.ttf:text='CONTEXT PREVIEW | RIDER PROXY | TAIL PENDING':fontsize=21:fontcolor=white@0.85:box=1:boxcolor=black@0.4:x=18:y=h-40"
call([FF,'-v','error','-threads','2','-framerate','24','-start_number','1','-i',str(sequence/'%04d.png'),'-frames:v','707','-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,setsar=1,'+label,'-an','-c:v','libx264','-threads','2','-preset','fast','-crf','18','-pix_fmt','yuv420p','-level:v','5.0','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-movflags','+faststart',str(picture)])
call([FF,'-v','error','-i',str(picture),'-i',str(OUT/'sikh-context.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',str(sikh)])
pashtun=ROOT/'.runtime/art-direction/series01-finish248/delivery01/pashtun-20s.mp4'
assert sha(pashtun)=='1004ed9f2e06d2eafb008c925eb9d266e8a13b8603086020e28d19e3b606722b'
# Strip the original AAC track by remuxing picture only. A/V concat otherwise
# uses AAC priming in its input start-time and shifts copied picture by21ms.
pashtun_picture=OUT/'pashtun-picture-copy.mp4'
call([FF,'-v','error','-i',str(pashtun),'-map','0:v:0','-c:v','copy','-an',str(pashtun_picture)])
listing=OUT/'picture-only-join.ffconcat';listing.write_text("ffconcat version 1.0\nfile '"+str(pashtun_picture)+"'\nfile '"+str(picture)+"'\n")
call([FF,'-v','error','-f','concat','-safe','0','-i',str(listing),'-i',str(OUT/'combined-context.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',str(combined)])
profiles={}
for p,count in [(sikh,707),(combined,1187)]:
    profile=json.loads(subprocess.check_output([FP,'-v','error','-count_frames','-show_entries','stream=codec_name,codec_type,width,height,avg_frame_rate,nb_read_frames,pix_fmt,sample_rate,channels,duration','-show_entries','format=duration','-of','json',str(p)]))
    video=next(x for x in profile['streams'] if x['codec_type']=='video')
    assert int(video['nb_read_frames'])==count and video['width']==1080 and video['height']==1920
    call([FF,'-v','error','-xerror','-i',str(p),'-f','null','-'])
    profiles[p.name]=dict(binding=bind(p),profile=profile,full_decode='PASS')
save('outputs.json',dict(media=profiles,new_native_render_frames=0,new_native_cycles=0,pashtun_rerendered=False,source_timeline=bind(REC/'timeline.json'),audio_timing=bind(REC/'audio-timing.json'),limitations='Requested existing-footage context view; not release-ready. Diagnostic-camera crop/leader/crowd/tail remain disclosed. Direct AV pending Director.'))
print(json.dumps({'files':[str(sikh),str(combined)],'new_Blender_frames':0,'duration_sikh':707/24,'duration_combined':1187/24},indent=2))
