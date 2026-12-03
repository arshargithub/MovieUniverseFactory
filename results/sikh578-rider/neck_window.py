"""Retire endpoint sculpting and test wardrobe draping against a dressed neck form."""
from pathlib import Path
import cloth
from movie_factory import ordered_units555
p=cloth.p;D=cloth.D
with p.scope():
    c=p.c;task=p.TASK;now=lambda:c.governance_status(task)['checkpoint']
    assert c.state(task)['cycle']==396
    rc=p.bind(D/'c396-shamla/independent/receipt.json')
    if now()['window']=='fall578-measured-material':
        c.governance(task,'checkpoint_close',dict(window=now()['window'],review=rc),'cloth578-close-396')
    method='dress-against-registered-jaw-and-shoulder'
    plan=D/'neck-investment396.json'
    p.write(plan,dict(task=task,cycle=396,source=rc,reason='method_stop',
        observed_rate='Across eight endpoint-cut trials the last returned both wearing states with zero self, gear, head, groom and ear crossings. It fails the actual look. The lower face cloth stands off the neck and the shoulder exit spreads too early. The released grid expands to 22.6 cm at a buckle despite an 18 cm covered panel.',
        remaining_work='Make the same physical strip fit the neck under the drawn chin and open into the folded shoulder silhouette. Preserve the carrier at each ear and exposed actor. Revisit the broad underlying jacket shoulder separately if still shot-blocking.',
        alternative='Register the reference neckline to the mounted eyes and side of crown. Use the measured compressed jaw and neck to dress the lower half onto the smaller neck surface. Seat full-breadth wefts together over the buckle and spread the gathered shoulder toward the hem. The 396 clean endpoints are a control, not evidence that the film design is achieved.',
        opportunity_cost='First proof tests whether placing the actual chin against the traced concavity and turning the shoulder fan change the film read. If it cannot do so, consider the conflicting source costumes explicitly rather than varying the same endpoint controls.',
        evidence=[rc,p.bind(D/'c396-shamla/jacket-control.jpg'),p.bind(D/'arrival-registration-source.jpg'),p.bind(D/'under-chin-panel.npz'),p.bind(D/'common-breadth-release.npz')]))
    if now()['action']=='investment_review':
        c.governance(task,'checkpoint_investment',dict(review=p.bind(plan),method='cut-and-fold-supported-voile',decision='pivot'),'cloth578-invest396')
    reg=Path('docs/knowledge/checkpoints/reallocations.json');table=p.load(reg)
    entry=dict(table['fall578'],after='cloth578-close-396',disposition=p.bind(plan),method=method,recipe=dict(edits=[cloth.loft.NECK_EDIT]),limit=4,total_limit=8)
    table['neck578']=entry;p.write(reg,table)
    c.governance(task,'checkpoint_reallocate',dict(registry=p.bind(reg),entry='neck578'),'cloth578-register-neck')
    w=p.load(D/'fall-window.json');wp=D/'neck-window.json'
    w.update(responds_to=entry['after'],hypothesis='The drawn under-chin concavity and gradual opening on the shoulder can be recovered by fitting orthogonal material courses to a dressed neck form without extending the wefts.',discriminating_test='Use equal-scale face-reference registration, complete worn profile, supported shoulder and exact real material sections in both native wearing states. Verify the same-camera jacket control and the released beard.')
    p.write(wp,w)
    c.governance(task,'checkpoint_open',dict(method=method,limit=4,plan=p.bind(wp)),'cloth578-first-neck')
    ordered_units555.register_method(c,task,'fixed_width_shamla',p.load(D/'mounted-handoff.json')['recipe']|dict(edits=[cloth.loft.NECK_EDIT]),'cloth578-first-neck','cloth578-bind-neck')
