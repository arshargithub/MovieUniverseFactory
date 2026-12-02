"""Record what the frozen visual judgment qualifies, alongside the unresolved cloth measurement."""
import hashlib,json,sys
from pathlib import Path
from movie_factory import production_knowledge as knowledge
from PIL import Image
import numpy as np

root=Path.cwd();d=Path('results/sikh573-shamla');n=int(sys.argv[1]);folder=d/f'c{n}-fit'
def read(p):return json.loads(Path(p).read_text())
def put(p,data):p.write_text(json.dumps(data,indent=2)+'\n')
def bind(p):return dict(path=str(p),sha256=hashlib.sha256(Path(p).read_bytes()).hexdigest())
def check(b):assert bind(b['path'])==b
tech=read(folder/'technical.json');check(tech['native'])
for frame in tech['frames'].values():check(frame)
builder=read(folder/'builder-review.json');judge=d/f'c{n}-complete-references'
if not (judge/'independent/receipt.json').exists():judge=folder
critic=read(judge/'independent/receipt.json')
verdict=read(judge/'independent/raw.json')['result']['outcome_review517']
evidence=Path(tech['native']['path']).parent/'patch-evidence.json'
metrics=read(evidence)['dimensions'];width=read(folder/'silhouette.json')
assert builder['candidate']['artifacts']['native']==tech['native']
closed=all(x['status']=='PASS' for x in builder['checks']) and critic['visual_verdict']=='PASS' and verdict['status']=='PASS'
control=Path('.runtime/factory-native')/'sikh552-rider-face-turban-c307-meridians568-covered'/'frame.png'
def rgb(p):return np.asarray(Image.open(p).convert('RGB'),dtype=float)
old=rgb(control);new=rgb(tech['frames']['covered']['path'])
regions={}
for name,box in [('crown',(176,26,568,302)),('covered_face',(255,412,449,470))]:
    x,y,r,b=box;delta=abs(old[y:b,x:r]-new[y:b,x:r])
    regions[name]=dict(mean_rgb_pixel_difference=round(float(delta.mean()),3),max_rgb_pixel_difference=int(delta.max()))
report=dict(revision=n,scope='Visible released shoulder fitting on the neutral tailor form.',released_still_cleared=closed,
    native=tech['native'],positive_reference=bind(d/'references.md'),front=bind(folder/'director-front.jpg'),
    builder=bind(folder/'builder-review.json'),critic=bind(judge/'independent/receipt.json'),critic_observation=verdict['observation'],
    matched_endpoint_pixels=regions,matched_frontal_width=width,free_edge_native_units={k:metrics[k+'_breadths'][-1] for k in ('released','covered')},
    next_unit='Re-pattern the opposite-ear tuck to store the released material in folds; check warp and weft throughout the uncover and test the actual rider costume.',moving_cloth='HELD')
put(folder/'scoped-result.json',report)
# The wider pilot gate must withhold full costume/motion readiness.
packet=read('.runtime/knowledge-pilot213/shamla573.json')
checks=[]
for r in packet['obligations']:
    if r['id'] in {'sikh_cloth','au_deformation','motion','au_contact','posed_interface528'}:
        checks.append(dict(id=r['id'],kind=r['check_kind'],status='FAIL',observation='The released and covered terminal edge lengths disagree. Shoulder support belongs to the fitting form.',action_taken='Withhold moving-cloth and final costumed-actor qualification.',evidence=[bind(evidence)]))
review=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='A convincing released silhouette may conceal an invalid material transition.',observation='Compared native width along the hem in both shape keys.',response='Retain static judgments separately from animation.',result='observed')],adjacent_regressions='Compared C307 and current wrapped state at the identical camera and inspected shoulder profile.',stopping_reason='Full costume readiness requires a new tuck and motion proof.')
gate=knowledge.check_review(root,packet,review);assert not gate['ready_for_review']
put(folder/'full-costume-gate.json',gate)
print('released',closed,'covered controls',regions,'width',width['lower_width_in_crowns'])
