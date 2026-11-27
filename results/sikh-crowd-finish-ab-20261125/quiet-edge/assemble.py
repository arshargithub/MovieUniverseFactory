"""Construct the selected edit from verified camera exposures and retain its original audio."""
import hashlib
import json
import math
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from movie_factory import review_metadata456

D = Path(__file__).resolve().parent.relative_to(Path.cwd())
B = D.parent / 'lift-and-settle'
OLD = D.parent / 'compact-weight'
NATIVE = D / 'native96'
FONT = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf', 19)
DARK = (19, 22, 27)
RATE = 24


def read(path):
    return json.loads(Path(path).read_text())


def write(path, doc):
    path.write_text(json.dumps(doc, indent=2)+'\n')


def bind(path):
    path = Path(path)
    with path.open('rb') as source:
        return dict(path=str(path), sha256=hashlib.file_digest(source, 'sha256').hexdigest())


def get(binding):
    path = Path(binding['path'])
    if bind(path)['sha256'] != binding['sha256']:
        raise ValueError(f'Changed registered evidence: {path}')
    return path


def renders(folder, steps):
    sources = {}
    for step in steps:
        run = read(folder / f'{step}-run.json')
        assert run['status'] == 'RETURNED'
        manifest = get(run['artifacts']['frames'])
        for frame in read(manifest):
            p = get(dict(path=manifest.parent/frame['file'], sha256=frame['sha256']))
            sources[frame['frame']] = p, frame
    return sources


def audio_digest(path):
    cmd = ['ffmpeg','-v','error','-i',str(path),'-map','0:a:0','-f','s16le','-']
    return hashlib.sha256(subprocess.check_output(cmd)).hexdigest()


def encode(path, size, frames, music):
    cmd = ['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',size,'-r','24','-i','pipe:',
           '-i',str(music),'-map','0:v:0','-map','1:a:0','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',
           '-c:a','copy','-movflags','+faststart',str(path)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for im in frames:
            proc.stdin.write(im.tobytes())
        proc.stdin.close()
        if proc.wait():
            raise RuntimeError('Encoding failed')
    info = json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))
    video = next(s for s in info['streams'] if s['codec_type']=='video')
    assert int(video['nb_frames']) == len(frames) and video['avg_frame_rate']=='24/1'
    return bind(path)


def assemble():
    doc = read(B/'editorial-sources.json')
    edit = {r['sikh_clip']:r for r in read(D.parent/'cast-pigment/cast-in-cut-map.json')['frames']}
    restore = {r['sikh']:r['original'] for r in doc['restored_coverage']}
    old = {r['scene']:r for r in doc['shared_opening']}
    new = renders(NATIVE, ['load','plant'])
    assert set(new) == set(range(357,377))
    baseline = get(doc['edits'][1])
    frames, comparisons, mapping = [], [], []
    for n in range(doc['first'],doc['last']+1):
        f = edit[n]['frame']
        if 384 <= n <= 403:
            before = get(old[f])
            after, row = new[f]
            assert row['view']=='sikh_crowd_film'
        else:
            before = after = get(restore[n]) if n in restore else Path(edit[n]['image'])
        with Image.open(before) as im:
            prior = im.convert('RGB')
        with Image.open(after) as im:
            candidate = im.convert('RGB')
        frames.append(candidate)
        row = Image.new('RGB',(1080,996),DARK)
        row.paste(prior,(0,36));row.paste(candidate,(540,36))
        draw = ImageDraw.Draw(row)
        draw.text((10,8),'Previous / B',font=FONT);draw.text((550,8),'Revised / B',font=FONT)
        comparisons.append(row)
        mapping.append(dict(sikh=n,scene=f,before=bind(before),after=bind(after)))
    digest = audio_digest(baseline)
    clip_map = D/'frame-map.json'
    write(clip_map,dict(fps=RATE,frames=[dict(index=i,frame=r['sikh'],scene_frame=r['scene'],source_id='Sikh sequence') for i,r in enumerate(mapping)]))
    clips = []
    for stem,size,sequence,title in [('edge-guard-in-cut','540x960',frames,'Edge guard / Sikh Src'),('edge-guard-comparison','1080x996',comparisons,'Side by side / Sikh Src')]:
        clean=D/(stem+'-clean.mp4')
        encode(clean,size,sequence,baseline)
        output=D/(stem+'-review.mp4')
        if output.exists():
            metadata=read(output.with_suffix('.metadata.json'))
            assert get(metadata['source'])==clean and get(metadata['frame_map'])==clip_map
            get(metadata['candidate'])
        else:
            metadata=review_metadata456.annotate(Path.cwd(),str(clean),str(clip_map),str(output),clip_id=title,revision='C96',status='Motion proof')
        clips.append(metadata['candidate'])
    assert all(audio_digest(c['path'])==digest for c in clips)
    assert all(r['before']==r['after'] for r in mapping if not 384<=r['sikh']<=403)
    write(D/'edit-receipt.json',dict(source_edit=bind(B/'editorial-sources.json'),source_audio=bind(baseline),
          clips=clips,decoded_pcm_sha256=digest,frames=mapping))


