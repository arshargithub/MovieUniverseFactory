"""Critical441guard admission regression; no worker/provider invocation."""
import json,shutil,sqlite3
from pathlib import Path
import pytest
from movie_factory import failure_recovery438 as f,production_knowledge as pk
from movie_factory.adapters.blender.nihang_rein441 import GUARD_DEFINITION,KIND

def test_right_preservation_contract_cannot_be_omitted_or_relabelled(tmp_path):
 root=Path(__file__).parents[1];bind=lambda p:dict(path=p,sha256=pk.file_hash(tmp_path/p))
 (tmp_path/'authority.md').write_text('Synthetic authority; not production')
 b=dict(intent='Right grip',protected=['accepted left grasp','horse'],references=[],requirements=[],work_unit=dict(allowed_domains=['right fingers'],frozen_domains=['horse']),production_contract397=dict(criteria=[],operations=[dict(id='right')]))
 for path in ['src/movie_factory/adapters/blender/nihang_rein441.py','src/movie_factory/failure_recovery438.py']:
  p=tmp_path/path;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(root/path,p)
 handler=bind('src/movie_factory/adapters/blender/nihang_rein441.py');writer=bind('src/movie_factory/failure_recovery438.py');proof=dict(status='PASS',guard='REIN441_PRESERVATION',definition=GUARD_DEFINITION,handler=handler,writer=writer,checks=dict(fixture=True));(tmp_path/'qualification.json').write_text(json.dumps(proof));guard=dict(id=proof['guard'],definition=GUARD_DEFINITION,handler=handler,writer=writer,qualification=bind('qualification.json'))
 policy=dict(version=1,scope_digest=f.scope_digest(b),authority=bind('authority.md'),purpose='production',guards=[guard]);recipe=dict(edits=[dict(kind=KIND)])
 with pytest.raises(f.RecoveryError,match='CONTRACT_REQUIRED'):f.native_admission(tmp_path,sqlite3.connect(':memory:'),dict(brief=b),'right',recipe)
 b['production_contract397']['failure_policy438']=policy
 assert f.native_admission(tmp_path,sqlite3.connect(':memory:'),dict(brief=b),'right',recipe) is None
 b['production_contract397']['failure_policy438']['guards']=[]
 with pytest.raises(f.RecoveryError):f.native_admission(tmp_path,sqlite3.connect(':memory:'),dict(brief=b),'right',recipe)
