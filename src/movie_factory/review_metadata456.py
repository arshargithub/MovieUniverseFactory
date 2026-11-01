"""Frame-exact Director review copies; clean picture and native masters stay intact.

This adds an information gutter, not new scene renders or artistic qualification.
Nonlinear source-frame maps are explicit; unknown source frames print N/A.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import shutil
import subprocess

from . import production_knowledge as pk
from . import review_control as rc


def groups(frames):
    """Compress explicit clip-index -> source-frame rows without bridging cuts."""
    if not frames:
        raise ValueError('REVIEW_EMPTY_FRAME_MAP')
    out = []
    for i, row in enumerate(frames):
        if row.get('index') != i or type(row.get('index')) is not int:
            raise ValueError('REVIEW_FRAME_MAP_INDEX')
        f = row.get('frame')
        if f is not None and type(f) is not int:
            raise ValueError('REVIEW_SOURCE_FRAME_TYPE')
        owner = row.get('source_id') or row.get('native', {}).get('path')
        offset = None if f is None else f - i
        if out and (out[-1]['offset'], out[-1]['source_id']) == (offset, owner):
            out[-1]['last'] = i
        else:
            out.append(dict(first=i, last=i, offset=offset, source_id=owner))
    return out


def probe(path):
    return json.loads(subprocess.check_output([
        shutil.which('ffprobe'), '-v', 'error', '-count_frames', '-show_streams',
        '-show_format', '-of', 'json', str(path)]))


def annotate(root, source, manifest, output, *, clip_id, revision, status):
    root = Path(root).resolve()
    for label in (clip_id, revision, status):
        if not label or len(label) > 48 or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 _./-|' for c in label):
            raise ValueError('REVIEW_SAFE_SHORT_LABEL_REQUIRED')
    src, mp, out = [rc.path(root, p) for p in (source, manifest, output)]
    if src == out or out.exists():
        raise ValueError('REVIEW_DERIVATIVE_MUST_BE_NEW')
    mapping = json.loads(mp.read_text())
    segments = groups(mapping['frames'])
    before = probe(src)
    v = next(s for s in before['streams'] if s['codec_type'] == 'video')
    rate = Fraction(v['r_frame_rate'])
    count = int(v['nb_read_frames'])
    if count != len(mapping['frames']) or rate != Fraction(str(mapping['fps'])) or v['avg_frame_rate'] != v['r_frame_rate']:
        raise ValueError('REVIEW_MEDIA_MAP_MISMATCH')
    w, h = v['width'], v['height']
    font = Path('/System/Library/Fonts/SFNSMono.ttf')
    if not font.is_file():
        raise ValueError('REVIEW_FONT_UNAVAILABLE_NO_INSTALL')
    out.parent.mkdir(parents=True, exist_ok=True)
    work = out.parent / (out.stem + '-metadata')
    work.mkdir(exist_ok=False)
    # Text files avoid filtergraph interpolation of Director labels/expressions.
    def textfile(name, text):
        p = work / (name + '.txt')
        p.write_text(text)
        rel = str(p.relative_to(root))
        if any(c in rel for c in "'\\:[],;\n"):
            raise ValueError('REVIEW_FILTER_PATH_UNSUPPORTED')
        return rel
    size = max(12, round(w / 36))
    line = size + 5
    gutter = ((line * 3 + 12 + 1) // 2) * 2
    fontargs = f'fontfile={font}:fontsize={size}:fontcolor=white:x=8'
    title = textfile('title', f'{clip_id} | {revision} | {status}')
    clock = textfile('clock', f'Clip %{{eif:n:d:04}} | %{{pts:hms}} | {rate} fps')
    filters = [f'pad={w}:{h+gutter}:0:0:black',
               f'drawtext={fontargs}:y={h+5}:textfile={title}:expansion=none',
               f'drawtext={fontargs}:y={h+5+line}:textfile={clock}']
    for j, seg in enumerate(segments):
        expr = 'N/A' if seg['offset'] is None else f'%{{eif:n{seg["offset"]:+d}:d:04}}'
        text = textfile(f'source{j}', f'Src {expr} | {w}x{h} picture')
        filters.append(f"drawtext={fontargs}:y={h+5+line*2}:textfile={text}:enable='between(n,{seg['first']},{seg['last']})'")
    subprocess.run([shutil.which('ffmpeg'), '-v', 'error', '-n', '-i', str(src),
                    '-vf', ','.join(filters), '-map', '0:v:0', '-map', '0:a?',
                    '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
                    '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-frames:v', str(count),
                    '-movflags', '+faststart', str(out)], check=True)
    after = probe(out)
    av = next(s for s in after['streams'] if s['codec_type'] == 'video')
    if int(av['nb_read_frames']) != count or Fraction(av['r_frame_rate']) != rate or (av['width'], av['height']) != (w, h+gutter):
        raise ValueError('REVIEW_EXPORT_FRAME_OR_PROFILE_DRIFT')
    subprocess.run([shutil.which('ffmpeg'), '-v', 'error', '-i', str(out), '-f', 'null', '-'], check=True)
    bind = lambda p: dict(path=str(p.relative_to(root)), sha256=pk.file_hash(p))
    record = dict(schema=1, source=bind(src), frame_map=bind(mp), candidate=bind(out),
                  clip_id=clip_id, revision=revision, status=status, fps=str(rate),
                  frame_count=count, picture_size=[w,h], gutter_pixels=gutter,
                  clip_index_origin=0, source_segments=segments,
                  printed=['clip_id','revision','status','clip_frame','clip_time','fps','source_frame','picture_resolution'],
                  full_decode='PASS', visual_label_check='PENDING',
                  limitations='Gutter export verification is not motion, anatomy or audio approval. No native render; clean source unchanged.')
    receipt = out.with_suffix('.metadata.json')
    receipt.write_text(json.dumps(record, indent=2)+'\n')
    return record


def validate_queue(root, queue):
    """New video handoffs must bind an annotated derivative, never a clean master."""
    clips = []
    def collect(x):
        if isinstance(x, dict):
            if isinstance(x.get('path'), str) and Path(x['path']).suffix.lower() in {'.mp4','.mov','.webm','.m4v'}:
                clips.append(x)
            else:
                for v in x.values(): collect(v)
        elif isinstance(x, list):
            for v in x: collect(v)
    collect(queue.get('candidate', {}))
    if not clips:
        return []
    receipts = queue.get('review_metadata', [])
    if isinstance(receipts, dict): receipts = [receipts]
    covered = []
    for binding in receipts:
        rc.binding(root, binding)
        m = rc.read(root, binding['path'])
        for key in ('source','frame_map','candidate'): rc.binding(root, m[key])
        if m.get('schema') != 1 or m.get('full_decode') != 'PASS' or m.get('visual_label_check') != 'PASS' or m.get('frame_count',0) < 1:
            raise ValueError('REVIEW_METADATA_UNVERIFIED')
        if not {'clip_frame','source_frame','clip_time','fps','clip_id','revision'} <= set(m.get('printed',[])):
            raise ValueError('REVIEW_METADATA_FIELDS_MISSING')
        covered.append(m['candidate'])
    if any(c not in covered for c in clips):
        raise ValueError('REVIEW_VIDEO_METADATA_REQUIRED_456')
    return covered


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('source','manifest','output','clip-id','revision','status'): p.add_argument('--'+name, required=True)
    a = p.parse_args()
    result = annotate(Path.cwd(), a.source, a.manifest, a.output,
                      clip_id=a.clip_id, revision=a.revision, status=a.status)
    print(json.dumps({'candidate': result['candidate'], 'frames': result['frame_count'], 'visual_label_check': 'PENDING'}))


if __name__ == '__main__': main()
