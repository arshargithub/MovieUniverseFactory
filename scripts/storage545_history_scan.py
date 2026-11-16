"""Private inactive-session credential scan. Emits counts/digest only, not matches."""
import hashlib,json,os,re,subprocess,time
from pathlib import Path
from movie_factory import storage545 as s
from movie_factory.active_backup397 import save,SECRET

s.guard()
source=Path('/Users/adisharma/.codex/sessions/2026/09/09/rollout-2026-09-09T15-02-33-01a0878c-e7a2-75e0-873c-c31d97f879a1.jsonl')
out=s.ROOT/'results/storage545/INACTIVE_HISTORY_SCAN.json'
assert not out.exists()
s.not_open(source)
before=s.source_identity(source);h=hashlib.sha256();tail=b'';count=0;read=0;start=time.monotonic()
with source.open('rb') as f:
    for chunk in iter(lambda:f.read(8*1024**2),b''):
        h.update(chunk)
        data=tail+chunk
        count+=sum(m.end()>len(tail) for m in SECRET.finditer(data))
        tail=data[-256:];read+=len(chunk)
assert before==s.source_identity(source)
save(out,dict(source=str(source),bytes=read,sha256=h.hexdigest(),credential_like_match_count=count,
              plaintext_copy_eligible=count==0,source_unchanged=True,seconds=time.monotonic()-start,
              scope='Known-pattern scan only; not a general privacy guarantee. No match contents, credentials, media or conversation text emitted. No copy/move/upload.'))
print(json.dumps(dict(bytes=read,credential_like_match_count=count,plaintext_copy_eligible=count==0)))
