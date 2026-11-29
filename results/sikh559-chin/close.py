"""Record the width-preserving trial and the independent review on the same asset."""
import hashlib
import json
from pathlib import Path

from movie_factory import production_knowledge as pk

root=Path.cwd()
out=Path('results/sikh559-chin')
import sys
slug,cycle=sys.argv[1],int(sys.argv[2])
review=Path('results/sikh555-rider')/f'{slug}-{cycle}-review'

def read(p):
    return json.loads(p.read_text())

def write(p,v):
    p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')

def ref(p):
    return dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())

critic=read(review/'independent/raw.json')['result']
native=read(Path('results/sikh552-head')/f'{slug}-c{cycle}-dress-run.json')['artifacts']['native']
assert read(review/'builder-review.json')['candidate']['artifacts']['native']==native
result=dict(native=native,source='C174',reference='Original painting and registered profile study',
            scope='Exposed rider static chin and hanging beard, frontal width held',
            measures=read(out/f'measures-{cycle}.json'),failed_trial=ref(out/'measures-175.json'),
            builder=ref(review/'builder-review.json'),critic=ref(review/'independent/receipt.json'),
            critic_observation=critic['cells'][0]['observation'],
            whole_verdict=read(review/'independent/receipt.json')['visual_verdict'],
            disposition=(out/'disposition.md').read_text())
result_file=out/f'result-{cycle}.json'
write(result_file,result)
packet=read(out/'packet.json')
checks=[]
for row in packet['obligations']:
    status='NOT_RUN'
    obs='This narrow static proof does not qualify the complete character or its movement.'
    if row['id']=='visual_gate':
        status='FAIL'
        obs=result['critic_observation']
    if row['id']=='au_reference':
        status='PASS'
        obs='Inspected the actual exposed rider against the approved oblique painting and true side study. Registered native closeups and measured signed profile differences.'
    checks.append(dict(id=row['id'],kind=row['check_kind'],status=status,
                       action_taken='Check the chin trial against the named scope.',observation=obs,evidence=[ref(result_file)]))
gate=dict(packet_digest=packet['packet_digest'],checks=checks,
          hypotheses=[dict(prediction='Pulling roots back could expose the chin through the central beard.',observation='C175 exposed a large disconnected patch.',response='Rejected C175 and rebuilt C176 from C174 with the roots frozen.',result='resolved')],
          adjacent_regressions='Check native front width, frontal skin patch, warm reveal, both obliques and the profile. Retain ear/nose limitations separately.',
          stopping_reason='Bounded shape trial ended; do not authorize a complete groom from a profile metric.')
write(out/'gate-review.json',gate)
write(out/'gate.json',pk.check_review(root,packet,gate))
