"""Move scope narrowed after full-cache absolute-link diagnosis; stage only."""
import json
from pathlib import Path
from movie_factory import storage545 as s

s.guard()
result=s.stage(Path('/Users/adisharma/.cache/uv/archive-v0'),
               s.ROOT/'.cache/uv/archive-v0',
               s.ROOT/'results/storage545/uv-archive-migration.json',
               kind='cache', rebuild='uv immutable distribution archive; pinned packages '
               'can be downloaded again. Existing index links keep resolving through '
               'the original archive path; installed environments are untouched.')
print(json.dumps(result))
