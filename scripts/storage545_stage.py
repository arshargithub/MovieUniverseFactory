"""Exact local candidates, no cutover, no deletion, no cloud."""
import json
from pathlib import Path
from movie_factory import storage545 as s
from movie_factory.active_backup397 import save

R=s.ROOT
s.guard()
D=R/'results/storage545'
targets=[
    ('uv',Path('/Users/adisharma/.cache/uv'),R/'.cache/uv',
     'Re-download pinned Python distributions using uv; current exact cache retained on drive and rollback.'),
    ('pip',Path('/Users/adisharma/Library/Caches/pip'),R/'.cache/pip',
     'Re-download pinned Python distributions using pip; installed environments unchanged.'),
    ('cycles',Path('/Users/adisharma/.cache/cycles'),R/'.cache/cycles',
     'Blender regenerates its kernel/shader cache; existing exact bytes retained on drive and rollback.'),
]
out=[]
for name,source,target,rebuild in targets:
    receipt=D/f'{name}-migration.json'
    if receipt.exists():
        m=json.loads(receipt.read_text())
        assert m['source']==str(source) and m['destination']==str(target) and m['staged']
        out.append(dict(name=name,status='ALREADY_STAGED_NOT_REPLAYED'))
        continue
    if target.is_dir() and not any(target.iterdir()):
        target.rmdir()  # Exact empty directory just created by initialize; no cache data.
    try:
        result=s.stage(source,target,receipt,kind='cache',rebuild=rebuild)
        out.append(dict(name=name,status='STAGED',**result))
    except Exception as exc:
        out.append(dict(name=name,status='BLOCKED',failure_type=type(exc).__name__,reason=str(exc)[:120]))
    print(json.dumps(out[-1]),flush=True)
save(D/'CACHE_STAGE_RESULTS.json',dict(results=out,cutover=False,cloud=False))
