"""Assemble actual current-source140frames with reused clock-exact audio only."""
import json,shutil,subprocess
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang455-spear-arm';O=D/'final';F=O/'frames';F.mkdir(parents=True,exist_ok=True);C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');assert s['cycle']==385;B=Bridge(C);runs=B.runs(s);source=s['brief']['production_contract397']['input_proofs'][0]['artifact'];candidates={};controls=[];camera=None
with C.connect() as con:
 oldflag=json.loads(con.execute('SELECT record FROM native_runs WHERE id=?',('leader455-c381-arm-flag455',)).fetchone()[0]);oldphase=json.loads(con.execute('SELECT record FROM native_runs WHERE id=?',('leader455-c381-arm-integration455',)).fetchone()[0])
B.qualified(oldflag);B.qualified(oldphase);snap=pk.read_json(R,oldflag['artifacts']['snapshot']['path']);runs['retained_phase381']=oldphase
for name,r in runs.items():
 if name not in {'probe382','retained_phase381'} and not name.startswith('full382_'):continue
 assert r['status']=='RETURNED';B.qualified(r);assert r['parent']==source and pk.read_json(R,r['artifacts']['snapshot']['path'])==snap
 rows=pk.read_json(R,r['artifacts']['frames']['path'])
 for row in rows:
  assert row['view']=='leader_fullrear455';p=R/Path(r['artifacts']['frames']['path']).parent/row['file'];assert pk.file_hash(p)==row['sha256'];f=row['frame'];im=Image.open(p).convert('RGB');assert im.size==(432,768)
  if name=='retained_phase381' and f in {252,333,391}:continue
  if f==333:
   a=np.asarray(im)
   if camera is None:camera=row['camera_matrix'];reference=a.copy()
   assert np.max(np.abs(np.asarray(row['camera_matrix'])-camera))<1e-12
   from render_repeat455 import metrics,accepted
   m=metrics(a,reference);assert accepted(m,source_exact=r['parent']==source,camera_delta=float(np.max(np.abs(np.asarray(row['camera_matrix'])-camera))),profile_exact=True);controls.append(dict(run=r['id'],frame=333,**m,strict_equal=m['max_rgb']==0,calibrated_repeat='PASS1LSB64PIXELMAX',hard_source_camera_profile='EXACT'))
  if f not in candidates:candidates[f]=dict(path=str(p.relative_to(R)),sha256=row['sha256'],run=r['id'],view=row['view'],camera_matrix=row['camera_matrix'],native=source)
assert sorted(candidates)==list(range(252,392))
index=[]
for i,(f,row) in enumerate(sorted(candidates.items())):
 p=F/f'frame-{i:04d}.png';shutil.copy2(R/row['path'],p);index.append(dict(index=i,frame=f,**row))
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));manifest=dict(fps=24,frames=index,source=source,profile=dict(view='leader_fullrear455',engine='BLENDER_EEVEE',width=432,height=768,samples=4),scope='Actual full accepted action252..391with current hand/arm/flag corrections. Current382fresh333firstcontrols; seven381same-source/frame/camera/EEVEEprofilephases reused.3811LSBhistorydifference retained, not relabeledexact. Review preview, not release master or DirectorAVpass.');(O/'native-frame-index455.json').write_text(json.dumps(manifest,indent=2)+'\n');(O/'duplicate-controls455.json').write_text(json.dumps(controls,indent=2)+'\n')
for start in range(0,140,35):
 sheet=Image.new('RGB',(1008,1380),(28,28,28));draw=ImageDraw.Draw(sheet)
 for j,row in enumerate(index[start:start+35]):
  im=Image.open(R/row['path']).convert('RGB').resize((144,256));x=j%7*144;y=j//7*276;sheet.paste(im,(x,y+20));draw.text((x+4,y+4),str(row['frame']),fill='white')
 sheet.save(O/f'frames-{start+252}-{min(start+286,391)}.jpg')
audio=R/'.runtime/art-direction/sikh426-tail/rear-tail-review-with-music.mp4';clip=O/'rearing-current-hands-arm455.mp4'
subprocess.run(['/opt/homebrew/bin/ffmpeg','-v','error','-y','-framerate','24','-i',str(F/'frame-%04d.png'),'-i',str(audio),'-map','0:v:0','-map','1:a:0','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','copy','-frames:v','140','-movflags','+faststart','-shortest',str(clip)],check=True)
probe=json.loads(subprocess.check_output(['/opt/homebrew/bin/ffprobe','-v','error','-count_frames','-show_entries','stream=codec_name,codec_type,nb_read_frames,r_frame_rate,width,height,pix_fmt:format=duration','-of','json',str(clip)]));v=next(x for x in probe['streams'] if x['codec_type']=='video');assert int(v['nb_read_frames'])==140 and v['r_frame_rate']=='24/1' and v['width']==432 and v['height']==768 and v['pix_fmt']=='yuv420p';assert any(x['codec_type']=='audio' for x in probe['streams'])
subprocess.run(['/opt/homebrew/bin/ffmpeg','-v','error','-i',str(clip),'-f','null','-'],check=True);(O/'encoding455.json').write_text(json.dumps(dict(candidate=bind(clip),probe=probe,audio_source=bind(audio),audio_use='Existing full-rear audio stream only, copied; oldvideo never reused.',manifest=bind(O/'native-frame-index455.json'),full_decode='PASS',scope='Technical media validation, not perceptualAVpass.'),indent=2)+'\n');print(clip)
