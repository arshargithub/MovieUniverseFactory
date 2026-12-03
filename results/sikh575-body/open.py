import sys
from pathlib import Path
sys.path.insert(0,'results/sikh574-cloth');sys.argv[1:]=['definitions']
import fit_native as f
p=f.p;d=Path('results/sikh575-body')
with p.scope():
    prior=p.load(f.D/'window.json')
    prior.update(responds_to='shamla574-judge-326',hypothesis='The turn of the falling cloth requires the actual seated shoulder. A real articulated donor replaces the narrow upright stand, and lengthwise gravity consumes the excess at the hem.',discriminating_test='Place the same head and single material edge on a free rigged body in the handlebar posture. Check the contact and full released profile along with measured reach and the covered reverse side.',coverage=['both seated shoulders','neck junction','crossed garment and belt','released shoulder and rear','tucked far ear','both handlebar reaches'])
    p.write(d/'window.json',prior)
    p.c.governance(p.TASK,'checkpoint_open',dict(method='material-pattern-on-collar',limit=6,plan=p.bind(d/'window.json')),'shamla575-seated-donor')
    if p.c.state(p.TASK)['cycle']==326:p.c.revise(p.TASK,f.stages(*f.args)['STRATEGIZING']['brief'],p.bind(d/'director.txt'),prior['discriminating_test'],'shamla575-body-revision')
