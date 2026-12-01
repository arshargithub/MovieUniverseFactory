"""Close the scoped still evidence separately from the broader principal qualification."""
from run import *
slug,n=sys.argv[1:3]
d=here/f'{slug}-{n}-review'
report=load(d/'independent/raw.json')['result']
receipt=load(d/'independent/receipt.json')
evidence=dict(unit='crown',native=load(d/'technical.json')['native'],builder=bind(d/'builder-review.json'),critic=bind(d/'independent/raw.json'),receipt=bind(d/'independent/receipt.json'),geometry=bind(d/'technical.json'),brow=bind(here/'seat564-225-review/technical.json'),face=bind(here/'face-control.json'),comparison=bind(d/'comparison.jpg'),angles=bind(d/'angles.jpg'),wearing=bind(d/'wearing.jpg'),static_verdict=receipt['visual_verdict'],full_head='held',facial_covering='subsequent wardrobe proof')
write(here/'evidence.json',evidence)
checks=[]
packet=load(here/'packet.json')
ob=report['cells'][0]['observation']
for item in packet['obligations']:
    k=item['id']
    if k in {'visual_gate','look','au_reference','au_surface','sikh_cloth'}:status=receipt['visual_verdict'];obs=ob
    elif k in {'posed_interface528','au_contact','native_precision528','versioning','construction_interfaces'}:status='PASS';obs='Same fitted head in all six native views. Measured the physical brow and side fit, terminal displacement and root continuity. Both saved cotton states are preserved.'
    elif k=='anticipation':status='PASS';obs='The initial frontal fix left a dark temple pocket in the obliques. The second pass seated the lower sides and returned the cloth edge underneath.'
    else:status='NOT_RUN';obs='Outside the static crown fit review or not separately qualified.'
    checks.append(dict(id=k,kind=item['check_kind'],status=status,observation=obs,action_taken=f'Compare C{n} at fixed cameras against C222 and the original portrait/turnaround.',evidence=[bind(here/'evidence.json')]))
gate=dict(checks=checks,packet_digest=packet['packet_digest'],hypotheses=[dict(prediction='A global resize would retain the misplaced texture island.',observation='The source atlas contained the mark. Reprojection repaired the course in native renders.',response='Keep the local material correction and seat the lower hem on the fitted skin.',result='resolved')],adjacent_regressions='Frozen head verified. Compare both sides, reverse, warm reveal and covered crown.',stopping_reason='Static crown verdict only. Existing wider character and face-covering holds retain separate dispositions.')
write(here/'gate-review.json',gate);write(here/'gate.json',pk.check_review(ROOT,packet,gate))
