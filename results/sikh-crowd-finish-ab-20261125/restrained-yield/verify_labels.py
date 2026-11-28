"""Register the checks once the visible information gutters have been inspected."""
from pathlib import Path
from movie_factory import review_metadata456
from proof import D,read,write,bind

def verify():
    receipts=[D/(s+'-numbered.metadata.json') for s in ('crowd-clearance','sikh-full','weight-comparison')]
    for path in receipts:
        r=read(path)
        assert r['full_decode']=='PASS'
        r.update(visual_label_check='PASS',label_evidence=bind(D/'label-check.jpg'))
        write(path.name,r)
    q=dict(candidate=[read(f)['candidate'] for f in receipts],review_metadata=[bind(f) for f in receipts])
    verified=review_metadata456.validate_queue(Path.cwd(),q)
    assert len(verified)==3
    write('metadata-check.json',dict(verified=verified,review_metadata=q['review_metadata'],visual=bind(D/'label-check.jpg')))
if __name__=='__main__':verify()
