"""Check physical reach before importing a donor into the fitting scene."""
from pathlib import Path
import json,numpy as np
from scipy.spatial.transform import Rotation
d=Path('results/sikh575-body')
b=json.loads(Path('.runtime/art-direction/series01-sikh265/candidate-04/build.json').read_text())['bones']
def pt(k):return np.array(b[k][0])
hip=(pt('upperleg01.L')+pt('upperleg01.R'))/2;offset=np.array([0,.40,.85])-hip
measure={}
for angle in [0,8,15,22]:
    r=Rotation.from_euler('x',angle,degrees=True);pivot=pt('spine05')
    for sign,side in [(1,'L'),(-1,'R')]:
        a,e,w=(pt(k+'.'+side) for k in ('upperarm01','lowerarm01','wrist'))
        posed=pivot+r.apply(a-pivot)+offset
        grip=np.array([sign*.37,-.145,1.08])
        palm=np.linalg.norm(pt('finger2-1.'+side)-w)*.56
        direct=np.array([sign*.10,-.93,-.16]);wrist=grip-direct/np.linalg.norm(direct)*palm
        arm=np.linalg.norm(e-a)+np.linalg.norm(w-e);dist=np.linalg.norm(wrist-posed)
        measure[f'{angle}deg-{side}']=dict(arm_m=arm,shoulder_to_wrist_m=dist,extension_ratio=dist/arm,reach_margin_m=arm-dist)
(d/'reach.json').write_text(json.dumps(measure,indent=2)+'\n')
print(measure['15deg-L'])
