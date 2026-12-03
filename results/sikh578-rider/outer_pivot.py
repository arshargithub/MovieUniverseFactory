"""Reallocate the retired single-garment trial to a separate sleeveless outer wrap."""
from pathlib import Path
import sys
sys.path.insert(0,'results/sikh577-drape')
sys.argv[1:]=['definitions']
import work
p=work.p;c=p.c;d=work.D;task=p.TASK;method='sleeveless-outer-wrap-over-complete-tunic'
with p.scope():
    state=c.state(task);assert state['cycle']==362
    evidence=d/'c362-matched/independent/receipt.json'
    report=d/'investment-362.json'
    p.write(report,dict(remaining_work='Complete the shoulder as the shamla landing surface.',observed_rate='C362 has a credible inner coat; the independent critic passed its suitability. Builder still observes an absent outer hanging edge in the lit close-up.',alternative='Keep the pressed-seam undercoat. Cut a separate, sleeveless overgarment whose armhole is carried by the chest, with the leather outside both.',opportunity_cost='Further sculpting the same joined seam would trade back and forth between a projecting flap and a one-layer shirt.',previous=p.bind(evidence),builder=p.bind(d/'c362/findings.json')))
    if c.governance_status(task)['checkpoint']['action']=='investment_review':
        c.governance(task,'checkpoint_investment',dict(review=p.bind(report),method='continuous-pattern-to-motorcycle-poses',decision='pivot'),'outer578-investment')
    reg=Path('docs/knowledge/checkpoints/reallocations.json')
    disposition=d/'retire-362.json'
    p.write(disposition,dict(task=task,cycle=362,reason='method_stop',source=p.bind(report)))
    table=p.load(reg);prev=table['sewn577']
    item=dict(prev,after='drape577-judge-362',disposition=p.bind(disposition),method=method,recipe=dict(edits=[work.loft.LAYER_EDIT]),limit=5,total_limit=15)
    table['outer578']=item;p.write(reg,table)
    c.governance(task,'checkpoint_reallocate',dict(registry=p.bind(reg),entry='outer578'),'outer578-pivot')
    window=p.load(d/'sewn-window.json');window.update(responds_to=item['after'],hypothesis=report and 'A separate outer layer can hang over the sleeve without deforming its armhole.',falsifier='A projecting cap, loss of the sleeved underlayer, interpenetration or distortion of the bandolier at the bars, middle or ear.')
    wp=d/'outer-window.json';p.write(wp,window)
    c.governance(task,'checkpoint_open',dict(method=method,limit=5,plan=p.bind(wp)),'outer578-first')
    work.f.units.register_method(c,task,'seated_jacket',dict(operation='nihang_patch',edits=[work.loft.LAYER_EDIT],frame=310,**p.rh.PROFILE),'outer578-first','outer578-bind')