def make_sheet(path, title, tiles, columns, size):
    w,h = size
    plate = Image.new('RGB',(columns*w,40+math.ceil(len(tiles)/columns)*(h+27)),DARK)
    dr = ImageDraw.Draw(plate)
    dr.text((7,7),title,font=FONT)
    for i,(p, label, crop) in enumerate(tiles):
        x=i%columns*w; y=40+(i//columns)*(h+27)
        with Image.open(p) as im:
            im=im.convert('RGB')
            if crop:
                im=im.crop(crop)
            im.thumbnail((w-2,h),Image.Resampling.LANCZOS)
            plate.paste(im,(x+(w-im.width)//2,y))
        dr.text((x+5,y+h+1),label,font=FONT)
    plate.save(path,quality=94)


def plates():
    film = renders(NATIVE,['load','plant'])
    body = renders(NATIVE,['whole_step'])
    crops = [(0,322,377,696),(34,135,492,876)]
    for label,frames,rect,columns,sz,filename in [
        ('Opening / original camera / nearest man at left of the group',film,crops[0],5,(205,222),'opening.jpg'),
        ('Same performance / fixed side view / guard in foreground',body,crops[1],5,(214,344),'whole-person.jpg')]:
        tiles=[]
        for f, (p, row) in sorted(frames.items()):
            tiles.append((p,f'Scene {f}',rect))
        make_sheet(D/filename,label,tiles,columns,sz)
    prev = renders(OLD,['load','plant'])
    tiles = [(group[f][0], f'{label} / {f+27}',crops[0]) for label,group in [('Prior',prev),('Revised',film)]
             for f in (357,361,365,369,373,376)]
    make_sheet(D/'step-comparison.jpg','Earlier cut / matched Sikh frames / actual camera',tiles,6,(177,193))
    tiles=[(film[f][0],f'Sikh {f+27}',None) for f in (357,361,365,369,373,376)]
    make_sheet(D/'shot-scale.jpg','Original framing across the opening / man at the left edge of the group',tiles,6,(160,286))
    old_doc = read(B/'independent-input.json')
    views=[]
    for ident,role,filename in [('road-at-film-scale','intended','shot-scale.jpg'),('ordered-opening','intended','opening.jpg'),('fixed-body-control','revealing','whole-person.jpg')]:
        views.append(dict(id=ident,role=role,cells=['supported_read:body'],image=bind(D/filename)))
    art={v['id']:v['image'] for v in views}
    art.update(native=read(NATIVE/'step-run.json')['artifacts']['native'],edit=bind(D/'edge-guard-in-cut-review.mp4'),comparison=bind(D/'edge-guard-comparison-review.mp4'),timing=bind(D/'edit-receipt.json'))
    write(D/'independent-input.json',dict(candidate=dict(version='edge guard in B, all twenty opening exposures',artifacts=art),
          criteria=['supported_read'],references=[old_doc['references'][0]],views=views,
          domain='Restrained, supported yielding movement of the leftmost foreground man in the opening. Film shows scenes 357 through 376. A fixed diagnostic camera shows the full person and the later clearance behind the cut. Read the visual relationships and identify limits.'))


if __name__=='__main__':
    import sys
    if 'cut' in sys.argv:assemble()
    if 'plates' in sys.argv:plates()
