"""Compose frozen approved media and existing stems; never launches Blender."""
import json,sys,re,shutil,subprocess,time
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy.io import wavfile
from scipy import ndimage
from movie_factory import production_knowledge as p,production_workflow as w,review_metadata456 as meta
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/entry539';O=R/'.runtime/art-direction/sikh539-integration';F=O/'frames';SR=48000;FPS=24;SPF=2000;COUNT=731
FF=shutil.which('ffmpeg');FP=shutil.which('ffprobe');assert FF and FP
bind=lambda q:dict(path=str(q.relative_to(R)),sha256=p.file_hash(q))
def save(q,v):
 t=json.dumps(v,indent=2)+'\n'
 if q.exists():assert q.read_text()==t,str(q)
 else:q.parent.mkdir(parents=True,exist_ok=True);q.write_text(t)
def call(label,args):
 log=D/(label+'.log');tick=time.monotonic();start=time.time()
 with log.open('w')as out:cp=subprocess.run([FF,'-hide_banner','-nostdin','-v','error',*args],stdout=out,stderr=out)
 save(D/(label+'-job.json'),dict(start_epoch=start,seconds=time.monotonic()-tick,exit_code=cp.returncode,log=bind(log),kind='local_media_not_native'))
 assert cp.returncode==0,(label,log)
def load(q):
 data=subprocess.check_output([FF,'-v','error','-nostdin','-i',str(q),'-f','f32le','-ar',str(SR),'-ac','2','-']);return np.frombuffer(data,dtype='<f4').reshape(-1,2).copy()
def fade(x,a=.003,b=.035):
 x=x.copy();na=min(len(x),round(a*SR));nb=min(len(x),round(b*SR));x[:na]*=np.linspace(0,1,na)[:,None];x[-nb:]*=np.linspace(1,0,nb)[:,None];return x
def state():
 s=w.Controller(R,'.runtime/factory-entry.sqlite3').state('sikh539-approved-shot-integration');assert s['stage']=='EXECUTING'and s['mode']=='frozen_evidence'and s['max_corrections']==0;return s
