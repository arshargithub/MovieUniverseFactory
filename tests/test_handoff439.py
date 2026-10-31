import sqlite3
from types import SimpleNamespace
import pytest
from movie_factory.native_admission import Bridge


def test_unadmitted_draft_has_no_native_runs_but_contradictions_fail(tmp_path):
    database=tmp_path/'test.sqlite3'
    c=SimpleNamespace(root=tmp_path,connect=lambda:sqlite3.connect(database))
    bridge=Bridge(c)
    state=dict(task='t',cycle=362,stage='BRIEFING')
    assert bridge.runs(state)=={}
    with c.connect() as con:
        con.execute('INSERT INTO native_runs VALUES(?,?,?,?,?,?)',
                    ('native','t',362,'fingerprint','step','{}'))
    with pytest.raises(ValueError,match='NATIVE_STATE_BINDING_MISSING'):
        bridge.runs(state)


def test_executing_state_cannot_hide_missing_native_binding(tmp_path):
    c=SimpleNamespace(root=tmp_path,connect=lambda:sqlite3.connect(tmp_path/'test.sqlite3'))
    with pytest.raises(ValueError,match='NATIVE_STATE_BINDING_MISSING'):
        Bridge(c).runs(dict(task='t',cycle=362,stage='EXECUTING'))
