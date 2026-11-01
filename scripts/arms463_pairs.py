"""Compose actual source-bound phase pairs; never assign a review verdict."""
import json
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
from movie_factory import production_knowledge as pk


def pair(root, output, reference, candidate, label):
    root, output = Path(root), Path(output)
    canvas = Image.new('RGB', (840, 500), (35, 35, 35))
    draw = ImageDraw.Draw(canvas)
    for x, source, title in [(0, reference, 'Supplied reference'),
                              (420, candidate, label)]:
        im = Image.open(root / source['path']).convert('RGB')
        im = ImageOps.contain(im, (410, 460))
        canvas.paste(im, (x + (420-im.width)//2, 28+(460-im.height)//2))
        draw.text((x+8, 8), title, fill='white')
    canvas.save(output, quality=94)
    return dict(path=str(output.relative_to(root)), sha256=pk.file_hash(output))


if __name__ == '__main__':
    import sys
    root = Path.cwd()
    folder = root / 'results/workflow463-outcome-review' / ('c'+sys.argv[1])
    rows = json.loads((folder/'samples.json').read_text())
    specs = [('spear_plant', 'viewFilm', 303),
             ('rein_support', 'viewR', 276),
             ('spear_hoist', 'viewL', 324),
             ('arm_settle', 'viewL', 367)]
    if len(sys.argv)>2 and sys.argv[2]=='flag':
        specs=[('spear_plant','clothFilm',303),('rein_support','clothFilm',303),
               ('spear_hoist','clothFilm',333),('arm_settle','clothFilm',367)]
    record = {}
    for claim, step, frame in specs:
        row = next(r for r in rows if r['step']==step and r['frame']==frame)
        p = root / 'results/workflow463-outcome-review' / ('calibration-'+claim+'-reference.jpg')
        ref = dict(path=str(p.relative_to(root)), sha256=pk.file_hash(p))
        record[claim] = dict(candidate=row, reference_image=ref,
            paired_image=pair(root, folder/(claim+'-pair.jpg'), ref, row['image'],
                              f'Current native {frame} / {step}'))
    (folder/'paired-samples.json').write_text(json.dumps(record,indent=2)+'\n')
    print('Actual pairs composed. No visual verdict assigned.')
