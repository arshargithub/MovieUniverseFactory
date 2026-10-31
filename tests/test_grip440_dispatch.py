"""A failed native result must fail the outer process without a real worker."""
import runpy,sys
from pathlib import Path
import pytest
from movie_factory import production_workflow as wf,native_admission as native

@pytest.mark.parametrize('status,expected',[('RETURNED',0),('FAILED',1)])
def test_launcher_propagates_native_outcome(tmp_path,monkeypatch,status,expected):
    script=Path(__file__).parents[1]/'scripts/grip440_dispatch.py'
    (tmp_path/'results/nihang429-leader').mkdir(parents=True)
    parent=dict(path='source.blend',sha256='0'*64)
    class C:
        def __init__(self,*a):pass
        def state(self,t):return dict(cycle=365,planning_artifacts=dict(STRATEGIZING=dict(steps=[dict(id='control',native_parent=parent,native_recipe=parent)])))
        def governance_status(self,t):return dict(spent=100)
    class B:
        def __init__(self,*a):pass
        def runs(self,s):return {}
        def dispatch(self,*a,**kw):return dict(status=status,error=None if status=='RETURNED' else 'synthetic selected-state failure',artifacts={})
    monkeypatch.setattr(wf,'Controller',C);monkeypatch.setattr(native,'Bridge',B)
    monkeypatch.chdir(tmp_path);monkeypatch.setattr(sys,'argv',[str(script),'control'])
    with pytest.raises(SystemExit) as stop:runpy.run_path(str(script),run_name='__main__')
    assert stop.value.code==expected
    assert (tmp_path/'results/nihang429-leader/c365/control-run.json').exists()
