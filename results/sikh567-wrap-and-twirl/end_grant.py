"""Verify the retained director images and the separate, limited verdicts at the grant boundary."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
from PIL import Image
d=Path('results/sikh567-wrap-and-twirl')
cur=d/'twirlreliefbasegatherfringelocksgrainarcbend567-297-review'
crown=d/'seated567-273-review'
def read(p):return json.loads(p.read_text())
def bind(p):return {'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()}
def check(pair):
    assert bind(Path(pair['path']))==pair
def result(folder):
    b=read(folder/'builder-review.json');r=read(folder/'independent/receipt.json')
    t=read(folder/'technical.json');assert b['candidate']['artifacts']['native']==t['native']
    check(t['native'])
    for f in t['source_frames'].values():check(f)
    raw=read(folder/'independent/raw.json')['result']
    return dict(builder={x['cell']:x['status'] for x in b['checks']},
        independent={x['id']:x['status'] for x in raw['cells']},verdict=r['visual_verdict'],
        critic=bind(folder/'independent/receipt.json'),exact_native=t['native'])
c=result(crown);g=result(cur)
assert c['verdict']=='PASS' and g['verdict']=='FAIL'
assert g['independent']=={'two_view_fit:growth':'PASS','two_view_fit:tips':'PASS','two_view_fit:groom':'FAIL'}
new=read(cur/'technical.json');old=read(crown/'technical.json')
assert new['cleared_crown_positions_identical'] and new['original_head_positions_identical']
pixels={}
for k in ('front','left','right','rear'):
    def region(frames):
        im=Image.open(frames['source_frames'][k]['path']).convert('RGB')
        return np.asarray(im.crop((80,10,700,316)),dtype=float)
    diff=np.abs(region(new)-region(old));pixels[k]=float(diff.mean())
    assert np.quantile(diff,.99)<=2.
dct=read(d/'scope.json')
assert dct['limit_including_diagnostics']-dct['start']==50
assert read(d/'empty-space-297.json')['passed'] and not read(d/'empty-space-291.json')['passed']
plates=['front-pair-full.jpg','front-comparison.jpg','moustache-comparison.jpg','portrait-full.jpg','opposite-full.jpg','reference-and-native-profile.jpg','rear-full.jpg','front-full.png']
out=dict(grant_cycles=50,first=249,last=298,last_native=297,status='progress at grant end; full groom held',
         crown=c,groom=g,fixed_crown_mean_pixel_difference=pixels,front_trace=bind(d/'front-trace-297.jpg'),
         panels={f:bind(cur/f) for f in plates},lower_envelope=bind(d/'lower-envelope-297.json'),
         disposition=bind(d/'parent-reconciliation.md'),next_proof=bind(d/'lower-side-plan.md'))
(d/'end-of-grant.json').write_text(json.dumps(out,indent=2)+'\n')
print('Checked crown, moustache, remaining failed cell, retained frame files and 50-cycle boundary.')
