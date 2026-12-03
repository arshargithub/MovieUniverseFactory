"""Close the two-ended fitting study. Keep its geometry as a constraint for a new cut."""
import sys
from pathlib import Path
import cloth
from movie_factory import ordered_units555
p=cloth.p;D=cloth.D
if __name__=='__main__':
    with p.scope():
        c=p.c;task=p.TASK;now=lambda:c.governance_status(task)['checkpoint']
        assert c.state(task)['cycle']==388
        review=p.bind(D/'c388-shamla/independent/receipt.json')
        if now().get('window')=='temple578-second':
            c.governance(task,'checkpoint_close',dict(window='temple578-second',review=review),'pocket578-judge388')
        name='cut-and-fold-supported-voile'
        plan=D/'fall-reallocation.json'
        p.write(plan,dict(task=task,cycle=388,source=review,reason='method_stop',observed_rate='The measured crown method solved both static ear crossings and the full strip width. The photographic fall has not cleared either review after two windows. Remaining film-visible defects cannot be repaired by moving the ear attachment.',remaining_work='Lay a textile across the shoulder and face with independently visible returned folds, and reconcile the actual material length in both arrangements.',alternative='Rebuild the broad panels from garment and head sections. Freeze both correct ear fittings. Measure all yarns rather than borrowing width to make the lower face appear covered.',opportunity_cost='One matched proof of this alternative before any motion or scene assembly. If it cannot produce the fall and maintain a plausible flat cut, compare a replacement garment construction and shot-specific alternatives.'))
        if now()['action']=='investment_review':
            c.governance(task,'checkpoint_investment',dict(review=p.bind(plan),method='measured-current-crown-pocket',decision='pivot'),'sikh578-close-ear-investment')
        reg=Path('docs/knowledge/checkpoints/reallocations.json');table=p.load(reg)
        item=dict(table['pocket578'],after='pocket578-judge388',disposition=p.bind(plan),method=name,recipe=dict(edits=[cloth.loft.FALL_EDIT]),limit=4,total_limit=8)
        table['fall578']=item;p.write(reg,table)
        c.governance(task,'checkpoint_reallocate',dict(registry=p.bind(reg),entry='fall578'),'sikh578-develop-fall')
        wp=D/'fall-window.json';w=p.load(D/'pocket-window.json')
        w.update(responds_to=item['after'],hypothesis='The sewn and tucked interfaces can remain fixed while longitudinal voile folds are laid in the plane normal to shoulder travel. A one-piece cut must supply enough length as well as width.',discriminating_test='Compare equal-scale photograph, worn side and back, measure self/body/gear intersections and longitudinal distances in both states. Plausible appearance alone does not qualify the cloth for moving uncover.')
        p.write(wp,w)
        c.governance(task,'checkpoint_open',dict(method=name,limit=4,plan=p.bind(wp)),'sikh578-fall-first')
        ordered_units555.register_method(c,task,'fixed_width_shamla',p.load(D/'mounted-handoff.json')['recipe']|dict(edits=[cloth.loft.FALL_EDIT]),'sikh578-fall-first','sikh578-fall-bind')
