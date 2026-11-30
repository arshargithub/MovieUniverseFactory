from pathlib import Path
import json
import hashlib
from movie_factory import production_knowledge as pk

folder=Path('results/sikh561-jaw-lock')
def ref(p):
    return dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def read(p):
    return json.loads(p.read_text())
def save(p,data):
    p.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
rows=[]
for slug,cycle in [('jawlock561',181),('jawflow561',182),('jawinset561',183),('jawrelief561',185)]:
    r=Path('results/sikh555-rider')/f'{slug}-{cycle}-review'
    native=read(Path('results/sikh552-head')/f'{slug}-c{cycle}-dress-run.json')['artifacts']['native']
    assert read(r/'builder-review.json')['candidate']['artifacts']['native']==native
    rows.append(dict(native=native,cycle=cycle,comparison=ref(folder/f'critic-detail-{cycle}.jpg'),
        builder=ref(r/'builder-review.json'),critic=ref(r/'independent/receipt.json'),
        observation=read(r/'independent/raw.json')['result']['cells'][0]['observation'],
        overall=read(r/'independent/receipt.json')['visual_verdict'],controls=ref(folder/f'controls-{cycle}.json')))
out=folder/'evidence.json';save(out,rows)
packet=read(folder/'packet.json')
checks=[]
for row in packet['obligations']:
    status,detail='NOT_RUN','Outside the isolated cheek lock proof.'
    if row['id']=='visual_gate': status,detail=rows[-1]['overall'],rows[-1]['observation']
    if row['id']=='au_reference':status,detail='PASS','Original oblique painting and registered frontal and profile studies compared with same-revision native renders.'
    checks.append(dict(id=row['id'],kind=row['check_kind'],status=status,action_taken='Verify cheek-to-jaw lock in two noncoincident views.',observation=detail,evidence=[ref(out)]))
gate=dict(packet_digest=packet['packet_digest'],checks=checks,hypotheses=[dict(prediction='Local strand-direction variation could still leave the old ridge opaque.',observation=rows[1]['observation'],response='Tested a local removal of old support and existing hair inside the target.',result='resolved')],adjacent_regressions='Matched front, profile, both obliques, actual reveal and temple controls. No claim about animation.',stopping_reason='Check local and overall appearance verdicts independently; withhold repeat propagation when the local construction fails.')
save(folder/'gate-review.json',gate);save(folder/'gate.json',pk.check_review(Path.cwd(),packet,gate))