def prepare():
 state()
 if O.exists():assert set(O.iterdir())=={F}and not any(F.iterdir()),'Preserve immutable previous outputs'
 else:F.mkdir(parents=True)
 old=p.read_json(R,'results/tail426/timeline.json')['frames'];new=p.read_json(R,'results/entry538/media-c775/frame-map.json')['frames'];assert len(old)==707 and[f['frame']for f in new]==list(range(252,392));new={x['frame']:x for x in new}
 for row in old:
  q=R/row['source']['path'];assert p.file_hash(q)==row['source']['sha256']
 for row in new.values():assert p.file_hash(R/row['image']['path'])==row['image']['sha256']
 rows=[]
 for f in range(1,708):
  if 276<=f<=367:continue
  row=old[f-1];q=R/row['source']['path'];real=q.resolve();match=re.search(r'(?:frame-)?(\d{4})\.png$',real.name)
  if match:source_frame=int(match.group(1))
  else:
   manifest=p.read_json(R,str((real.parent/'frames.json').relative_to(R)));found=[x for x in manifest if x['file']==real.name and x['sha256']==row['source']['sha256']];assert len(found)==1,(f,real);source_frame=found[0]['frame']
  item=dict(frame=source_frame,source_id=str(real.parent.relative_to(R)),image=row['source'],existing_output_frame=f,segment='existing_before'if f<=275 else'existing_after')
  rows.append(item)
 insert=[dict(frame=f,source_id=new[f]['source_id'],image=new[f]['image'],segment='approved775',accepted_frame=f)for f in range(252,368)]
 rows=rows[:275]+insert+rows[275:];assert len(rows)==COUNT
 for index,row in enumerate(rows):
  row.update(index=index,output_frame=index+1);q=R/row['image']['path'];(F/f'{index+1:04d}.png').symlink_to(q)
  with Image.open(q)as im:assert im.size==(720,1280),im.size
 assert [r['existing_output_frame']for r in rows[:275]]==list(range(1,276))
 assert [r['accepted_frame']for r in rows[275:391]]==list(range(252,368))
 assert [r['existing_output_frame']for r in rows[391:]]==list(range(368,708))
 # Explicit negative: same-number substitution would drop24 greeting and24
 # old response frames; it is not the approved consuming edit.
 negative=dict(naive_same_number_start=252,required_preserved_greeting_end=275,lost_greeting_frames=24,naive_same_number_end=391,required_resume_old=368,lost_post_response_frames=24,rejected=True)
 save(D/'timeline.json',dict(fps=FPS,count=COUNT,old_count=707,reused_existing=615,inserted_approved=116,removed_old_leader=[276,367],approved_interval=[252,367],trimmed_review_handle=[368,391],delta_frames=24,frames=rows,negative_control=negative,original_timeline=bind(R/'results/tail426/timeline.json'),accepted_map=bind(R/'results/entry538/media-c775/frame-map.json')))
 save(O/'sikh-map.json',dict(fps=24,frames=rows))
 at=[270,274,275,276,277,287,288,312,313,315,316,333,350,365,366,367,390,391,392,393,430,550,680,731]
 c=Image.new('RGB',(6*180,4*344),'#181818');draw=ImageDraw.Draw(c)
 for i,f in enumerate(at):
  row=rows[f-1];im=Image.open(R/row['image']['path']).convert('RGB').resize((180,320));x=i%6*180;y=i//6*344;c.paste(im,(x,y+24));draw.text((x+3,y+4),f'Out{f} Src{row["frame"]}',fill='white')
 c.save(D/'planned-cut-controls.jpg',quality=94)
 audio=R/'.runtime/art-direction/series01-sikh318/audio-04';manifest=p.read_json(R,str((audio/'manifest.json').relative_to(R)))
 for n,h in manifest['files'].items():assert p.file_hash(audio/n)==h
 rights=p.read_json(R,'results/sikh305/audio-4/source-rights.json')
 for item in rights:assert p.file_hash(R/item['file'])==item['sha256']and item['license']=='CC0-1.0'
 n=COUNT*SPF;song=load(R/'artifacts/imports/suno-theme-01/original/Harmonic Release.wav');master=p.read_json(R,'.runtime/art-direction/series01-finish245/audio02/manifest.json')['master_gain'];music=song[round(60.18*SR):round(60.18*SR)+n]*(.66*master);assert len(music)==n
 def base(stem,engine):
  a=load(audio/(stem+'.wav'));point=356*SPF;delta=11*SPF
  a=np.concatenate((a[:point],a[point-delta:point]if engine else np.zeros((delta,2),np.float32),a[point:]))
  if engine:
   for cut in [point,point+delta]:a[cut-240:cut+240]=np.linspace(a[cut-240],a[cut+239],480)
  assert len(a)==707*SPF;return a
 engine0=base('engine-stem',True);friction0=base('friction-stem',False);point=367*SPF;extra=24*SPF
 engine=np.concatenate((engine0[:point],engine0[point-extra:point],engine0[point:]));friction=np.concatenate((friction0[:point],np.zeros((extra,2),np.float32),friction0[point:]))
 for cut in [point,point+extra]:engine[cut-240:cut+240]=np.linspace(engine[cut-240],engine[cut+239],480)
 assert len(engine)==len(friction)==n
 src=R/'.runtime/art-direction/series01-sikh305/sound-sources';hoof=load(src/'hoof-foley.mp3');horse=np.zeros((n,2),np.float32);events=[]
 def hit(peak):
  x=fade(hoof[round((peak-.018)*SR):round((peak+.22)*SR)]);x/=max(1e-8,float(abs(x).max()));t=np.arange(len(x))/SR;body=np.sin(2*np.pi*(88*t-26*t*t))*np.exp(-17*t)*(1-np.exp(-800*t));x=.65*x+.65*body[:,None];return(x/max(1e-8,float(abs(x).max()))).astype(np.float32)
 def put(x,native,gain,label):
  output=native+24;sample=(output-1)*SPF;end=min(n,sample+len(x));horse[sample:end]+=x[:end-sample]*gain;events.append(dict(event=label,native_frame=native,output_frame=output,sample=sample,seconds=sample/SR,gain=gain))
 for f,g,label,peak in [(289,.15,'spear ground strike',8.05),(292,.10,'single preparatory brace',9.45),(309,.13,'hind drive support',10.06),(342,.34,'left forehoof landing',8.05),(343,.289,'right forehoof landing',9.45)]:put(hit(peak),f,g,label)
 neigh=fade(load(src/'horse-neigh.wav'),.008,.07);neigh/=max(1e-8,float(abs(neigh).max()));put(neigh,310,.31,'neigh on drive')
 pre=music+engine+friction+horse;peak=ndimage.maximum_filter1d(np.max(np.abs(pre),axis=1),481);gain=ndimage.minimum_filter1d(np.minimum(1,.94/np.maximum(peak,1e-9)),241);mixed=pre*gain[:,None];t=np.arange(n)/SR;mixed*=np.clip((n/SR-t)/.35,0,1)[:,None]
 oldmix=load(R/'.runtime/art-direction/sikh422-context/sikh-context.wav');prefix_error=float(np.max(abs(mixed[:275*SPF]-oldmix[:275*SPF])));assert prefix_error<2e-6,prefix_error
 accepted=load(R/'.runtime/art-direction/series01-finish248/audio02/unfaded-trailer-join.wav');assert len(accepted)==20*SR;joined=np.concatenate((accepted,mixed)).astype(np.float32);assert np.max(abs(joined))<.99
 for name,data in [('music',music),('engine',engine),('friction',friction),('horse',horse),('sikh-mix',mixed),('combined-mix',joined)]:wavfile.write(O/(name+'.wav'),SR,data.astype(np.float32))
 assert np.array_equal(wavfile.read(O/'combined-mix.wav')[1][:20*SR],accepted)
 save(D/'audio-timing.json',dict(events=events,music_source_interval=[60.18,60.18+n/SR],music_gain=.66*master,unchanged_opening275frames_max_error=prefix_error,downstream_bike_picture_and_effect_shift_frames=24,pashtun_pcm_exact=True,peak=float(abs(joined).max()),clipped_samples=int(np.count_nonzero(abs(joined)>=1)),old_event_negative_control=dict(old_strike_frame=294,required_output_frame=313,error_seconds=19/24,rejected=True),no_old_horse_stem_under_new_events=True,direct_listening='AWAITING_DIRECTOR_AV',new_paid_calls=0,stems={name:bind(O/(name+'.wav'))for name in ['music','engine','friction','horse','sikh-mix','combined-mix']}))
 save(D/'PREPARED.json',dict(timeline=bind(D/'timeline.json'),audio=bind(D/'audio-timing.json'),controls=bind(D/'planned-cut-controls.jpg'),native_calls=0,raw_picture_reuse=True,known_parent_limits='Principal stand-in, crowd/environment and whole-leader finishing remain context; no new acceptance.'))
 print('731frame source map, two source-clock negatives and local audio prepared. Actual root join-image review required before encode.')
