"""Freeze and review requested context packaging; retain Director AV ownership."""
from pathlib import Path
import hashlib,json,subprocess
from PIL import Image,ImageDraw
from movie_factory import production_knowledge as pk, production_workflow as wf, expert_planning as ep

ROOT=Path(__file__).resolve().parents[2];R=ROOT/'results/horse422';O=ROOT/'.runtime/art-direction/sikh422-context'
FF='/opt/homebrew/bin/ffmpeg';FP='/opt/homebrew/bin/ffprobe'
def bind(p):return dict(path=str(p.relative_to(ROOT)),sha256=pk.file_hash(p))
def save(n,d):(R/n).write_text(json.dumps(d,indent=2)+'\n')
def hashes(p):return [x.rsplit(',',1)[-1].strip() for x in p.read_text().splitlines() if x and not x.startswith('#')]
profiles={}
for label,file,count in [('sikh','sikh-context-with-music.mp4',707),('combined','pashtun-sikh-context-with-music.mp4',1187)]:
 p=O/file
 d=json.loads(subprocess.check_output([FP,'-v','error','-count_frames','-show_entries','stream=codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames,start_time,color_space,color_transfer,color_primaries,pix_fmt','-show_entries','format=duration','-of','json',str(p)]))
 v=next(x for x in d['streams'] if x['codec_type']=='video')
 assert int(v['nb_read_frames'])==count and v['start_time']=='0.000000' and v['color_space']=='bt709'
 subprocess.run([FF,'-v','error','-xerror','-i',str(p),'-f','null','-'],check=True)
 md5=R/(label+'-final.framemd5')
 subprocess.run([FF,'-v','error','-threads','2','-i',str(p),'-map','0:v','-f','framemd5',str(md5)],check=True)
 profiles[file]=dict(binding=bind(p),profile=d,full_decode='PASS',decoded_frame_proof=bind(md5))
a=hashes(R/'combined-final.framemd5');b=hashes(R/'sikh-final.framemd5');original=hashes(R/'pashtun-original.framemd5')
assert len(a)==1187 and len(b)==707
assert a[:480]==original and len(original)==480
assert a[480:]==b,'Joined Sikh picture differs from standalone output'
proof=dict(pashtun_all480_decoded_frames_exact=True,sikh_all707_decoded_frames_exact_between_deliveries=True,pashtun_reencoded=False,pashtun_rerendered=False,combined_video_and_audio_start_zero=True,new_blender_frames=0,new_native_cycles=0,new_provider_calls=0,tail_work='PLAN_ONLY_NO_GRANT')
save('final-reuse-proof.json',proof)

controls=R/'final-controls';controls.mkdir(exist_ok=True)
for label,file,indices in [('sikh','sikh-context-with-music.mp4',[0,274,275,332,338,341,366,367,706]),('combined','pashtun-sikh-context-with-music.mp4',[479,480,481])]:
 for i in indices:
  subprocess.run([FF,'-v','error','-i',str(O/file),'-vf',f'select=eq(n\\,{i})','-frames:v','1',str(controls/f'{label}-{i:04d}.png')],check=True)
paths=sorted(controls.glob('*.png'));sheet=Image.new('RGB',(4*270,3*504),'#ddd');dr=ImageDraw.Draw(sheet)
for i,p in enumerate(paths):
 im=Image.open(p).convert('RGB');im.thumbnail((270,480));x=i%4*270;y=i//4*504;sheet.paste(im,(x,y+24));dr.text((x+4,y+5),p.stem,fill='black')
sheet.save(R/'final-encoded-review.jpg',quality=94)
save('outputs.json',dict(media=profiles,reuse_proof=bind(R/'final-reuse-proof.json'),new_native_render_frames=0,new_native_cycles=0,scope='Requested context assembly, not production-ready scene or release. Original tail, supporting-cast defects and principal proxy retained. Direct audiovisual judgments belong to Director313.'))
print(json.dumps(proof))
