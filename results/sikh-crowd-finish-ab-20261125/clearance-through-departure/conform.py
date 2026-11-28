"""Conform the existing Sikh clearance, reverse and ride-away in the movie's timebase."""
from pathlib import Path
import hashlib
import json
import subprocess
from PIL import Image, ImageDraw, ImageFont
from movie_factory import review_metadata456

D = Path(__file__).resolve().parent.relative_to(Path.cwd())
P = D.parent
CACHE = Path('.runtime/art-direction/crowd-context110')
CACHE.mkdir(parents=True, exist_ok=True)
FRAMES = list(range(360,522))
W,H = 540,960
FONT = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',16)

def read(p):
    return json.loads(Path(p).read_text())

def write(p, value):
    p.write_text(json.dumps(value,indent=2)+'\n')

def bind(p):
    path=Path(p)
    with path.open('rb') as f:
        return dict(path=str(path),sha256=hashlib.file_digest(f,'sha256').hexdigest())

def checked(binding):
    assert bind(binding['path'])==binding, binding
    return Path(binding['path'])

def pcm(clip):
    return subprocess.check_output(['ffmpeg','-v','error','-i',str(clip),'-map','0:a','-c:a','copy','-f','hash','-hash','sha256','-'],text=True).strip()

def path(n):
    return CACHE/f'{n:04}.png'

def sheet(clip, dest, numbers, cols, width, height, box=None):
    tiles=Image.new('RGB',(cols*width,((len(numbers)+cols-1)//cols)*(height+23)),(22,23,26))
    pen=ImageDraw.Draw(tiles)
    for i,n in enumerate(numbers):
        img=Image.open(CACHE/f'out-{n:04}.png').convert('RGB')
        if box:
            region=box(n) if callable(box) else box
            img=img.crop(region)
        img.thumbnail((width,height),Image.Resampling.LANCZOS)
        x=i%cols*width; y=i//cols*(height+23)
        tiles.paste(img,(x+(width-img.width)//2,y+(height-img.height)//2))
        pen.text((x+6,y+height+2),f'{n}',fill='white',font=FONT)
    tiles.save(D/dest,quality=94)

def assemble():
    segments=[('quiet-edge/edge-guard-in-cut-review.metadata.json',360,403),
              ('nearer-guard/collar/near-guard-numbered.metadata.json',404,444),
              ('clean-departure/departure-numbered.metadata.json',445,510)]
    by_num={}; bindings=[]
    for meta,first,last in segments:
        rec=read(P/meta); src=checked(rec['source'])
        m=read(checked(rec['frame_map']))['frames']
        lookup={r['frame']:r for r in m}
        for n in range(first,last+1):
            r=lookup[n]
            assert r['index']==lookup[first]['index']+n-first
            by_num[n]=dict(index=n-360,frame=n,scene_frame=r['scene_frame'],source_id='Sikh sequence')
        a,b=lookup[first]['index'],lookup[last]['index']+1
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(src),'-vf',f'trim=start_frame={a}:end_frame={b}', '-fps_mode','passthrough','-start_number',str(first),str(CACHE/'%04d.png')],check=True)
        bindings.append(dict(first=first,last=last,source=rec['source'],source_map=rec['frame_map']))
    original=P/'cast-pigment/cast-in-cut.mp4'
    audio_check=read(P/'cast-pigment/edit-integrity.json')
    assert audio_check['video_frames']==len(FRAMES) and audio_check['sikh_first']==360 and audio_check['sikh_last']==521
    rest=[]
    for r in read(P/'cast-pigment/cast-in-cut-map.json')['frames']:
        n=r['sikh_clip']
        if n<=510:continue
        with Image.open(r['image']) as im:
            im.convert('RGB').resize((W,H),Image.Resampling.LANCZOS).save(path(n))
        by_num[n]=dict(index=n-360,frame=n,scene_frame=r['frame'],source_id='Sikh sequence')
        rest.append(bind(r['image']))
    assert sorted(by_num)==FRAMES and all(path(n).is_file() for n in FRAMES)
    clean=D/'crowd-clearance-clean.mp4'; release=D/'crowd-clearance-numbered.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-start_number','360','-i',str(CACHE/'%04d.png'),'-i',str(original),'-map','0:v','-map','1:a:0','-c:v','libx264','-crf','15','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(clean)],check=True)
    fm=D/'frame-map.json';write(fm,dict(fps=24,frames=[by_num[n] for n in FRAMES]))
    if not release.exists():
        review_metadata456.annotate(Path.cwd(),str(clean),str(fm),str(release),clip_id='Sikh / crowd clearance',revision='C96-C110',status='In sequence')
    meta=read(release.with_suffix('.metadata.json'));checked(meta['source']);checked(meta['candidate'])
    assert pcm(original)==pcm(clean)==pcm(release)
    assert meta['frame_count']==len(FRAMES) and meta['fps']=='24'
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(release),'-vf','crop=540:960:0:0','-start_number','360',str(CACHE/'out-%04d.png')],check=True)
    sheet(release,'cut-and-corridor.jpg',[383,384,390,397,403,404,417,420,436,444,445,459,472,483,494,510],8,150,268)
    sheet(release,'opening-step.jpg',list(range(384,404,2)),5,230,246,(0,322,377,696))
    sheet(release,'departure.jpg',[459,465,471,477,483,489,495,501],4,244,432)
    write(D/'verification.json',dict(picture=bind(release),edit_sources=bindings,tail_frames=rest,retained_sound=bind(original),audio_packet_hash=pcm(original),first=360,last=521,count=162,fps=24,full_decode=meta['full_decode'],new_native_frames=0))
if __name__=='__main__':
    assemble()
