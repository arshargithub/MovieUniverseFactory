"""Keep the best editable branch; the rejected lower-hem experiment remains diagnostic."""
import math,shutil,sys
from pathlib import Path
sys.path.insert(0,str(Path('results/sikh552-head').resolve()))
from package import *
from contact import D,frame,board
from adjudicate import write_once
with scope():
    kept=load(OUT/'cheek-c21-dress-run.json')['artifacts']['native']
    trial=load(OUT/'waves-fit-c23-dress-run.json')['artifacts']['native']
    proof21=load(Path(kept['path']).parent/'patch-evidence.json')
    proof23=load(Path(trial['path']).parent/'patch-evidence.json')
    extracted={}
    for key,values in proof23['tail']['states'].items():
        same=proof21['tail']['states'][key]['crown_and_tail_sha256']==values['crown_and_tail_sha256']
        if not same:raise ValueError('CLOTH_STATES_NOT_IDENTICAL')
        extracted[key]={'centerline':values['length_along_center'],'straight_root_tip':math.dist(values['root'],values['tip']),'mid_width':values['span_at_mid'],'coordinates_digest':values['crown_and_tail_sha256']}
    ratio=extracted['Cover tucked above left ear']['centerline']/extracted['Uncovered']['centerline']
    result=dict(kept=kept,observed_in=trial,states=extracted,centerline_ratio=ratio,shared_vertices=proof23['tail']['shared_root'],
        finding='Single mesh with a narrow dark end visible from the rear on the wearer’s right. The fixed-topology shape keys increase material centerline length approximately 3.24 times. The released panel cannot cover even the straight distance to the opposite tuck without stretching. Cloth motion is not qualified.')
    write_once(D/'rear-cloth-inspection.json',result)
    dest=Path('asset-library/characters/sikh-rider/head/rider-head-and-pagg-c21-cheek-groom.blend')
    if not dest.exists():shutil.copyfile(kept['path'],dest)
    if bind(dest)['sha256']!=kept['sha256']:raise ValueError('RETAINED_COPY')
    write_once(D/'native-retained.json',dict(native=bind(dest),source=kept,rejected=trial,original=bind('asset-library/characters/sikh-rider/head/rider-head-and-pagg-c19.blend')))
