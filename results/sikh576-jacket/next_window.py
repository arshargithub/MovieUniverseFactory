"""Start the second authorized window only on a closed, failed garment proof."""
from pathlib import Path
import sys
n=int(sys.argv[1]);reason=sys.argv[2]
sys.path.insert(0,'results/sikh565-crown')
import produce as p
d=Path('results/sikh576-jacket')
with p.scope():
    c=p.c;task=p.TASK
    st=c.governance_status(task)['checkpoint']
    assert c.state(task)['cycle']==n and st['action']=='select_window',st
    w=p.load(d/'window.json')
    w.update(responds_to=f'jacket576-judge-{n}',hypothesis=reason,discriminating_test='Compare the unbroken donor shirt at bars and far ear; inspect the continuous leather loop from both sides and check the seated collar at full size.',falsifier='An open upper arm, floating leather return, hidden tuck landmark or broken collar holds the proof.',coverage=['actual approach','actual reach','opposite and behind shoulder and ear'])
    window=d/f'window-after-{n}.json';p.write(window,w)
    c.governance(task,'checkpoint_open',dict(method='skinned-garment-on-riding-rig',limit=5,plan=p.bind(window)),f'jacket576-window-after-{n}')
