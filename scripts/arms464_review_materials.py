"""Source-exact integration review materials; no generated artistic verdict."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
from movie_factory import production_knowledge as pk, production_workflow as wf
from movie_factory.native_admission import Bridge
from arms463_pairs import pair

R = Path.cwd()
D = R / 'results/workflow463-outcome-review'
O = D / 'final'
H = R / 'results/workflow464-profile-continuation'
V = H / 'inspection'
V.mkdir(parents=True, exist_ok=True)
C = wf.Controller(R, '.runtime/factory-entry.sqlite3')
s = C.state('sikh335-supporting-appearance')
runs = Bridge(C).runs(s)
index = json.loads((O / 'native-frame-index463.json').read_text())
assert [r['frame'] for r in index['frames']] == list(range(276, 368))
bind = lambda p: dict(path=str(p.relative_to(R)), sha256=pk.file_hash(p))
materials = []
for crop in (False, True):
    for first in range(0, 92, 16):
        rows = index['frames'][first:first+16]
        sheet = Image.new('RGB', (960, 4 * (300 if crop else 450)), '#252525')
        draw = ImageDraw.Draw(sheet)
        for i, row in enumerate(rows):
            p = R / row['path']
            assert pk.file_hash(p) == row['sha256']
            im = Image.open(p).convert('RGB')
            # Explicit review crop keeps the entire rider/shoulders and both hands;
            # whole-frame sheets separately retain shaft tip/flag/horse/ground.
            if crop:
                im = im.crop((140, 275, 345, 570))
            height = 300 if crop else 450
            im = ImageOps.contain(im, (232, height - 25))
            x, y = (i % 4) * 240, (i // 4) * height
            sheet.paste(im, (x + (240-im.width)//2, y + 22))
            draw.text((x+5, y+4), f"Native {row['frame']} / clip {row['index']}", fill='white')
        p = V / f"{'arms' if crop else 'full'}-{first:03d}.jpg"
        sheet.save(p, quality=95)
        materials.append(dict(kind='arms' if crop else 'full', frames=[r['frame'] for r in rows], binding=bind(p)))

pairs = {}
for claim, frame in [('spear_plant',303), ('rein_support',276),
                     ('spear_hoist',333), ('arm_settle',367)]:
    row = next(x for x in index['frames'] if x['frame'] == frame)
    run = next(x for x in runs.values() if x['id'] == row['run'])
    sample = dict(frame=frame, view=row['view'], native=index['source'],
                  image=dict(path=row['path'], sha256=row['sha256']),
                  frame_manifest=run['artifacts']['frames'])
    p = V / f'{claim}-sample.json'
    p.write_text(json.dumps(sample, indent=2)+'\n')
    ref = R / 'results/workflow463-outcome-review' / f'calibration-{claim}-reference.jpg'
    pairs[claim] = dict(sample=bind(p), image=sample['image'], reference_image=bind(ref),
                        paired_image=pair(R,V/f'{claim}-pair.jpg',bind(ref),sample['image'],f'Current {frame}'))
(V/'materials.json').write_text(json.dumps(dict(sheets=materials,pairs=pairs),indent=2)+'\n')
print('Prepared twelve frame sheets and four exact current-source pairs; visual verdict still required.')
