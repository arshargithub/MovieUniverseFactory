"""Insert only the twenty new exposures and verify each surrounding decoded frame."""
import subprocess
from pathlib import Path
from PIL import Image
from movie_factory import review_metadata456
from proof import D,P,read,write,bind,rows,sheet
BASE=P/'two-bank-opening'
MAPS=P/'clearance-through-departure'

def video_hashes(p):
    log=subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:v','-pix_fmt','yuv420p','-f','framemd5','-'],text=True)
    return [line.rpartition(',')[2].strip() for line in log.splitlines() if line and line[0]!='#']
def audio(p):
    return subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:a','-c:a','copy','-f','hash','-hash','sha256','-'],text=True).strip()
def run(cmd):subprocess.run(['ffmpeg','-v','error','-y',*map(str,cmd)],check=True)
def main():
    media={}
    frames={}
    for key in ('load','plant','matched'):frames.update(rows(D/(key+'-run.json')))
    assert sorted(frames)==list(range(357,377))
    cache=Path('.runtime/art-direction/dressed-weight112');cache.mkdir(exist_ok=True,parents=True)
    for n,(p,r) in frames.items():
        target=cache/f'{n:04}.png'
        if target.is_symlink():assert target.resolve()==p.resolve()
        else:target.symlink_to(p.resolve())
    insert=cache/'opening.mp4'
    run(['-framerate',24,'-start_number',357,'-i',cache/'%04d.png','-frames:v',20,'-c:v','libx264','-qp',0,'-pix_fmt','yuv420p',insert])
    new_hash=video_hashes(insert);assert len(new_hash)==20
    for slug,origin,count in [('crowd-clearance',360,162),('sikh-full',0,694)]:
        src=BASE/(slug+'-clean.mp4');clean=D/(slug+'-clean.mp4');out=D/(slug+'-numbered.mp4')
        i=384-origin
        filtergraph=f'[0:v]trim=end_frame={i},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[0:v]trim=start_frame={i+20},setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0[v]'
        run(['-i',src,'-i',insert,'-filter_complex',filtergraph,'-map','[v]','-map','0:a:0','-c:v','libx264','-qp',0,'-preset','fast','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',clean])
        prev=video_hashes(src);result=video_hashes(clean);assert len(result)==count and result==prev[:i]+new_hash+prev[i+20:]
        frame_map=MAPS/('frame-map.json' if origin else 'full-frame-map.json')
        if not out.exists():review_metadata456.annotate(Path.cwd(),str(clean),str(frame_map),str(out),clip_id='Sikh / crowd' if origin else 'Sikh / full sequence',revision='C112',status='Receiving step')
        h=audio(src);assert audio(clean)==audio(out)==h
        media[slug]=dict(source=bind(src),clean=bind(clean),numbered=bind(out),original_outside_frames=count-20,all_decoded_pictures_verified=True,audio_packets=h)
    write('edit-check.json',dict(sikh_interval=[384,403],native_interval=[357,376],fps=24,media=media))
    film=D/'crowd-clearance-numbered.mp4';selected=[383,384,388,394,400,403,404,417,442,471]
    tiles=[]
    for n in selected:
        file=cache/f'film-{n}.jpg'
        run(['-i',film,'-vf',f'select=eq(n\\,{n-360})','-frames:v',1,file])
        tiles.append((f'Sikh {n}',Image.open(file).convert('RGB').crop((0,0,540,960))))
    sheet('integrated-cut.jpg',tiles,5,198,352)
if __name__=='__main__':main()
