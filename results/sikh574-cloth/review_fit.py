from pathlib import Path
import sys,json
sys.path.insert(0,'results/sikh565-crown')
import produce as p
import review
D=Path('results/sikh574-cloth');n=int(sys.argv[1]);folder=D/f'c{n}-pattern'
rows=p.load(folder/'findings.json')
with p.scope():
    state=p.c.state(p.TASK)
    assert state['cycle']==n
    checks=[dict(criterion='two_view_fit',cell=k,status=row[0],observation=row[1],mismatches=[row[1]] if row[0]=='FAIL' else []) for k,row in rows.items()]
    review.D5=D
    review.execute(folder,state,p.load(D/'order.json')['units'][0],'Compared the released panel with the mirrored photograph, plus its shoulder side, rear, covered and reveal controls.',held=any(c['status']!='PASS' for c in checks),checks=checks)
