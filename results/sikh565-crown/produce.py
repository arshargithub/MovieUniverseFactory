import sys
from pathlib import Path
sys.path.insert(0,'results/sikh564-crown')
import run as crown_plan
from run import *
import fit
here=Path('results/sikh565-crown')
auth=bind(here/'director.txt')
native=load(OUT/'quarters564-c229-dress-run.json')['artifacts']['native']
target='The fitted indigo turban has the painted portrait’s angular brow-forward crest, long downward rear slope and close temple taper. The opposed turns frame a muted slender undercloth which sits on the brow. The opposite quarter, rear seam and covered state retain a credible continuous wrap.'
cells={'source':(310,'Front crossed planes and temple taper'), 'portrait_form':(311,'Low forward crest and descending rear outline versus original'), 'opposite_form':(312,'Oblique form and uninterrupted courses'), 'brow':(310,'Ochre fabric prominence and brow contact')}
desc='Fit crown sections to registered front and original portrait silhouettes. Preserve the folded lower hem and the released panel. Compress and tone the warm cloth to seat it against the brow.'
def stages(*args):
    spec=crown_plan.stages(*args);b=spec['STRATEGIZING']['brief']
    b.update(intent=target,audience_result=target,scope='Outer crown from temples to crest, undercloth and attachment in both wearing states.',early_proof='Original matched to native portrait on eye and nose anchors; both other quarters and front, then rear and covered controls.')
    b['requirements'][0]['criterion']=target
    unit=b['work_unit'];unit.update(primary_outcome=target,allowed_domains=['upper crown envelope','forehead undercloth atlas'])
    unit['positive_criteria'][0].update(reference_feature=target,failure='Domed crest, raised back volume, round front, shelf, skin breaks or pale forehead patch.')
    criterion=b['production_contract397']['criteria'][0]
    criterion.update(anchor=target,cells=list(cells),invalidation='A bulb in the matched portrait or its opposite, prominent undercloth, scalp breakthrough or a separated hem.')
    b['quality511']['evidence_conditions'][CRIT]={k:[dict(subject=label,frame=f,engine='CYCLES',view=rh.VIEW,width=768,height=768,samples=16)] for k,(f,label) in cells.items()}
    l=b['learning_transfer517']['derivations'][0]
    l.update(influence_regions=['crest and back slope','both temple outlines','forehead cloth against skin','rear wrap and free end'],observable_target=target,mechanism=desc,applicability='Fit the form against the governing source in its own camera; inspect the reverse as an inferred design.',failure_probe='A smooth, evenly wound dome passes local seam criteria while missing the hero design.')
    for ref in [auth,bind(here/'crest.npy'),bind(here/'cotton.png')]:b['source_bindings'][ref['path']]=ref
    b['parent_package554']['authority']=auth
    b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
    return spec
if __name__=='__main__':
    slug='crest565'
    with scope():
        with closing(c.connect()) as con:
            _,_,clears=ordered_units555.chain(ROOT,con,c.state(TASK))
        if any(r['unit']=='crown' for r in clears):ordered_units555.reopen(c,TASK,'crown',auth,'sikh565-shape-reopen')
        spec=stages(native,change,slug,desc,[319,323]);b=spec['STRATEGIZING']['brief']
        if c.state(TASK)['direction']['intent']!=target:c.revise(TASK,b,auth,desc,'sikh565-crest-brief')
        a=here/'assignment.json'
        if not a.exists():
            assign=load(crown_plan.here/'assignment.json')['assignment'];assign.update(limit=min(4,c.governance_status(TASK)['remaining']),recipes=[pk.digest(load(s['native_recipe']['path'])) for s in spec['STRATEGIZING']['steps']])
            write(a,dict(decision='approve_governance_exception',task=TASK,human_source=auth,assignment=assign,scope=desc))
        c.governance(TASK,'exception',dict(assignment=load(a)['assignment'],authority=bind(a)),'sikh565-crest-assignment')
        articulate.stages_for=stages;articulate.A=here/'director.txt'
        crown_plan.target=target;crown_plan.auth=auth
        articulate.admit_change=admit
        old=fit.admit;fit.admit=lambda:old('sikh565-crest')
        articulate.dispatch_stage(native,change,slug,desc,[319,323])
