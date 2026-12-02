"""Historical evidence replay and read-only live checkpoint; never updates production history."""
import hashlib,json,math
from pathlib import Path
import sys
from PIL import Image
from movie_factory import progress_checkpoints as cp
from movie_factory import production_governance as gov

ROOT=Path.cwd()
OUT=Path('results/workflow569')
def read(p):return json.loads(Path(p).read_text())
def cite(p):return dict(path=str(p),sha256=hashlib.sha256(Path(p).read_bytes()).hexdigest())
def main():
    task='sikh552-rider-face-turban'
    from contextlib import closing
    import sqlite3
    with closing(sqlite3.connect('file:.runtime/factory-entry.sqlite3?mode=ro',uri=True)) as db:
        current=gov.task_progress(gov.snapshot(db),task)
    events=[]
    def record(cycle,path,verdict,reason):
        events.append(dict(cycle=cycle,source=cite(path),assessment=verdict,reason=reason))
    h=Path('results/horse416')
    for n in (298,299):record(n,h/f'c{n}/PREFLIGHT_REJECTION.md','continue within window','Recorded invalid brush, no retained change.')
    record(300,h/'c300/FORM_REJECTION.md','continue within window','First complete visual test makes the target worse.')
    record(301,h/'c301/SOURCE_FINDING.md','verification pending','Multiple views inspected; the formal dependencies are still missing.')
    p=h/'c303/scoped-proof-review.json'
    record(303,p,'retain frame 316 only',read(p)['observation'])
    p=h/'c304/scoped-proof-review.json';proof=read(p)
    record(304,p,'scoped result only',str(proof.get('verdict',proof.get('status','See exact recorded scope'))))
    record('later','results/horse417/PRIMARY_TARGET_RECONCILIATION.md','reopen original blocker','Keep localized evidence; original contour witnesses were outside that brush.')
    d=Path('results/sikh568-rider')
    for n,status in [(306,'candidate for local credit'),(307,'first missed integrated checkpoint'),(308,'diagnostic only'),(309,'retire shell fitting')]:
        p=Path(f'results/sikh567-wrap-and-twirl/held-{n}.json')
        record(n,p,status,read(p)['observation'])
    metrics=read('results/sikh567-wrap-and-twirl/front-metrics-309.json')
    errors=[math.dist(a,b) for a,b in zip(*[metrics['temple_tips_px'][k] for k in ('reference','native')])]
    width=abs(metrics['reference']['width']-metrics['native']['width'])
    critic=read(d/'c309-surface/independent/raw.json')['result']
    # Recompute both measurements from the actual native image and the positive
    # art; the archived metrics serve only as a disagreement detector.
    sys.path.insert(0,str(ROOT/'results/sikh567-wrap-and-twirl'))
    from trace_front import refs,silhouette,coords,ANGLES
    from temple_curves import profiles
    import numpy as np
    original=refs()[0]
    image=read(d/'c309-surface/technical.json')['frames']['front']
    assert cite(image['path'])==image
    native=Image.open(image['path']).convert('RGB')
    arcs=[coords(silhouette(im,ref))[abs(ANGLES)<=101,0] for im,ref in [(original,True),(native,False)]]
    measured_width=abs(float(np.ptp(arcs[0])-np.ptp(arcs[1])))
    tips=lambda im,ref:[(float(a[-1,1:].mean()),float(a[-1,0])) for a in profiles(im,ref)]
    measured_errors=[math.dist(a,b) for a,b in zip(tips(original,True),tips(native,False))]
    assert abs(measured_width-width)<.13 and max(abs(a-b) for a,b in zip(measured_errors,errors))<.13
    width,errors=measured_width,measured_errors
    accepted=width<=5 and max(errors)<=6 and critic['outcome_review517']['status']=='PASS'
    assert width<=5 and max(errors)>6 and not accepted
    result=dict(protocol=cite(OUT/'qualification.md'),archival_replay=events,live_shadow=dict(task=task,legacy=current.get('legacy_decision',current['decision']),reserved=current['spent'],remaining=current['remaining'],native=read(d/'c309-surface/technical.json')['native'],width_error_px=width,temple_error_px=errors,independent=critic['outcome_review517']['status'],eligible_for_retention=accepted),limitations='Retrospective classifications and one new diagnostic decision on frozen live media. No new artistic candidate.')
    # Exercise the installed transition logic with evidence only available at each
    # checkpoint. C298–300 are costs within the first declared window; the
    # C301 provisional finding buys one verification test, not retained credit.
    horse=[]
    misses,action=cp.after_window(0,cp.outcome(judgeable=True,retained=False))
    horse.append([301,action])
    for cycle in [303,304]:
        finding=read(h/f'c{cycle}/scoped-proof-review.json')
        retained=finding['verdict']=='PASS' and not finding['open_defects']
        misses,action=cp.after_window(misses,cp.outcome(judgeable=True,retained=retained))
        horse.append([cycle,action])
    misses=0;turban=[]
    for cycle in [307,309]:
        receipt=read(d/f'c{cycle}-surface/independent/receipt.json')
        good=receipt['visual_verdict']=='PASS' and (cycle!=309 or accepted)
        misses,action=cp.after_window(misses,cp.outcome(judgeable=True,retained=good))
        turban.append([cycle,action])
    assert horse==[[301,'reassess'],[303,'advance'],[304,'advance']]
    assert turban==[[307,'reassess'],[309,'retired']]
    result['implemented_decisions']=dict(horse=horse,turban=turban)
    (OUT/'qualification.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
