"""Exact verified cache relocation; old data retained in external rollback copies."""
import json,shutil
from pathlib import Path
from movie_factory import storage545 as s
from movie_factory.active_backup397 import save,sha

s.guard();R=s.ROOT;D=R/'results/storage545'
names=['pip','cycles','whisper','hf-hub']
scope_file=D/'CACHE_CUTOVER_SCOPE.json';assert not scope_file.exists()
rollback=R/'.cache/relocation-rollback545';rollback.mkdir(exist_ok=True)
rows=[]
for name in names:
    receipt=D/f'{name}-migration.json';m=json.loads(receipt.read_text())
    assert m['kind']=='cache' and m['staged'] and not m['cutover']
    assert Path(m['destination']).is_relative_to(R/'.cache')
    rows.append(dict(name=name,source=m['source'],destination=m['destination'],
                     rollback=str(rollback/name),receipt=str(receipt),receipt_sha256=sha(receipt),
                     file_bytes=sum(x.get('bytes',0) for x in m['entries'])))
save(scope_file,dict(authority='results/storage545/DIRECTOR545.md',items=rows,
                    action='Verified reversible relocation; each original preserved in external rollback, existing paths become aliases.',
                    exclusions='No app history, auth/token, codex-runtimes, native scene, workflow database, unrelated cache or cloud operation.'))
before=shutil.disk_usage('/private/tmp').free;results=[]
for row in rows:
    assert sha(row['receipt'])==row['receipt_sha256']
    try:
        result=s.cutover(row['receipt'],row['rollback'])
        results.append(dict(name=row['name'],**result))
    except Exception as exc:
        results.append(dict(name=row['name'],cutover=False,failure_type=type(exc).__name__,reason=str(exc)[:160]))
    print(json.dumps(results[-1]),flush=True)
save(D/'CACHE_CUTOVER_RESULTS.json',dict(results=results,internal_free_before=before,
       internal_free_after=shutil.disk_usage('/private/tmp').free,
       measurement='Shared-volume net observations; not exclusive reclaim attribution.',
       cloud=False,permanent_data_deletion=False))
