"""Verify exact shot, pose and donor provenance separately from artistic review."""
from pathlib import Path
import json,hashlib,sys
import numpy as np
from PIL import Image,ImageChops,ImageStat
n=int(sys.argv[1]);d=Path('results/sikh577-drape');base=Path('.runtime/factory-native')
def read(p):return json.loads(p.read_text())
native=base/f'sikh552-rider-face-turban-c{n}-drape577-dress'
baseline=base/'sikh552-rider-face-turban-c307-meridians568-dress'
snap=read(native/'snapshot.json');old=read(baseline/'snapshot.json')
assert snap['Sikh rider head']['positions']==old['Sikh rider head']['positions']
ev=read(native/'patch-evidence.json')
assert ev['bike_meshes']>=25 and ev['reach_error_m']<.006
shots={}
for name,source in [('front',13),('left',208),('right',208),('rear',208),('high-rear',111),('covered',13)]:
    p=native.parent/f'sikh552-rider-face-turban-c{n}-drape577-{name}'
    f=read(p/'frames.json')['frames'][0];assert f['source_frame']==source
    with Image.open(p/'frame.png') as im:
        assert im.size==(768,768) and im.getbbox()
    assert f['sha256']==hashlib.sha256((p/'frame.png').read_bytes()).hexdigest()
    if name in ('front','left'):assert np.allclose(f['camera_matrix'],ev['cameras'][str(source)]['matrix'],atol=1e-6,rtol=0)
    shots[name]=dict(source_frame=source,sha256=f['sha256'])
assert len(set(x['sha256'] for x in shots.values()))==6
r=dict(cycle=n,retained_head_rest_mesh=True,garment=ev.get('details',ev.get('garment')),hidden_donor=ev.get('garment') if 'details' in ev else None,source_frame_cameras=True,
       index_to_cloth_target_m=ev['reach_error_m'],dependency_check=read(native/'dependencies.json'),
       images=shots,limits='Six stills, including a mid-reach sample. Wrist orientation, cloth contact and visible collar fit require image review. No continuous movement or production lighting is asserted.')
(d/f'c{n}').mkdir(exist_ok=True);(d/f'c{n}'/'verification.json').write_text(json.dumps(r,indent=2)+'\n')
