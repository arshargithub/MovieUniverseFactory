"""Spend the second fold window on the shared cut that the visual endpoint study could not establish."""
from pathlib import Path
import cloth
from movie_factory import ordered_units555
p=cloth.p;D=cloth.D
with p.scope():
    c=p.c;s=c.state(p.TASK);assert s['cycle']==392
    status=lambda:c.governance_status(p.TASK)['checkpoint']
    rc=D/'c392-shamla/independent/receipt.json'
    if not rc.exists():rc=D/'c392-shamla/early-screen.json'
    if status()['window']=='sikh578-fall-first':
        c.governance(p.TASK,'checkpoint_close',dict(window='sikh578-fall-first',review=p.bind(rc)),'fall578-judge392')
    decision=D/'fall-investment392.json'
    evidence=[p.bind(rc),p.bind(D/'c392-shamla/technical.json'),p.bind(D/'woven-metric-controls.npz')]
    p.write(decision,dict(evidence=evidence,remaining_work='One same-cut wearable endpoint, passing complete native garment and groom clearance and the film and photographic silhouettes.',observed_rate='Released cotton now bears on consecutive posed shoulder courses and all five costume surfaces are clear. Source and receiving turban geometry is clear in both states. Thirty-six residual hair intersections, the long beard and the projected masked cheek still block the shot. Independent endpoints have substantially unequal longitudinal measurements.',alternative='Settle both poses in native cloth dynamics from the exact same 18 by 43.4 cm rectangle. Test whether friction and self-contact can preserve a plausible cut without losing the shot features. This adds new physics evidence rather than varying visual control points.',opportunity_cost='Limit this window to four slots. Reject a superficially better pose that stretches or intersects. If the solver cannot reconcile the free beard and the masked design, quantify whether a different masked-only groom or reveal is a material design choice.'))
    if status()['action']=='investment_review':
        c.governance(p.TASK,'checkpoint_investment',dict(review=p.bind(decision),method='cut-and-fold-supported-voile',decision='keep'),'fall578-invest392')
    wp=D/'fall-window393.json';w=p.load(D/'fall-window.json');w.update(responds_to='fall578-judge392',hypothesis='Native cloth settling on the same physical rectangle can remove the manual meridian length mismatch.',discriminating_test='Hold the crop, material, shoulder and turban fittings fixed. Test cloth solve, tissue/groom collision, unequal lengths, self-crossings and the two references.')
    p.write(wp,w)
    c.governance(p.TASK,'checkpoint_open',dict(method='cut-and-fold-supported-voile',limit=4,plan=p.bind(wp)),'fall578-measured-material')
    ordered_units555.register_method(c,p.TASK,'fixed_width_shamla',p.load(D/'mounted-handoff.json')['recipe']|dict(edits=[cloth.loft.FALL_EDIT]),'fall578-measured-material','fall578-bind392')
