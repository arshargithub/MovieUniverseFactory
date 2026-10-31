"""Local image-led trial context; no native or provider execution."""
from pathlib import Path
import hashlib
import json
import subprocess

import numpy as np
from scipy.io import wavfile

R = Path(__file__).resolve().parents[1]
D = R/'results/nihang453-final-image-trial'
O = R/'.runtime/art-direction/nihang453-final-image-trial'
SR = 48000


def load(p):
    raw = subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-f','f32le','-ar',str(SR),'-ac','2','-'])
    return np.frombuffer(raw,dtype='<f4').reshape(-1,2).copy()


def fade(x, a=.003, b=.035):
    x=x.copy();na=min(len(x),round(a*SR));nb=min(len(x),round(b*SR))
    x[:na]*=np.linspace(0,1,na)[:,None];x[-nb:]*=np.linspace(1,0,nb)[:,None]
    return x


def call(args):
    subprocess.run(['ffmpeg','-v','error','-n',*map(str,args)],check=True)


def main():
    source=R/'.runtime/art-direction/sikh426-tail/sikh-picture.mp4'
    generated=R/'.runtime/provider-account/nihang446-hybrid/image-three-1.mp4'
    # All97provider frames retained; no wholesale speedup or hidden bad phase.
    filters='[0:v]trim=end_frame=275,setpts=PTS-STARTPTS,scale=720:1280,setsar=1[a];[1:v]setpts=PTS-STARTPTS,setsar=1[b];[2:v]trim=start_frame=367,setpts=PTS-STARTPTS,scale=720:1280,setsar=1[c];[a][b][c]concat=n=3:v=1:a=0[v]'
    picture=O/'sikh-image-led-picture.mp4'
    call(['-i',source,'-i',generated,'-i',source,'-filter_complex',filters,'-map','[v]','-an','-c:v','libx264','-threads','2','-preset','fast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',picture])
    n=712*2000
    song=load(R/'artifacts/imports/suno-theme-01/original/Harmonic Release.wav')
    gain=json.loads((R/'results/horse422/audio-timing.json').read_text())['music_gain']
    music=song[round(60.18*SR):round(60.18*SR)+n]*gain
    assert len(music)==n
    base=R/'.runtime/art-direction/series01-sikh318/audio-04'
    manifest=json.loads((base/'manifest.json').read_text())
    for name in ['engine-stem.wav','friction-stem.wav']:
        assert hashlib.sha256((base/name).read_bytes()).hexdigest()==manifest['files'][name]
    stems=[]
    for name in ['engine','friction']:
        x=load(base/(name+'-stem.wav'));cut=356*2000;delta=11*2000
        gap=x[cut-delta:cut] if name=='engine' else np.zeros((delta,2),np.float32)
        old=np.concatenate((x[:cut],gap,x[cut:]))
        cut=367*2000;delta=5*2000
        gap=old[cut-delta:cut] if name=='engine' else np.zeros((delta,2),np.float32)
        new=np.concatenate((old[:cut],gap,old[cut:]))
        assert len(new)==n
        for edge in [356*2000,367*2000,372*2000]:
            w=240;new[edge-w:edge+w]=np.linspace(new[edge-w],new[edge+w-1],2*w)
        stems.append(new)
    rights=json.loads((R/'results/sikh305/audio-4/source-rights.json').read_text())
    src=R/'.runtime/art-direction/series01-sikh305/sound-sources'
    for name in ['hoof-foley.mp3','horse-neigh.wav']:
        p=src/name;row=next(x for x in rights if x['file']==str(p.relative_to(R)))
        assert row['license']=='CC0-1.0' and hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
    hoof=load(src/'hoof-foley.mp3');horse=np.zeros((n,2),np.float32);events=[]
    def put(x, relframe, g, label):
        at=(275+relframe)*2000;end=min(n,at+len(x));horse[at:end]+=x[:end-at]*g
        events.append(dict(event=label,generation_frame=relframe,output_seconds=at/SR,gain=g))
    def hit(peak):
        x=fade(hoof[round((peak-.018)*SR):round((peak+.22)*SR)])
        x/=max(1e-8,float(np.max(abs(x))));t=np.arange(len(x))/SR
        body=np.sin(2*np.pi*(88*t-26*t*t))*np.exp(-17*t)*(1-np.exp(-800*t))
        x=.65*x+.65*body[:,None]
        return x/max(1e-8,float(np.max(abs(x))))
    #453 failed method-result context, not a production candidate. All97frames retained.
    # Frame inspection: support/drive and contacts. No invented spear impact:
    # actual generated plant/hand behavior is known unqualified.
    for fr,g,label,peak in [(18,.09,'visible post-spear ground step',9.45),(46,.13,'hind drive into main rear',10.06),(77,.34,'main rear first forehoof contact',8.05),(78,.289,'main rear second forehoof contact',9.45)]:
        put(hit(peak),fr,g,label)
    neigh=fade(load(src/'horse-neigh.wav'),.008,.07)
    neigh/=max(1e-8,float(np.max(abs(neigh))));put(neigh,46,.31,'neigh on main rear drive')
    pre=music+stems[0]+stems[1]+horse
    # Preserve musical dynamics; only a global peak safety gain if needed.
    peak=float(np.max(abs(pre)));mix=pre*min(1,.94/max(peak,1e-8))
    t=np.arange(n)/SR;mix*=np.clip((n/SR-t)/.35,0,1)[:,None]
    audio=O/'sikh-image-led-audio.wav';wavfile.write(audio,SR,mix.astype(np.float32))
    full=D/'sikh-image-led-with-music.mp4'
    call(['-i',picture,'-i',audio,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',full])
    context=D/'image-led-context.mp4'
    call(['-i',full,'-vf','trim=start_frame=251:end_frame=396,setpts=PTS-STARTPTS','-af','atrim=start=10.458333333333:end=16.5,asetpts=PTS-STARTPTS','-c:v','libx264','-threads','2','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',context])
    (D/'audio-integration.json').write_text(json.dumps(dict(events=events,peak_before=peak,peak_after=float(np.max(abs(mix))),music_start=60.18,music_gain=gain,music_time_stretch=False,old_horse_stem_removed=True,known_missing='No spear impact manufactured: vertical pre-rear plant/hoist fails. Horse exits instead of settling; full context is failed-trial evidence, not production.',direct_listening='NOT_RUN_DIRECTOR313',new_paid_audio_calls=0),indent=2)+'\n')
    print(json.dumps(dict(full=str(full.relative_to(R)),context=str(context.relative_to(R)),source_frames_reused=615,new_provider_frames=97,context_frames=145,new_native_renders=0)))


if __name__=='__main__':
    main()