def encode():
 state();prep=p.read_json(R,'results/entry539/PREPARED_V2.json');assert(D/'EARLY_JOIN_REVIEW.md').exists()
 timeline=p.read_json(R,'results/entry539/timeline.json');rows=timeline['frames'];assert len(rows)==731
 pic=O/'sikh-picture.mp4';assert not pic.exists()
 call('encode-sikh-picture',['-n','-threads','2','-filter_threads','1','-framerate','24','-start_number','1','-i',str(F/'%04d.png'),'-frames:v','731','-vf','scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,setsar=1','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','18','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-movflags','+faststart',str(pic)])
 sikh=O/'sikh-with-music.mp4';call('mux-sikh',['-n','-i',str(pic),'-i',str(O/'sikh-mix-v2.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',str(sikh)])
 pas=R/'.runtime/art-direction/series01-finish248/delivery01/pashtun-20s.mp4';assert p.file_hash(pas)=='1004ed9f2e06d2eafb008c925eb9d266e8a13b8603086020e28d19e3b606722b'
 pp=O/'pashtun-picture-copy.mp4';call('copy-pashtun-picture',['-n','-i',str(pas),'-map','0:v:0','-c:v','copy','-an',str(pp)])
 li=O/'pictures.ffconcat';li.write_text("ffconcat version 1.0\nfile '"+str(pp)+"'\nfile '"+str(pic)+"'\n")
 full=O/'pashtun-sikh-with-music.mp4';call('join-pictures-audio',['-n','-f','concat','-safe','0','-i',str(li),'-i',str(O/'combined-mix-v2.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',str(full)])
 combined=[dict(index=i,frame=None,source_id=str(pas.relative_to(R)),encoded_media_frame=i,scope='Exact accepted encoded source; no inferred Blender animation frame.')for i in range(480)]+[dict(r,index=r['index']+480)for r in rows];save(O/'combined-map.json',dict(fps=24,frames=combined))
 outputs=[]
 for name,src,mp,count in [('sikh',sikh,O/'sikh-map.json',731),('combined',full,O/'combined-map.json',1211)]:
  info=meta.probe(src);v=next(s for s in info['streams']if s['codec_type']=='video');assert int(v['nb_read_frames'])==count and v['r_frame_rate']=='24/1'and(v['width'],v['height'])==(1080,1920)and v['start_time']=='0.000000';assert any(s['codec_type']=='audio'for s in info['streams'])
  call('decode-'+name,['-xerror','-i',str(src),'-f','null','-'])
  target=O/(name+'-review.mp4');metadata=meta.annotate(R,str(src.relative_to(R)),str(mp.relative_to(R)),str(target.relative_to(R)),clip_id='Sikh integration'if name=='sikh'else'Pashtun and Sikh',revision='539',status='PENDING DIRECTOR')
  outputs.append(dict(name=name,clean=bind(src),review=bind(target),metadata=bind(target.with_suffix('.metadata.json')),probe=info))
 save(D/'OUTPUTS.json',dict(outputs=outputs,native_renders=0,source_map=bind(D/'timeline.json'),audio_timing=bind(D/'audio-timing-v2.json'),scope='Complete539frozen-media integration review. Accepted mounted source retained; principal/crowd/environment/whole-leader finish remain outside approval. Director full-speed audiovisual judgment pending. No release or remote protection.'))
 print('Complete Sikh and Pashtun-Sikh cuts encoded with music, retimed effects and source-frame metadata. Decode/image review and Director AV remain separate.')
if __name__=='__main__':
 with scope():{'prepare':prepare,'encode':encode}[sys.argv[1]]()
