from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
from movie_factory import production_knowledge as pk,native_admission
D=Path('results/sikh578-rider');n=int(sys.argv[1]);folder=D/f'c{n}-shamla'
with p.scope():
    c=p.c;task=p.TASK;s=c.state(task)
    assert s['cycle']==n
    b=native_admission.Bridge(c);r=b.runs(s)['front']
    checks=p.load(folder/'findings.json')
    bad=[v[1] for v in checks.values() if v[0]=='FAIL']
    receipt=folder/'independent/receipt.json'
    if '--critic-inadmissible' in sys.argv:
        raw=folder/'independent/raw.json'
        report=p.load(raw)['result']['outcome_review517']
        assert bad and not receipt.exists() and report['status']=='FAIL'
        screen=dict(status='FAIL',cycle=n,native=r['parent'],reference=p.bind('results/sikh572-shamla/director-photo.jpg'),observations=bad,critic='Overall FAIL. The evidence gate rejected a separate unsupported cell pass. No artistic receipt.',critic_evidence=p.bind(raw))
        p.write(folder/'early-screen.json',screen)
        critic={'visual_verdict':'NOT_QUALIFIED'}
    elif '--first-view' in sys.argv:
        assert bad and not receipt.exists()
        screen=dict(status='FAIL',cycle=n,frame=r['artifacts']['frame'],native=r['parent'],reference= p.bind('results/sikh572-shamla/director-photo.jpg'),observations=bad,critic='NOT_RUN: builder rejected the visible form in the early proof. No clearance.')
        p.write(folder/'early-screen.json',screen)
        critic={'visual_verdict':'NOT_QUALIFIED'}
    else:
        critic=p.load(receipt)
    if critic['visual_verdict']=='FAIL' and not bad:bad=[p.load(folder/'independent/raw.json')['result']['outcome_review517']['observation']]
    assert bad and critic['visual_verdict'] in ('PASS','FAIL','NOT_QUALIFIED')
    msg=' '.join(bad)
    try:b.review(r['id'])
    except Exception as exc:
        if 'STEP_REVIEW_NOT_RUN' not in str(exc):raise
        b.record_review(task,'front',dict(verdict='FAIL',open_defects=bad,proof_kinds397=[],
            observation=msg,comparison='Frozen actual frontal rider against the governing shoulder photograph; this rejection makes no claim of readiness.',
            run_digest=pk.digest(r),evidence=r['artifacts'],cycle_disposition=dict(category='art_rejected',observation=msg)))
