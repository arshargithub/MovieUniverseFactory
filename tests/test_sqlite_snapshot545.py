import hashlib
from pathlib import Path
import shutil
import sqlite3

import pytest
from movie_factory import sqlite_snapshot545 as s


@pytest.fixture
def db(tmp_path):
    p=tmp_path/'source.sqlite3'
    with sqlite3.connect(p) as c:
        c.execute('CREATE TABLE demo(x)');c.executemany('INSERT INTO demo VALUES(?)',[(i,) for i in range(40)])
    return p,tmp_path/'snapshot.sqlite3'


def test_locked_copy_preserves_source_and_full_fixture_data(db,monkeypatch):
    src,dst=db;before=src.read_bytes()
    monkeypatch.setattr(s,'clone_file',shutil.copy2)
    r=s.capture(src,dst)
    assert src.read_bytes()==before==dst.read_bytes() and r['source_identity_unchanged']
    with sqlite3.connect(dst) as c:
        assert c.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        assert c.execute('SELECT sum(x) FROM demo').fetchone()[0]==780


def test_writer_blocked_only_during_copy_then_allowed(db,monkeypatch):
    src,dst=db
    def copy(a,b):
        with sqlite3.connect(src,timeout=0) as writer:
            with pytest.raises(sqlite3.OperationalError,match='locked'):
                writer.execute('INSERT INTO demo VALUES(100)')
        shutil.copy2(a,b)
    monkeypatch.setattr(s,'clone_file',copy);s.capture(src,dst)
    with sqlite3.connect(src) as c:c.execute('INSERT INTO demo VALUES(100)')
    with sqlite3.connect(dst) as c:assert c.execute('SELECT count(*) FROM demo').fetchone()[0]==40


def test_existing_writer_prevents_capture(db,monkeypatch):
    src,dst=db;monkeypatch.setattr(s,'clone_file',lambda *a:pytest.fail('clone'))
    with sqlite3.connect(src) as writer:
        writer.execute('BEGIN IMMEDIATE')
        with pytest.raises(sqlite3.OperationalError,match='locked'):s.capture(src,dst)
    assert not dst.exists()


def test_wal_not_silently_cloned(db,monkeypatch):
    src,dst=db
    with sqlite3.connect(src) as c:c.execute('PRAGMA journal_mode=WAL')
    monkeypatch.setattr(s,'clone_file',lambda *a:pytest.fail('clone'))
    with pytest.raises(ValueError,match='ONLY_DELETE_JOURNAL'):s.capture(src,dst)


def test_hot_journal_not_recovered_by_snapshot_helper(db,monkeypatch):
    src,dst=db;Path(str(src)+'-journal').write_bytes(b'not a qualified journal')
    with pytest.raises(ValueError,match='HOT_OR_ACTIVE_JOURNAL'):s.capture(src,dst)
    assert not dst.exists()


def test_clone_failure_releases_reservation(db,monkeypatch):
    src,dst=db
    def fail(*a):raise OSError('fixture')
    monkeypatch.setattr(s,'clone_file',fail)
    with pytest.raises(OSError):s.capture(src,dst)
    with sqlite3.connect(src,timeout=0) as c:c.execute('INSERT INTO demo VALUES(100)')


def test_wrong_clone_cannot_pass_readback(db,monkeypatch):
    src,dst=db
    def bad(a,b):
        with sqlite3.connect(b) as c:c.execute('CREATE TABLE wrong(x)')
    monkeypatch.setattr(s,'clone_file',bad)
    with pytest.raises(ValueError,match='READBACK_MISMATCH'):s.capture(src,dst)


def test_existing_destination_not_overwritten(db):
    src,dst=db;dst.write_text('keep')
    with pytest.raises(ValueError,match='NEW_DESTINATION'):s.capture(src,dst)
    assert dst.read_text()=='keep'


def test_real_clone_on_external_apfs(db):
    import sys
    if sys.platform!='darwin':pytest.skip('APFS integration requires macOS')
    src,dst=db;before=hashlib.sha256(src.read_bytes()).hexdigest()
    result=s.capture(src,dst)
    assert hashlib.sha256(dst.read_bytes()).hexdigest()==before
    assert not result['canonical_data_writes']
