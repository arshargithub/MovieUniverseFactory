"""Verify source identity and seated geometry against the saved Blender proof."""
import hashlib
import json
import math
from pathlib import Path
import sys
import numpy as np

cycle=int(sys.argv[1])
folder=Path('results/sikh575-body')
source=json.loads((folder/'source-register.json').read_text())
native=Path(f'.runtime/factory-native/sikh552-rider-face-turban-c{cycle}-shamla574-dress')
patch=json.loads((native/'patch-evidence.json').read_text())
donor=patch['donor']
assert donor['source'] in source['assets'].values()
assert donor['body_vertices']==source['core_body']['vertices']
assert donor['shirt_faces']<donor['core_body_faces']//2
landmarks=donor['diagnostic']['landmarks']
measured={}
for side in ('L','R'):
    shoulder,elbow,wrist=[np.array(landmarks[n+'.'+side]) for n in ('upperarm01','lowerarm01','wrist')]
    upper=shoulder-elbow;lower=wrist-elbow
    angle=math.degrees(math.acos(np.clip(upper@lower/(np.linalg.norm(upper)*np.linalg.norm(lower)),-1,1)))
    assert 70<angle<155 and donor['seated_pose'][side]['palm_center_error_m']<.001
    assert donor['seated_pose'][side]['ankle_target_error_m']<.001
    measured[side]={'included_elbow_angle_degrees':round(angle,2),**donor['seated_pose'][side]}
snap=json.loads((native/'snapshot.json').read_text())
base=json.loads(Path('.runtime/factory-native/sikh552-rider-face-turban-c307-meridians568-dress/snapshot.json').read_text())
assert snap['Sikh rider head']['positions']==base['Sikh rider head']['positions']
record={'cycle':cycle,'source':donor['source'],'native_sha256':hashlib.sha256((native/'scene.blend').read_bytes()).hexdigest(),
        'head_positions_equal_to_C307': True,'seated_reach':measured,'cloth_coat':donor['cloth_intersection'],
        'scope':'Source and static posture selection. Does not test fingers around bars, boot sole, a moving shirt or a release.'}
(folder/f'fit-verification-{cycle}.json').write_text(json.dumps(record,indent=2)+'\n')
print({k:v['included_elbow_angle_degrees'] for k,v in measured.items()})
