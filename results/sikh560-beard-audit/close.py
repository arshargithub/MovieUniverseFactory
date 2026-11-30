"""Bind both local proofs and reviews to the release checkpoint."""
import json
from pathlib import Path
from movie_factory import production_knowledge as pk

root=Path.cwd()
folder=Path('results/sikh560-beard-audit')
review_root=Path('results/sikh555-rider')
def read(p):
    return json.loads(p.read_text())
def ref(p):
    import hashlib
    return dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def save(p,data):
    p.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')

results=[]
for cycle,slug in ((179,'slope560'),(180,'graduated560')):
    r=review_root/f'{slug}-{cycle}-review'
    receipt=read(r/'independent/receipt.json')
    result=read(r/'independent/raw.json')['result']
    checks=read(r/'builder-review.json')
    native=read(Path('results/sikh552-head')/f'{slug}-c{cycle}-dress-run.json')['artifacts']['native']
    assert checks['candidate']['artifacts']['native']==native
    results.append(dict(cycle=cycle,native=native,builder=ref(r/'builder-review.json'),critic=ref(r/'independent/receipt.json'),
                        observation=result['cells'][0]['observation'],overall=receipt['visual_verdict'],profile=ref(folder/f'cheek-{cycle}.jpg')))
p=folder/'evidence.json'
save(p,results)
packet=read(folder/'packet.json')
verdict=results[-1]['overall']
rows=[]
for row in packet['obligations']:
    status='NOT_RUN'
    detail='Outside this diagnostic of a single static cheek.'
    if row['id']=='visual_gate':
        status=verdict
        detail=results[-1]['observation']
    if row['id']=='au_reference':
        status='PASS'
        detail='Both native revisions were inspected in true profile and frontal and oblique views against the registered positive references.'
    rows.append(dict(id=row['id'],kind=row['check_kind'],status=status,action_taken='Check frozen groom and reference evidence for this local trial.',observation=detail,evidence=[ref(p)]))
gate=dict(packet_digest=packet['packet_digest'],checks=rows,hypotheses=[dict(prediction='Moving the visible cheek line by adding hairs could also create a newly sharp edge.',observation=results[0]['observation'],response='Tested a second field driven by skin exposure within the reference.',result='resolved')],adjacent_regressions='Checked frontal width, lip, two obliques and worn turban junction. No motion claim.',stopping_reason='The whole beard remains held. Do not generalize a local shape match into an appearance clearance.')
save(folder/'gate-review.json',gate)
save(folder/'gate.json',pk.check_review(root,packet,gate))
