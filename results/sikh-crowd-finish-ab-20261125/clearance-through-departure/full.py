"""Put the exact clean insert back in its source master; verify all 694 decoded pictures."""
from conform import D,bind,checked,pcm,read,write,review_metadata456
from pathlib import Path
import subprocess

def hashes(p):
    log=subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:v','-pix_fmt','yuv420p','-f','framemd5','-'],text=True)
    return [s.rpartition(',')[2].strip() for s in log.splitlines() if s and s[0]!='#']

def main():
    p=Path('results/nihang-finish-20261119/crowd-clearance-native')
    m=read(p/'sikh-crowd-full-r13-review.metadata.json');src=checked(m['source']); prior=read(checked(m['frame_map']))['frames']
    ctx=D/'crowd-clearance-clean.mp4';sub=read(D/'frame-map.json')['frames']
    clean=D/'sikh-full-clean.mp4';out=D/'sikh-full-numbered.mp4'
    graph='[0:v]trim=end_frame=360,setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[0:v]trim=start_frame=522,setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0[v]'
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(src),'-i',str(ctx),'-filter_complex',graph,'-map','[v]','-map','0:a:0','-c:v','libx264','-qp','0','-preset','fast','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(clean)],check=True)
    base=hashes(src);clip=hashes(ctx)
    assert len(base)==694 and len(clip)==162 and hashes(clean)==base[:360]+clip+base[522:]
    by_src={r['frame']:r['scene_frame'] for r in sub}
    fm=D/'full-frame-map.json'
    write(fm,dict(fps=24,frames=[dict(index=i,frame=i,scene_frame=by_src.get(i,r['frame']),source_id='Sikh sequence') for i,r in enumerate(prior)]))
    if not out.exists():review_metadata456.annotate(Path.cwd(),str(clean),str(fm),str(out),clip_id='Sikh / full sequence',revision='C110',status='Crowd edit')
    assert pcm(src)==pcm(clean)==pcm(out)
    write(D/'full-verification.json',dict(source=bind(src),insert=bind(ctx),edit=bind(clean),numbered=bind(out),first=360,last=521,all_694_decoded_pictures_match_edit=True,exterior_exact_frames=532,original_audio_packets=pcm(src)))
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(out),'-vf','select=eq(n\\,445)','-frames:v','1',str(D/'full-label.jpg')],check=True)
if __name__=='__main__':main()
