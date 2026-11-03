import hashlib,os
import pytest
from movie_factory import hash_validation479 as h

def test_scope_deduplicates_bytes_but_not_past_operation(tmp_path,monkeypatch):
 p=tmp_path/'asset';p.write_bytes(b'abc');original=h._read_hash;calls=[]
 def read(p):calls.append(p);return original(p)
 monkeypatch.setattr(h,'_read_hash',read)
 with h.scope():
  assert h.file_hash(p)==hashlib.sha256(b'abc').hexdigest()
  with h.scope():assert h.file_hash(p)==h.file_hash(p)
  assert len(calls)==1
  h.clear();h.file_hash(p);assert len(calls)==2
 h.file_hash(p);assert len(calls)==3

def test_change_with_restored_mtime_and_atomic_replacement_invalidates(tmp_path):
 p=tmp_path/'asset';p.write_bytes(b'abc');s=p.stat()
 with h.scope():
  before=h.file_hash(p);p.write_bytes(b'def');os.utime(p,ns=(s.st_atime_ns,s.st_mtime_ns))
  assert h.file_hash(p)!=before
  new=tmp_path/'replacement';new.write_bytes(b'xyz');new.replace(p)
  assert h.file_hash(p)==hashlib.sha256(b'xyz').hexdigest()

def test_scope_is_cleared_even_on_failure(tmp_path):
 p=tmp_path/'asset';p.write_bytes(b'abc')
 with pytest.raises(RuntimeError):
  with h.scope():h.file_hash(p);raise RuntimeError()
 assert h._CACHE.get() is None

def test_expected_digest_still_compared_and_read_mutation_fails(tmp_path,monkeypatch):
 from movie_factory import review_control as rc,production_knowledge as pk
 p=tmp_path/'asset';p.write_bytes(b'abc');monkeypatch.setattr(pk,'file_hash',h.file_hash)
 with h.scope():
  rc.binding(tmp_path,dict(path='asset',sha256=hashlib.sha256(b'abc').hexdigest()))
  with pytest.raises(rc.Blocked):rc.binding(tmp_path,dict(path='asset',sha256='0'*64))
 original=PathOpen=type(p).open
 class Mutating:
  def __init__(self,f):self.f=f;self.once=False
  def __enter__(self):return self
  def __exit__(self,*a):self.f.close()
  def fileno(self):return self.f.fileno()
  def read(self,n):
   b=self.f.read(n)
   if b and not self.once:
    self.once=True
    with original(p,'ab') as w:w.write(b'd')
   return b
 def changed(self,*a,**kw):return Mutating(original(self,*a,**kw))
 monkeypatch.setattr(type(p),'open',changed)
 with pytest.raises(ValueError,match='CHANGED_DURING_READ'):h.file_hash(p)
