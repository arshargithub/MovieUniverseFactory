"""Report frame-208 nape witnesses at the same pixels as the retained C344 failure."""
from pathlib import Path
import json,sys

cycle=int(sys.argv[1])
def hits(c):
    src=Path(f'.runtime/factory-native/sikh552-rider-face-turban-c{c}-drape577-rear/frames.json')
    return {tuple(r['pixel']):r['nearest'] for r in json.loads(src.read_text())['contact_pixels']}
reference=hits(344);now=hits(cycle)
assert all(reference[p][0][1]=='Sikh rider head' for p in [(346,360),(331,361)])
def is_clothing(row):
    return row[0][1].startswith(('Riding jacket |','Rider | sewn neckline','Rider | open front wrapped riding coat','Rider | continuous tailored riding coat'))
report={'scope':'Two confirmed skin-through-coat pixels at the nape. Image review remains necessary elsewhere.',
        'source_cycle':344,'cycle':cycle,'points':[]}
for pixel in [(346,360),(331,361)]:
    report['points'].append(dict(pixel=pixel,prior_hit=reference[pixel][0][1],hit=now[pixel][0][1],
                                 covered_by_garment=is_clothing(now[pixel])))
report['both_covered']=all(p['covered_by_garment'] for p in report['points'])
dest=Path(f'results/sikh577-drape/c{cycle}');dest.mkdir(exist_ok=True)
(dest/'nape-control.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
