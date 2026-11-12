"""No native launch: resource guard, original deadline and exact child cleanup."""
from types import SimpleNamespace
import subprocess
import pytest
from movie_factory.adapters.blender import runner as r


class Process:
    pid = 12345
    def __init__(self, complete=False):
        self.complete = complete
        self.waits = []
    def poll(self):
        return 0 if self.complete else None
    def wait(self, timeout=None):
        self.waits.append(timeout)
        self.complete = True
        return 0


def test_normal_completion_does_not_stop_or_extend_deadline():
    p = Process(); stopped=[]
    assert r.wait_with_resources(p, 30, free=lambda:2**31,
        clock=lambda:100, stop=stopped.append)==(False,None)
    assert p.waits==[1] and not stopped


def test_low_internal_space_stops_only_supplied_child_before_wait():
    p=Process(); stopped=[]
    timed,out=r.wait_with_resources(p,30,free=lambda:10,
        clock=lambda:100,stop=stopped.append)
    assert not timed and out['kind']=='mac_internal_disk_low'
    assert out['free_bytes']==10 and stopped==[p] and not p.waits


def test_original_timeout_remains_enforced():
    p=Process(); stopped=[]; clock=iter([100,131])
    assert r.wait_with_resources(p,30,free=lambda:2**31,
        clock=lambda:next(clock),stop=stopped.append)==(True,None)
    assert stopped==[p] and not p.waits


def test_completed_process_not_mislabelled_from_other_disk_pressure():
    p=Process(True)
    assert r.wait_with_resources(p,30,free=lambda:0,
        clock=lambda:100,stop=lambda p:pytest.fail('must not stop exited child'))==(False,None)


def test_nonmac_does_not_add_internal_volume_assumption(monkeypatch):
    monkeypatch.setattr(r.sys,'platform','linux')
    monkeypatch.setattr(r.shutil,'disk_usage',lambda _:pytest.fail('not a mac volume'))
    assert r.internal_free_bytes() is None


def test_mac_reads_only_free_space_on_internal_volume(monkeypatch):
    seen=[]
    monkeypatch.setattr(r.sys,'platform','darwin')
    monkeypatch.setattr(r.shutil,'disk_usage',lambda p:(seen.append(p)or SimpleNamespace(free=123)))
    assert r.internal_free_bytes()==123 and seen==['/private/tmp']


def test_term_then_kill_retains_existing_bounded_cleanup(monkeypatch):
    seen=[]
    class Stuck(Process):
        def wait(self,timeout=None):
            if timeout is not None:raise subprocess.TimeoutExpired('mock',timeout)
            self.complete=True
    p=Stuck()
    monkeypatch.setattr(r.os,'killpg',lambda pid,sig:seen.append((pid,sig)))
    r.stop_owned_process(p)
    assert seen==[(p.pid,r.signal.SIGTERM),(p.pid,r.signal.SIGKILL)]
