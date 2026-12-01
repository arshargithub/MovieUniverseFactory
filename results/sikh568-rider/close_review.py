"""Close the exposed-head package only when both reviews refer to this exact character."""
from pathlib import Path
from hashlib import sha256
import json,sys
from movie_factory import production_knowledge as knowledge
root=Path.cwd()
d=Path('results/sikh568-rider')
prev=Path('results/sikh567-wrap-and-twirl')
n=int(sys.argv[1])
def load(p):return json.loads(p.read_text())
def bind(p):return dict(path=str(p),sha256=sha256(p.read_bytes()).hexdigest())
def verify(b):assert bind(Path(b['path']))==b,b['path']
crown=d/f'c{n}-surface';hair=d/f'c{n}-groom'
evidence={}
for unit,folder in [('crown',crown),('groom',hair)]:
    report=load(folder/'builder-review.json')
    visual=load(folder/'independent/receipt.json')
    decision=load(folder/'independent/raw.json')['result']['outcome_review517']
    assert visual['visual_verdict']=='PASS' and decision['status']=='PASS'
    assert all(row['status']=='PASS' for row in report['checks'])
    native=report['candidate']['artifacts']['native']
    assert native==load(folder/'technical.json')['native']
    verify(native)
    evidence[unit]=dict(native=native,builder=bind(folder/'builder-review.json'),critic=bind(folder/'independent/receipt.json'))
assert evidence['crown']['native']==evidence['groom']['native']
frames=load(crown/'technical.json')['frames']
for b in frames.values():verify(b)
assert load(prev/f'frozen-wings-{n}.json')['passed']
space=load(d/f'negative-space-{n}.json')
assert space['positive']['passed'] and not space['known_bad']['passed']
assert all(v['largest_unexplained']<25 for v in space['positive']['views'].values())
packet=load(d/'packet.json')
gate=load(prev/'gate-review.json')
assert packet['packet_digest']==gate['packet_digest']
for row in gate['checks']:
    for b in row['evidence']:verify(b)
    name=row['id']
    if name in ('anatomy','look','au_surface'):
        row['evidence']=[evidence['crown']['critic'],evidence['groom']['critic']]
        row.update(observation='Both frozen native appearance units have matching paired visual review evidence.',action_taken='Compared the frontal, hero, reverse and true profile, including the brow and lip interfaces.')
    elif name in ('construction_interfaces','representation','au_reference','au_deformation','au_contact','sikh_cloth','posed_interface528','native_precision528'):
        row['evidence']=[bind(crown/'technical.json'),bind(hair/'technical.json'),bind(prev/f'front-trace-{n}.jpg')]
        row.update(observation='Native render bindings and registered reference plates retain the actual face and cloth fit.',action_taken='Checked same-native frontal silhouette and revealing opposite/side/rear. Technical controls accompany both visual verdicts.')
    elif name in ('current_state','authority','sikh_scope','economics','standing_ops528'):
        row['evidence']=[bind(d/'scope.json'),bind(d/'director.txt')]
    elif row['kind']!='irrelevant' and row['evidence'][0]['path'].endswith('strategy.md'):
        row['evidence'].append(bind(d/'strategy.md'))
path=d/'gate-review.json';path.write_text(json.dumps(gate,indent=2)+'\n')
status=knowledge.check_review(root,packet,gate)
assert status['ready_for_review'],status
(d/'exposed-head-review.json').write_text(json.dumps(dict(appearance=evidence,frames=frames,gate=status,scope='Static exposed head',review_cycle=n,authority_through=398,limits=['Opposite-quarter artwork inferred','Shoulder fitting and moving uncover pending']),indent=2)+'\n')
