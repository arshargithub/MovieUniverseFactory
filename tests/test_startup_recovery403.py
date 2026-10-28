import copy,json
from pathlib import Path
import pytest
from movie_factory import native_startup_recovery as s,production_knowledge as pk


def fixture(root):
 out=root/'.runtime/factory-native/recover';(out/'.worker_runtime/temp').mkdir(parents=True)
 (root/'parent.blend').write_bytes(b'SYNTHETIC');(root/'recipe.json').write_text('{"operation":"nihang_patch"}')
 recipe=dict(path='recipe.json',sha256=pk.file_hash(root/'recipe.json'))
 job=dict(parent_native=str(root/'parent.blend'),recipe={'operation':'nihang_patch'})
 (out/'job.json').write_text(json.dumps(job));(out/'runner-status.json').write_text(json.dumps(dict(exit_code=-11,error='Worker did not produce status')))
 (out/'stdout.log').write_text('Blender SYNTHETIC')
 (out/'.worker_runtime/temp/blender.crash.txt').write_text('metal_is_supported\nWM_init\n# Python backtrace\n')
 run=dict(id='recover',status='FAILED',handler_digest='exact',job_digest=pk.digest(job),parent={'path':'parent.blend'})
 return run,{'native_recipe':recipe},out


def test_exact_unstarted_payload(tmp_path):
 r,step,out=fixture(tmp_path);e=s.verify(tmp_path,r,step,'exact');assert len(e)==4


@pytest.mark.parametrize('fault',['changed_handler','job','output','python','asset_loaded','exit','missing'])
def test_rejects_ambiguous_or_executed_work(tmp_path,fault):
 r,step,out=fixture(tmp_path)
 if fault=='changed_handler':r['handler_digest']='other'
 if fault=='job':r['job_digest']='other'
 if fault=='output':(out/'snapshot.json').write_text('{}')
 if fault=='python':(out/'.worker_runtime/temp/blender.crash.txt').write_text('metal_is_supported\nWM_init\n# Python backtrace\nhandler')
 if fault=='asset_loaded':(out/'stdout.log').write_text('Read blend')
 if fault=='exit':(out/'runner-status.json').write_text('{"exit_code":7}')
 if fault=='missing':(out/'stdout.log').unlink()
 with pytest.raises((ValueError,OSError)):s.verify(tmp_path,r,step,'exact')
