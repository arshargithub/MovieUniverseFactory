"""Reallocate a retired garment method inside the existing parent grant."""
import sys
sys.argv[1:]=['definitions']
import work
p=work.p;d=work.D;c=p.c;task=p.TASK;method='continuous-pattern-to-motorcycle-poses'
with p.scope():
    state=c.state(task);assert state['cycle']==351
    report=d/'investment-351.json'
    p.write(report,dict(remaining_work='Qualify a coherent jacket on the motorcycle, then fit the shamla to its shoulder.',observed_rate='Zero complete coat clearances in two registered windows. Raising the shoulder blade closed the reaching pit. The separate chest inlet protruded beyond the garment in C351.',alternative='Cut a continuous torso and long sleeves with sewn armholes directly from the free donor joint landmarks in the actual riding poses. Bound the skin insert to the neck opening.',opportunity_cost='More offsets on the retired Boho mesh would postpone both the reveal and the remaining trailer without resolving the source shape.',previous=p.bind(d/'c351-matched/independent/receipt.json')))
    if c.governance_status(task)['checkpoint']['action']=='investment_review':
        c.governance(task,'checkpoint_investment',dict(review=p.bind(report),method='pose-fitted-collar-and-cut-leather',decision='pivot'),'drape577-investment-351')
    reg=work.Path('docs/knowledge/checkpoints/reallocations.json')
    disposition=d/'retire-351.json';p.write(disposition,dict(task=task,cycle=351,reason='method_stop',source=p.bind(report)))
    table=p.load(reg);old=table['drape577']
    item=dict(old,after='drape577-judge-351',disposition=p.bind(disposition),method=method,recipe=dict(edits=[work.loft.SEWN_EDIT]),limit=5,total_limit=15)
    table['sewn577']=item;p.write(reg,table)
    c.governance(task,'checkpoint_reallocate',dict(registry=p.bind(reg),entry='sewn577'),'sewn577-pivot')
    window=p.load(d/'window.json');window.update(responds_to=item['after'],hypothesis='A single continuous cloth shell with common armhole edges will avoid the floating layers and exposed torso of the former jacket. Fold angles and ease should give the chest the broad drape of the illustration.')
    wp=d/'sewn-window.json';p.write(wp,window)
    c.governance(task,'checkpoint_open',dict(method=method,limit=5,plan=p.bind(wp)),'sewn577-first')
    work.f.units.register_method(c,task,'seated_jacket',dict(operation='nihang_patch',edits=[work.loft.SEWN_EDIT],frame=310,**p.rh.PROFILE),'sewn577-first','sewn577-bind')
