"""Real encoded positive/slow-negative clock controls; no native/art qualification."""
import json,shutil,subprocess
from pathlib import Path
from movie_factory import production_knowledge as p,production_contracts as pc
R=Path.cwd();D=R/'results/hoist530/clock634';D.mkdir(exist_ok=True);bind=lambda x:dict(path=str(x.relative_to(R)),sha256=p.file_hash(x))
profile='Elapsed gesture phase duration from observed event frames and encoded FPS, compared to original reference intervals. Geometry event detection and biological naturalness are assessed separately.'
criterion=dict(metric_key='reference_interval_error_seconds',comparator='lte',threshold=.05,coordinate_space='elapsed_seconds',profile=profile,cells=['rise','crest','recovery'])
source=R/'.runtime/art-direction/series01-sikh256/references/reference-b.mov'
for name,fps,purpose in [('original',30,'calibration'),('slow',12,'negative_control')]:
 video=D/(name+'.mp4')
 if not video.exists():subprocess.run([shutil.which('ffmpeg'),'-v','error','-n','-i',str(source),'-vf',f'trim=start_frame=486:end_frame=535,setpts=N/({fps}*TB),format=yuv420p','-an','-r',str(fps),'-c:v','libx264','-crf','0','-pix_fmt','yuv420p','-movflags','+faststart',str(video)],check=True)
 raw=json.loads(subprocess.check_output([shutil.which('ffprobe'),'-v','error','-select_streams','v:0','-show_entries','stream=avg_frame_rate,nb_frames:frame=best_effort_timestamp_time','-of','json',str(video)]));frames=raw['frames'];assert len(frames)==49 and raw['streams'][0]['avg_frame_rate']==f'{fps}/1';dt=float(frames[24]['best_effort_timestamp_time'])-float(frames[12]['best_effort_timestamp_time']);error=max(.4-dt,0,dt-.8)
 images={}
 for n in [12,24]:
  im=D/f'{name}-event{n}.png'
  if not im.exists():subprocess.run([shutil.which('ffmpeg'),'-v','error','-n','-i',str(video),'-vf',f'select=eq(n\\,{n})','-frames:v','1',str(im)],check=True)
  images[str(n)]=bind(im)
 candidate=dict(version='actual-reference-clock634-'+name,artifacts=dict(video=bind(video),event12=images['12'],event24=images['24']))
 measure=dict(cell='rise',candidate_digest=p.digest(candidate),coordinate_space='elapsed_seconds',profile=profile,reference_interval_error_seconds=error,decoded_event_indices=[12,24],original_reference_frames=[498,510],encoded_fps=fps,actual_pts=[frames[12]['best_effort_timestamp_time'],frames[24]['best_effort_timestamp_time']],actual_elapsed_seconds=dt,source=bind(source),scope='Clock arithmetic control only; same pictures with different encoded cadence. No actor or event-detector qualification.')
 mp=D/(name+'-measurement.json');mp.write_text(json.dumps(measure,indent=2)+'\n');control=dict(schema=1,purpose=purpose,conditions=pc.metric_conditions(criterion),applicability='Actual decoded original-video phase event frames at30fps and exactly the same pictures at12fps. Measures elapsed-clock interval/comparator only. Native geometry event extraction and motion naturalness are independent checks.',control=dict(candidate=candidate,cell='rise',measurement=bind(mp)));(D/(purpose+'.json')).write_text(json.dumps(control,indent=2)+'\n');print(name,'actual encoded event duration',dt,'interval error',error)
# Negative changes only cadence: actual decoded event pixels must match.
from PIL import Image
import numpy as np
for n in [12,24]:assert np.array_equal(np.array(Image.open(D/f'original-event{n}.png')),np.array(Image.open(D/f'slow-event{n}.png')))
print('Actual decoded positive/negative event pixels identical; cadence differs.')
