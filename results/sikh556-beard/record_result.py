"""Bind the decision to the actual native file, static views and sealed critic."""
import json
from pathlib import Path
import hashlib
import sys

def load(path):
    return json.loads(Path(path).read_text())

def evidence(path):
    path=Path(path)
    return dict(path=str(path),sha256=hashlib.file_digest(path.open('rb'),'sha256').hexdigest())

def record(kept, latest, observation, next_action):
    out=Path(__file__).parent
    def row(slug):
        cycle=int(''.join(ch for ch in slug if ch.isdigit()))
        prefix=Path('results/sikh552-head')/f'{slug}-c{cycle}'
        f=Path('results/sikh555-rider')/f'{slug}-{cycle}-review'
        native=load(str(prefix)+'-dress-run.json')['artifacts']['native']
        receipt=load(f/'independent/receipt.json')
        assert receipt['cycle']==cycle
        views={}
        for camera in ['front','profile','left','right','reveal','low-frontal-worn','sideburn-under-wrap','sideburn-worn']:
            run=load(str(prefix)+'-'+camera+'-run.json')
            assert run['parent']==native and run['status']=='RETURNED'
            views[camera]=run['artifacts']['frame']
        return dict(cycle=cycle,native=native,views=views,builder=evidence(f/'builder-review.json'),critic=evidence(f/'independent/receipt.json'),verdict=receipt['visual_verdict'],director_comparison=evidence(out/(slug+'-director.jpg')))
    result=dict(baseline='C149',retained=row(kept),last_trial=row(latest),scope='Static exposed beard of recurring Sikh motorcycle rider',observation=observation,next_action=next_action,reference_studies=[evidence('.runtime/art-direction/series01-sikh257/sikh-uncovered-concept-v03.png'),evidence('.runtime/art-direction/sikh552-head/guides/actor-turnaround.png')],comparison_limits='The native portrait and painted reference have different lighting. Judge face-cover fit and motion separately.',external_donor_screen='MakeHuman bodyparts05. The Faun is narrow, Sigmund short, Viking predominantly straight, and Scruffy uses large stylized sections. None reproduces the approved loose broad wave pattern in the preview.',license_source='https://static.makehumancommunity.org/assets/assetpacks/bodyparts05.html')
    (out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    status=Path('docs/planning/RELEASE_01_STATUS.json')
    lines=status.read_text().splitlines(keepends=True)
    for k,v in dict(updated_date='2026-11-29',substantive_exchange_count=556,current_next_action=observation+' '+next_action+' See results/sikh556-beard/result.json.').items():
        hits=[i for i,ln in enumerate(lines) if ln.startswith('  "'+k+'":')]
        assert len(hits)==1
        lines[hits[0]]='  '+json.dumps(k)+': '+json.dumps(v,ensure_ascii=False)+',\n'
    status.write_text(''.join(lines))
if __name__=='__main__':record(*sys.argv[1:])
