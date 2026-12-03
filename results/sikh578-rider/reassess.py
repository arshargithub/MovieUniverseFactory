from pathlib import Path
import cloth
p=cloth.p;D=cloth.D
with p.scope():
 c=p.c;s=c.state(p.TASK);assert s['cycle']==371
 w=c.governance_status(p.TASK)['checkpoint']
 if w['window']=='sikh578-mounted-first':
    c.governance(p.TASK,'checkpoint_close',dict(window=w['window'],review=p.bind(D/'c371-shamla/independent/receipt.json')),'mounted578-judge-371')
 w=c.governance_status(p.TASK)['checkpoint']
 print(w)
