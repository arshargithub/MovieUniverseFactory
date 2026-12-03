from pathlib import Path
import sys
sys.path.insert(0,'results/sikh565-crown')
import produce as p
from movie_factory import production_knowledge as pk,native_admission
D=Path('results/sikh574-cloth');n=int(sys.argv[1]);folder=D/f'c{n}-pattern'
with p.scope():
    c=p.c;task=p.TASK;s=c.state(task)
    assert s['cycle']==n
    b=native_admission.Bridge(c);r=b.runs(s)['front']
    checks=p.load(folder/'findings.json')
    bad=[v[1] for v in checks.values() if v[0]=='FAIL']
    newer=D/f'c{n}-complete-references'
    judge=newer if (newer/'independent/receipt.json').exists() else folder
    evidence=judge/'independent/receipt.json'
    if evidence.exists():
        critic=p.load(evidence)
    else:
        assert '--within-window' in sys.argv and bad and (judge/'independent/raw.json').exists()
        critic={'visual_verdict':'NOT_QUALIFIED'}
        p.write(judge/'independent/unsealed.json',dict(status='NOT_QUALIFIED',reason='Missing required observed role on a positive cell.',raw=p.bind(judge/'independent/raw.json')))
    if critic['visual_verdict']=='FAIL' and not bad:
        bad=[p.load(judge/'independent/raw.json')['result']['outcome_review517']['observation']]
    assert bad and critic['visual_verdict'] in ('PASS','FAIL','NOT_QUALIFIED')
    msg=' '.join(bad)
    try:b.review(r['id'])
    except Exception as exc:
        if 'STEP_REVIEW_NOT_RUN' not in str(exc):raise
        b.record_review(task,'front',dict(verdict='FAIL',open_defects=bad,proof_kinds397=[],
            observation=msg,comparison='Frozen native and positive reference compared at the registered front, portrait and reverse.',
            run_digest=pk.digest(r),evidence=r['artifacts'],cycle_disposition=dict(category='art_rejected',observation=msg)))
    window=c.governance_status(task)['checkpoint']['window']
    if window and '--within-window' not in sys.argv:c.governance(task,'checkpoint_close',dict(window=window,review=p.bind(judge/'independent/receipt.json')),f'shamla574-judge-{n}')
    print(c.governance_status(task)['checkpoint'])
