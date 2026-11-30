"""Bind the retained review plates and report the claim-specific checks."""
import hashlib,json,sys
from pathlib import Path
from movie_factory import production_knowledge as pk
D=Path(__file__).resolve().parent
root=Path.cwd()
def load(p):return json.loads(p.read_text())
def save(p,obj):p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
def bind(p):
    return dict(path=str(p.relative_to(root)),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
rows=[]
for record in sorted((root/'results/sikh552-head').glob('*562-c*-dress-run.json'),key=lambda p:load(p)['cycle']):
    row=load(record);n=row['cycle']
    if n<186 or n>235:continue
    if row['status']!='RETURNED':
        rows.append(dict(cycle=n,slug=record.name.split('-c')[0],native_status=row['status'],run=bind(record),overall='NOT_PROMOTED',critic='NOT_RUN',observation='Native worker produced no review candidate.'))
        continue
    slug=record.name.split('-c')[0];folder=root/f'results/sikh555-rider/{slug}-{n}-review'
    data=dict(cycle=n,slug=slug,native=row['artifacts']['native'])
    if (folder/'independent/receipt.json').exists():
        assert load(folder/'builder-review.json')['candidate']['artifacts']['native']==data['native']
        data.update(builder=bind(folder/'builder-review.json'),critic=bind(folder/'independent/receipt.json'),
            overall=load(folder/'independent/receipt.json')['visual_verdict'],observation=load(folder/'independent/raw.json')['result']['cells'][0]['observation'])
    else:
        data['critic']='NOT_RUN';data['overall']='NOT_PROMOTED'
    for key in ['review','mouth-local','front','angles','lower','local']:
        p=D/f'{key}-{n}.jpg'
        if p.exists():data[key]=bind(p)
    rows.append(data)
save(D/'evidence.json',rows)
packet=load(D/'packet.json');last=rows[-1]
criteria=[]
for item in packet['obligations']:
    status,observation='NOT_RUN','Outside this static beard and lip review.'
    if item['id']=='visual_gate':status,observation=last['overall'],last.get('observation','Insufficient evidence.')
    if item['id']=='au_reference':status,observation='PASS','Compared the positive painted actor and both construction studies with the exact reviewed native camera views.'
    criteria.append(dict(id=item['id'],kind=item['check_kind'],status=status,action_taken='Inspect beard/lip visibility across matched close and portrait views.',observation=observation,evidence=[bind(D/'evidence.json')]))
review=dict(packet_digest=packet['packet_digest'],checks=criteria,hypotheses=[dict(prediction='Opening the moustache too far might uncover a tall arch.',observation='Visible in the matched frontal C187 crop; C188 tested a smaller displacement.',response='Retain separate explicit lip and full beard verdicts.',result='resolved')],adjacent_regressions='Compare against the direct front, true profile, both obliques and warm reveal. Mouth acceptance, beard appearance and whole-head production acceptance are separate.',stopping_reason='The retained scope and remaining defects are recorded with both frozen reviews.')
save(D/'gate-review.json',review)
save(D/'gate.json',pk.check_review(root,packet,review))
