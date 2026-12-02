from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
import review
D=Path('results/sikh570-winding')
n=int(sys.argv[1]);folder=D/f'c{n}-winding'
q=p.load(folder/'independent-input.json')
unit=p.load(D/'order.json')['units'][0]
rows=p.load(folder/'findings.json')
with p.scope():
    state=p.c.state(p.TASK)
    assert state['cycle']==n and set(rows)=={'source','portrait_form','opposite_form','brow'}
    held=any(v['status']!='PASS' for v in rows.values())
    checks=[dict(criterion='two_view_fit',cell=k,**d) for k,d in rows.items()]
    review.D5=D
    review.execute(folder,state,unit,'Measured the exact temple tips and inspected the frozen frontal, portrait, true side, reverse and wearing controls.',held=held,checks=checks)
