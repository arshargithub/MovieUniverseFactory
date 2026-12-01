"""Verify that the review boards, exact native and two unit receipts belong together."""
import json
import sys
from hashlib import sha256
from pathlib import Path
from movie_factory import production_knowledge as knowledge
root=Path.cwd()
folder=Path('results/sikh567-wrap-and-twirl')
revision=int(sys.argv[1])
current=folder/f'{sys.argv[2]}-{revision}-review'
crown=folder/'seated567-273-review'

def load(p):
    return json.loads(p.read_text())

def bind(p):
    return {'path':str(p),'sha256':sha256(p.read_bytes()).hexdigest()}

def verify(binding):
    assert bind(Path(binding['path']))==binding,binding['path']

def scored(path):
    builder=load(path/'builder-review.json')
    receipt=load(path/'independent/receipt.json')
    result=load(path/'independent/raw.json')['result']
    assert receipt['visual_verdict']=='PASS' and result['outcome_review517']['status']=='PASS'
    assert all(v['status']=='PASS' for v in builder['checks'])
    native=builder['candidate']['artifacts']['native']
    assert native==load(path/'technical.json')['native']
    verify(native)
    return dict(builder=bind(path/'builder-review.json'),critic=bind(path/'independent/receipt.json'),
                detailed_observations=bind(path/'independent/raw.json'),native=native)

result={k:scored(p) for k,p in [('crown',crown),('facial_hair',current)]}
proof=load(current/'technical.json')
assert proof['cleared_crown_positions_identical'] and proof['original_head_positions_identical']
for frame in proof['source_frames'].values():verify(frame)
from PIL import Image
import numpy as np
crown_pixels={}
frozen_frames=load(crown/'technical.json')['source_frames']
for angle in ('front','left','right','rear'):
    def upper_crown(frame):
        with Image.open(frame['path']) as im:
            return np.asarray(im.convert('RGB'),dtype=float)[10:316,80:700]
    diff=np.abs(upper_crown(frozen_frames[angle])-upper_crown(proof['source_frames'][angle]))
    crown_pixels[angle]={'mean_rgb_code_difference':float(diff.mean()),'p99_rgb_difference':float(np.quantile(diff,.99))}
    assert crown_pixels[angle]['p99_rgb_difference']<=2
metrics=load(folder/f'front-metrics-{revision}.json')
assert metrics['native']==load(folder/'front-metrics-273.json')['native']
plates={k:bind(current/k) for k in ['front-comparison.jpg','moustache-comparison.jpg','portrait-full.jpg',
    'opposite-full.jpg','reference-and-native-profile.jpg','rear-full.jpg','front-full.png']}
gate=knowledge.check_review(root,load(folder/'packet.json'),load(folder/'gate-review.json'))
assert gate['ready_for_review'],gate
space=folder/f'empty-space-{revision}.json'
assert load(space)['passed'] and not load(folder/'empty-space-291.json')['passed']
e=dict(empty_space_regression=bind(space),negative_control=bind(folder/'empty-space-291.json'),scope='Frozen exposed rider head. Director appearance judgment pending.',cycles_used=revision-248,
       grant_remaining=298-revision,checks=result,upper_crown_pixel_comparison=crown_pixels,frontal_outline=metrics,overlay=bind(folder/f'front-trace-{revision}.jpg'),
       actual_camera_renders=proof['source_frames'],comparisons=plates,planning_gate=gate,
       limits=['Actual frontal and true side studies; the opposite-quarter artwork is an inference.',
               'The separately traced lower-temple points differ even though the maximum width and upper crest agree.',
               'Shoulder support on the clothed body and the moving uncover are separate outstanding units.'])
(folder/'scoped-review.json').write_text(json.dumps(e,indent=2)+'\n')
print('Verified same native, cameras, crown control and two adjudicated review receipts.',revision)
