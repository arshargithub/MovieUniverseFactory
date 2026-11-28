from pathlib import Path
from contextlib import closing
import json,sqlite3
from fit import *
from movie_factory import output_review485 as eyes
from movie_factory.experiment_ledger import Ledger,union,timestamp
from learning_review import run as review_learnings

if __name__=='__main__':
    with scope():
        d=OUT/'jaw-19-junction';src=OUT/'jaw-19';native=load(d/'technical.json')['native'];imp=Path('asset-library/characters/sikh-rider/head/rider-head-and-pagg-c19.blend');assert bind(imp)['sha256']==native['sha256']
        review_learnings(d);rsp=bind(d/'independent/raw.json');r=load(rsp['path'])['result'];receipt=load(d/'independent/receipt.json');w=r['outcome_review517'];q=load(d/'independent-input.json');assert receipt['visual_verdict']=='FAIL';state=c.state(TASK);g=c.governance_status(TASK)
        own='The construction views establish the same crown at the nape and a physical tuck in a local section. The native face keeps the heavy brow and long bridge. In the obliques, the lower beard still has a blunt edge and the transition from cheek skin to growth is too abrupt. Withhold protagonist acceptance.'
        report=dict(task=TASK,cycle=state['cycle'],asset_cycle=19,candidate=q['candidate'],internal=dict(status='PARTIAL',observation=own,report=bind(d/'builder-review.json')),independent=dict(status='FAIL',verdicts={k:v['status'] for k,v in eyes.cell_rows(r).items()},scope=receipt['domain'],observation=w['observation'],wider=w,response=rsp),independent_critic_request=receipt['request'],independent_receipt='observations',independent_response=rsp,builder=bind(d/'builder-review.json'),production_approved=False)
        proof=save('review-result.json',report);info=dict(task=TASK,review_cycle=20,retained_native=bind(imp),source=native,native_cycle=19,used=20,unused=80,visible=bind(src/'rider-front-and-back.jpg'),cutaway=bind(d/'assembled-ear-section.jpg'),builder=own,critic=w['observation'],previous_reader=bind(src/'independent/raw.json'),open=['Cheek root transition and blunt lower beard','The covered tip is locally sampled; full fitted path and release in motion are unqualified.'],failed_alternative=bind('.runtime/factory-native/sikh552-rider-face-turban-c20-locks-dress/worker-status.json'),status='METHOD_STOP; DEVELOPMENT ASSET; NO ARTISTIC PROMOTION',next='One bounded beard-replacement proof, native cheek-rooted wavy locks and a thin interior; the existing photographic face, eyes, crown and tuck stay fixed. On the uncovered front, both obliques and profile, require a naturally thinning skin edge and a broad uneven silhouette with gaps between the lowest curls. On the covered control require clear skin, cloth and all groom layers throughout the mask region. Stop if the replacement misses these tests.')
        scoped=save('retained-outcome.json',info);handoff=c.handoff438(TASK,'method_stop',dict(pass_review_summary=proof,scoped_proof=scoped,full_gate=bind(d/'learning-gate.json')),TASK+'-end-method20');save('handoff.json',handoff)
    con=sqlite3.connect('file:.runtime/factory-entry.sqlite3?mode=ro',uri=True)
    records={}
    for ident,utc in con.execute("SELECT event_id,utc FROM events WHERE task=? AND (event_id LIKE 'native-acquire:%' OR event_id LIKE 'native-release:%') ORDER BY seq",(TASK,)):
        op,j=ident.split(':',1);records.setdefault(j,{})['start' if op=='native-acquire' else 'end']=utc
    con.close();pairs={j:v for j,v in records.items() if len(v)==2};times=union([(timestamp(v['start']),timestamp(v['end'])) for v in pairs.values()]);lease=save('operating-leases.json',dict(paired=pairs,unpaired={j:v for j,v in records.items() if len(v)!=2},native_lease_seconds=sum(b-a for a,b in times),limits='Includes local startup, save and verification overhead. Agent-only, director-idle and unrelated time are unmeasured.'))
    ledger=Ledger(Path('.runtime/experiment-ops.sqlite3'))
    for j,t in pairs.items():
        for suffix,name,key in [('start','job_started','start'),('end','job_completed','end')]:
            ledger.append(dict(event_id='rider552-lease-'+j+'-'+suffix,event_type=name,utc=t[key],experiment_id='SERIES01-SIKH-RIDER',episode_id='head552',task_id=TASK,phase='native_heavy_job_lease',job_id=j,evidence_ref=lease))
    print('Captured',len(pairs),'native lease pairs.')
