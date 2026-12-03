from pathlib import Path
import sys
import cloth
from movie_factory import ordered_units555
p=cloth.p;D=cloth.D
with p.scope():
    c=p.c;s=c.state(p.TASK);assert s['cycle']==383
    g=lambda:c.governance_status(p.TASK)['checkpoint']
    if g()['window']=='sikh578-pocket-first':
        c.governance(p.TASK,'checkpoint_close',dict(window=g()['window'],review=p.bind(D/'c383-shamla/independent/receipt.json')),'temple578-judge383')
    decision=D/'temple-investment-383.json'
    evidence=[p.bind(D/'c381-shamla/independent/receipt.json'),p.bind(D/'c383-shamla/independent/receipt.json'),p.bind(D/'two-sided-fit-384.npz')]
    p.write(decision,dict(evidence=evidence,remaining_work='Physically seat the folded end above the same ear; retain shoulder support and achieve the layered silhouette on release.',observed_rate='The first pocket window restored full material width and eliminated skin intersections but the existing turn crosses the terminal. Five charged slots included technical admission repairs. No shamla promotion.',alternative='Trace a continuous opening along the existing course and fit both skin and shell bounds at once, including triangle interiors. A 3.5 mm higher placement needs only 0.12 mm of additional exterior clearance on the sampled geometry. This is a falsifiable local fit.',opportunity_cost='No additional full-scene or motion renders. Compare exact paired endpoint views and stop investing in this construction if the whole cloth still cannot meet the protected rider or material dimensions. Medium shots must justify the cost.'))
    if g()['action']=='investment_review':
        c.governance(p.TASK,'checkpoint_investment',dict(review=p.bind(decision),method='measured-current-crown-pocket',decision='keep'),'temple578-invest383')
    window=D/'temple-window-384.json';w=p.load(D/'pocket-window.json')
    w.update(responds_to='temple578-judge383',hypothesis='A local rigid packing of the existing width fits above the same ear when both limiting surfaces are enforced simultaneously. Correct the perspective and depth of the overlap instead of moving the ear or raising the whole visible crown.',discriminating_test='Test all three physical interfaces and intended/reverse silhouette. Audit release separately against the photo. Ambiguous or inadequate appearance holds the package.')
    p.write(window,w)
    c.governance(p.TASK,'checkpoint_open',dict(method='measured-current-crown-pocket',limit=5,plan=p.bind(window)),'temple578-second')
    ordered_units555.register_method(c,p.TASK,'fixed_width_shamla',p.load(D/'mounted-handoff.json')['recipe']|dict(edits=[cloth.loft.RETHREAD_EDIT]),'temple578-second','temple578-bind383')
