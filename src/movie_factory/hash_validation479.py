"""Bounded per-operation content-hash reuse, never a persisted trust decision.

Every reuse checks file identity and modification metadata. A first read checks
both descriptor and path before/after streaming, rejecting concurrent changes.
Callers must clear at native execution boundaries. No expected-digest verdicts
are cached, and the default outside a scope always reads bytes.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from functools import wraps
import hashlib
import os
from pathlib import Path

_CACHE = ContextVar('factory_hash_scope479', default=None)
_LIMIT = 4096

def _signature(s):
    return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)

def _read_hash(path):
    before=_signature(path.stat())
    h=hashlib.sha256()
    with path.open('rb') as f:
        opened=_signature(os.fstat(f.fileno()))
        if opened != before:raise ValueError('HASH_SOURCE_CHANGED_ON_OPEN479')
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
        after=_signature(os.fstat(f.fileno()))
    if before != after or before != _signature(path.stat()):
        raise ValueError('HASH_SOURCE_CHANGED_DURING_READ479')
    return h.hexdigest(),before

def file_hash(path):
    path=Path(path)
    cache=_CACHE.get()
    key=str(path.absolute())
    now=_signature(path.stat())
    if cache is not None and key in cache and cache[key][0]==now:
        return cache[key][1]
    result,seen=_read_hash(path)
    if cache is not None:
        if len(cache)>=_LIMIT and key not in cache:cache.pop(next(iter(cache)))
        cache[key]=(seen,result)
    return result

@contextmanager
def scope():
    if _CACHE.get() is not None:
        yield
        return
    token=_CACHE.set({})
    try:yield
    finally:_CACHE.reset(token)

def clear():
    cache=_CACHE.get()
    if cache is not None:cache.clear()

def checked(function):
    @wraps(function)
    def run(*args,**kwargs):
        with scope():return function(*args,**kwargs)
    return run
