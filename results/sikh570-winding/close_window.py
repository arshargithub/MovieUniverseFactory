from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
from movie_factory import production_knowledge as pk,native_admission
D=Path('results/sikh570-winding');n=int(sys.argv[1]);folder=D/f'c{n}-winding'
with p.scope():
    c=p.c;task=p.TASK;s=c.state(task)
    assert s['cycle']==n
    b=native_admission.Bridge(c);r=b.runs(s)['front']
    checks=p.load(folder/'findings.json')
    bad=[v['observation'] for v in checks.values() if v['status']=='FAIL']
    critic=p.load(folder/'independent/receipt.json')
    assert critic['visual_verdict']=='FAIL' and bad
    msg=' '.join(bad)
    try:b.review(r['id'])
    except Exception as exc:
        if 'STEP_REVIEW_NOT_RUN' not in str(exc):raise
        b.record_review(task,'front',dict(verdict='FAIL',open_defects=bad,proof_kinds397=[],
            observation=msg,comparison='Frozen native and positive reference compared at the registered front, portrait and reverse.',
            run_digest=pk.digest(r),evidence=r['artifacts'],cycle_disposition=dict(category='art_rejected',observation=msg)))
    window=c.governance_status(task)['checkpoint']['window']
    if window and '--within-window' not in sys.argv:c.governance(task,'checkpoint_close',dict(window=window,review=p.bind(folder/'independent/receipt.json')),f'winding570-judge-{n}')
    print(c.governance_status(task)['checkpoint'])
