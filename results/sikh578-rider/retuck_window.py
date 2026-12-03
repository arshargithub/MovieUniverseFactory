"""Retire the proxy-ear fit, preserving the accepted coat and remaining parent grant."""
from pathlib import Path
import sys
sys.argv[1:]=['definitions']
import cloth
from movie_factory import ordered_units555
from movie_factory.adapters.blender import sikh_rider_loft as loft
p=cloth.p;D=cloth.D;task=p.TASK
with p.scope():
    c=p.c;s=c.state(task);assert s['cycle']==377
    rep=D/'c377-shamla/independent/receipt.json'
    now=c.governance_status(task)['checkpoint']
    if now.get('window')=='sikh578-mounted-settling':
        c.governance(task,'checkpoint_close',dict(window=now['window'],review=p.bind(rep)),'mounted578-judge-377')
    report=D/'retire-proxy.json'
    p.write(report,dict(task=task,cycle=377,reason='method_stop',source=p.bind(rep),shoulder=p.bind(D/'seated-bearing-377.json'),observation='The existing fit reaches actual shoulder contact without garment intersections. At the opposite ear the old end is 12–14 mm outside the actual latest crown at the measured section. The old temple proxy is not a receiving surface.',next='Keep the shoulder result. Rethread the same end between measured native crown and current temple. Preserve the visible crown and require real seating and face clearance.'))
    mode='measured-current-crown-pocket'
    if c.governance_status(task)['checkpoint']['action']=='investment_review':
        c.governance(task,'checkpoint_investment',dict(review=p.bind(report),method='fixed-material-on-qualified-seated-coat',decision='pivot'),'sikh578-pocket-investment')
    reg=Path('docs/knowledge/checkpoints/reallocations.json');table=p.load(reg)
    item=dict(table['outer578'],after='mounted578-judge-377',disposition=p.bind(report),method=mode,recipe=dict(edits=[loft.RETHREAD_EDIT]),limit=5,total_limit=15)
    table['pocket578']=item;p.write(reg,table)
    c.governance(task,'checkpoint_reallocate',dict(registry=p.bind(reg),entry='pocket578'),'sikh578-current-pocket')
    wp=D/'pocket-window.json';w=p.load(D/'mounted-cloth-settling.json')
    w.update(responds_to=item['after'],hypothesis='The predecessor verified the inverse surface and therefore allowed a false tuck. The actual receiving space above the ear may admit a flattened tangential fold without changing the approved crown.',discriminating_test='Measure the current head, hem and crown surfaces. Check entry from below, outer brim occlusion, distal layer thickness, and the visible lower face. Contact and cloth self-intersection are distinct from appearance. Preserve the recovered shoulder.')
    p.write(wp,w)
    c.governance(task,'checkpoint_open',dict(method=mode,limit=5,plan=p.bind(wp)),'sikh578-pocket-first')
    recipe=dict(operation='nihang_patch',edits=[loft.RETHREAD_EDIT],frame=310,**p.rh.PROFILE)
    ordered_units555.register_method(c,task,'fixed_width_shamla',recipe,'sikh578-pocket-first','sikh578-pocket-bind')
