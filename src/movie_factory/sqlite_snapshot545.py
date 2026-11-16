"""Same-volume APFS snapshot of DELETE-journal databases under a SQLite lock.

No canonical data writes. BEGIN IMMEDIATE holds the single-writer reservation;
only clonefile runs while locked. Unsupported mode/device/clone fails closed.
"""
import ctypes
import errno
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import sys
import time


def clone_file(source, destination):
    if sys.platform != 'darwin':
        raise ValueError('APFS_CLONE_REQUIRES_DARWIN')
    libc=ctypes.CDLL(None,use_errno=True)
    clone=libc.clonefile
    clone.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_int]
    clone.restype=ctypes.c_int
    if clone(os.fsencode(source),os.fsencode(destination),0) != 0:
        number=ctypes.get_errno()
        raise OSError(number,os.strerror(number))


def fingerprint(connection):
    names=['journal_mode','page_count','page_size','schema_version','user_version','freelist_count']
    value={k:connection.execute('PRAGMA '+k).fetchone()[0] for k in names}
    schema=connection.execute('SELECT type,name,tbl_name,rootpage,sql FROM sqlite_master ORDER BY type,name').fetchall()
    value['schema_sha256']=hashlib.sha256(json.dumps(schema,sort_keys=True).encode()).hexdigest()
    return value


def capture(source, destination):
    source,destination=Path(source),Path(destination)
    if source.is_symlink() or not source.is_file() or destination.exists():
        raise ValueError('SNAPSHOT_REAL_SOURCE_NEW_DESTINATION_REQUIRED')
    if source.stat().st_dev != destination.parent.stat().st_dev:
        raise ValueError('SNAPSHOT_MUST_SHARE_VOLUME')
    # Do not open a potentially hot rollback journal and recover canonical data.
    journal=Path(str(source)+'-journal')
    if journal.exists() and journal.stat().st_size:
        raise ValueError('HOT_OR_ACTIVE_JOURNAL_REQUIRES_NORMAL_RECOVERY')
    start=time.monotonic()
    with sqlite3.connect('file:'+str(source)+'?mode=rw',uri=True,timeout=1,isolation_level=None) as con:
        try:
            con.execute('BEGIN IMMEDIATE')
            before=fingerprint(con)
            if before['journal_mode'] != 'delete':
                raise ValueError('APFS_SNAPSHOT_ONLY_DELETE_JOURNAL_QUALIFIED')
            st=source.stat()
            identity=(st.st_size,st.st_mtime_ns,st.st_ctime_ns,st.st_ino,st.st_dev)
            clone_file(source,destination)
            after=source.stat()
            if identity != (after.st_size,after.st_mtime_ns,after.st_ctime_ns,after.st_ino,after.st_dev):
                raise ValueError('SOURCE_CHANGED_DURING_RESERVED_CLONE')
            if fingerprint(con) != before:
                raise ValueError('SOURCE_DATABASE_CHANGED_DURING_CLONE')
        finally:
            if con.in_transaction:
                con.execute('ROLLBACK')
    with sqlite3.connect('file:'+str(destination)+'?mode=ro',uri=True) as target:
        if fingerprint(target) != before:
            raise ValueError('SNAPSHOT_SCHEMA_OR_PAGE_READBACK_MISMATCH')
    return dict(method='APFS clonefile under SQLite BEGIN IMMEDIATE, DELETE journal only',
                source=str(source),destination=str(destination),logical_bytes=st.st_size,
                seconds=time.monotonic()-start,source_identity_unchanged=True,
                database_fingerprint=before,canonical_data_writes=False,
                qualification='Snapshot consistency controls, not a full integrity check or off-device restore.')
