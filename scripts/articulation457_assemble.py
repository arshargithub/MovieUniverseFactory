"""Current-source457qualified action with clock-exact existing audio; no AVpass."""
import json,shutil,subprocess
from pathlib import Path
import numpy as np
from PIL import Image
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge
from render_repeat455 import metrics,accepted
R=Path.cwd();D=R/'results/nihang457-articulation';O=D/'final';F=O/'frames';F.mkdir(parents=True,exist_ok=True)
C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state('sikh335-supporting-appearance');assert 386<=s['cycle']<=395;B=Bridge(C);runs=B.runs(s);source=s['brief']['production_contract397']['input_proofs'][0]['artifact'];candidates={};controls=[]
match=json.loads((D/'PROFILE_MATCH457.json').read_text());assert match['status']=='PASS_CALIBRATED_SOURCE_PROFILE' and match['source']==source
profile=runs['profile457'];B.qualified(profile);snapshot=pk.read_json(R,profile['artifacts']['snapshot']['path']);pr=pk.read_json(R,profile['artifacts']['frames']['path']);assert len(pr)==1 and pr[0]['frame']==333
bp=R/Path(profile['artifacts']['frames']['path']).parent/pr[0]['file'];reference=np.asarray(Image.open(bp).convert('RGB'));camera=np.asarray(pr[0]['camera_matrix'])
for name,r in runs.items():
 if name!='probe457' and not name.startswith('full457_'):continue
 assert r['status']=='RETURNED';B.qualified(r);assert r['parent']==source and pk.read_json(R,r['artifacts']['snapshot']['path'])==snapshot
 rows=pk.read_json(R,r['artifacts']['frames']['path']);base=R/Path(r['artifacts']['frames']['path']).parent
 for row in rows:
  assert row['view']=='leader_fullrear455';p=base/row['file'];assert pk.file_hash(p)==row['sha256'];f=row['frame'];im=Image.open(p).convert('RGB');assert im.size==(432,768)
  if f==333:
   delta=float(np.max(abs(np.asarray(row['camera_matrix'])-camera)));m=metrics(np.asarray(im),reference);assert accepted(m,source_exact=r['parent']==source,camera_delta=delta,profile_exact=True);controls.append(dict(run=r['id'],frame=333,**m,camera_delta=delta,calibrated_repeat='1LSB64pixelsmaximum; hard source/camera/profile exact'))
  if f not in candidates:candidates[f]=dict(path=str(p.relative_to(R)),sha256=row['sha256'],run=r['id'],view=row['view'],camera_matrix=row['camera_matrix'],native=source)
assert sorted(candidates)==list(range(276,368));index=[]
for i,(f,row) in enumerate(sorted(candidates.items())):
 p=F/f'frame-{i:04d}.png'
 if p.exists():assert pk.file_hash(p)==row['sha256']
 else:shutil.copy2(R/row['path'],p)
 index.append(dict(index=i,frame=f,**row))
bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));manifest=dict(fps=24,frames=index,source=source,profile=dict(view='leader_fullrear455',engine='BLENDER_EEVEE',width=432,height=768,samples=4),scope='Actual current457wrist/arm/cache qualified action276..367. Unsupported diagnostic252..275pre-roll excluded; existing movie294..367unchanged. Review preview, not release master/DirectorAVpass.');(O/'native-frame-index457.json').write_text(json.dumps(manifest,indent=2)+'\n');(O/'duplicate-controls457.json').write_text(json.dumps(controls,indent=2)+'\n')
audio=R/'.runtime/art-direction/sikh426-tail/rear-tail-review-with-music.mp4';clip=O/'rearing-current-hands-arm457-clean.mp4';assert not clip.exists(),'Preserve existing media; inspect/resume without overwriting.'
subprocess.run(['/opt/homebrew/bin/ffmpeg','-v','error','-n','-framerate','24','-i',str(F/'frame-%04d.png'),'-ss','1.0','-i',str(audio),'-map','0:v:0','-map','1:a:0','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-af','asetpts=PTS-STARTPTS','-c:a','aac','-b:a','192k','-frames:v','92','-t',str(92/24),'-movflags','+faststart',str(clip)],check=True)
probe=json.loads(subprocess.check_output(['/opt/homebrew/bin/ffprobe','-v','error','-count_frames','-show_entries','stream=codec_name,codec_type,nb_read_frames,r_frame_rate,width,height,pix_fmt:format=duration','-of','json',str(clip)]));v=next(x for x in probe['streams'] if x['codec_type']=='video');assert int(v['nb_read_frames'])==92 and v['r_frame_rate']=='24/1' and v['width']==432 and v['height']==768 and v['pix_fmt']=='yuv420p';assert any(x['codec_type']=='audio' for x in probe['streams']);subprocess.run(['/opt/homebrew/bin/ffmpeg','-v','error','-i',str(clip),'-f','null','-'],check=True)
(O/'encoding457.json').write_text(json.dumps(dict(candidate=bind(clip),probe=probe,audio_source=bind(audio),audio_use='Existing426audio only; source252clock trimmed1.0s for276start. ReencodedAAC192k; no new mix or oldvideo.',manifest=bind(O/'native-frame-index457.json'),full_decode='PASS',scope='Technical media validation, not perceptualAVpass.'),indent=2)+'\n');print(clip)
