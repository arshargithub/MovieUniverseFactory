"""Synthetic bridge tests; no real Blender or media acceptance."""
import os
from movie_factory import hash_validation479 as h
from movie_factory.adapters.blender import runner
from test_production_workflow import setup
from test_native_handler333 import prepare,run

def test_native_boundary_requires_fresh_bytes_before_and_after(setup,monkeypatch):
 root,c,bridge,calls=prepare(setup,monkeypatch);old=h._read_hash;counts={};seen={}
 def count(p):
  counts[str(p)]=counts.get(str(p),0)+1
  return old(p)
 monkeypatch.setattr(h,'_read_hash',count);worker=runner.run_blender
 def checked_worker(job,**kw):
  assert h._CACHE.get()=={} # entry barrier invalidates the prelaunch scope
  result=worker(job,**kw);seen['during']=counts[str(root/'parent.blend')]
  return result
 monkeypatch.setattr(runner,'run_blender',checked_worker)
 result=run(root,bridge)
 assert result['status']=='RETURNED'
 assert counts[str(root/'parent.blend')]>seen['during']
 assert h._CACHE.get() is None

def test_parent_changed_in_worker_fails_even_with_restored_mtime(setup,monkeypatch):
 root,c,bridge,calls=prepare(setup,monkeypatch);worker=runner.run_blender;p=root/'parent.blend';s=p.stat()
 def changing(job,**kw):
  result=worker(job,**kw);p.write_bytes(b'CHANGED BAD DATA');os.utime(p,ns=(s.st_atime_ns,s.st_mtime_ns));return result
 monkeypatch.setattr(runner,'run_blender',changing)
 result=run(root,bridge)
 assert result['status']=='FAILED' and 'STALE' in result['error']
 assert h._CACHE.get() is None
