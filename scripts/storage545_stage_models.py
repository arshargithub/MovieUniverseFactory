"""Weights caches only; do not touch Hugging Face token/auth paths."""
import json
from pathlib import Path
from movie_factory import storage545 as s
from movie_factory.active_backup397 import save

s.guard();R=s.ROOT;D=R/'results/storage545';rows=[]
for name,source,dest,rebuild in [
 ('whisper',Path('/Users/adisharma/.cache/whisper'),R/'.cache/whisper',
  'Existing OpenAI Whisper model files redownloadable through pinned tool; exact files retained.'),
 ('hf-hub',Path('/Users/adisharma/.cache/huggingface/hub'),R/'.cache/hf-hub',
  'Existing Hugging Face hub weight snapshots; original gated access still required for redownload. Token remains internal and is not in this hub subtree.'),
]:
    receipt=D/f'{name}-migration.json';assert not receipt.exists()
    if dest.is_dir() and not any(dest.iterdir()):dest.rmdir()
    try:
        result=s.stage(source,dest,receipt,kind='cache',rebuild=rebuild)
        rows.append(dict(name=name,status='STAGED',**result))
    except Exception as exc:
        rows.append(dict(name=name,status='BLOCKED',failure_type=type(exc).__name__,reason=str(exc)[:120]))
    print(json.dumps(rows[-1]),flush=True)
save(D/'MODEL_CACHE_STAGE_RESULTS.json',dict(results=rows,cutover=False,cloud=False))
