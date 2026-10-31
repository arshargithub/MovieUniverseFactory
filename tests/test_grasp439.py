import copy
import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_grasp439 as h, nihang_patch
from movie_factory.production_contracts import native_operation


def edit():
    return dict(kind=h.KIND, target='mounted leader', phase='static', shift=[-.006, -.009],
                angles=[[1.1, 1.2, .6]]*4,
                thumb=[[.25,.85,.46],[-.2,.8,.56],[-.7,.45,.55]], adduction=1.)


@pytest.mark.parametrize('change', [dict(code='x'),dict(target='horse'),dict(phase='all'),
    dict(shift=[0,0,0]),dict(shift=[-.05,0]),dict(angles=[[2,1,1]]*4),
    dict(thumb=[[0,0,0]]*3),dict(thumb=[[float('nan'),0,1]]*3),dict(adduction=True)])
def test_closed_bounds(change):
    e=edit();e.update(change)
    with pytest.raises(ValueError):h.validate(e)


def test_static_and_transfer_remain_explicit_not_auto_temporal_proof():
    for phase in ['static','transfer']:
        e=edit();e['phase']=phase
        assert h.validate(e)==e
        r=dict(operation='nihang_patch',frame=333,width=576,height=576,samples=8,edits=[e])
        assert nihang_patch.validate(r)
        for outputs,valid in [(['transport'],True),(['target_form'],False),(['pose_form'],False)]:
            op=dict(id='target439',**{'class':'target'},requires=[],produces=outputs,prerequisite_steps=[])
            state=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
            if valid:assert native_operation(None,state,'target439',r,{}, {})==op
            else:
                with pytest.raises(ValueError):native_operation(None,state,'target439',r,{}, {})


def test_directions_normalized_without_changing_input():
    v=[.25,.85,.46];old=copy.deepcopy(v)
    assert np.linalg.norm(h.unit(v))==pytest.approx(1)
    assert v==old
    for invalid in [[0,0,0],[float('inf'),0,1],[1,2]]:
        with pytest.raises(ValueError):h.unit(invalid)


def test_palm_and_digit_cylinder_metric_is_coordinate_invariant():
    points=np.array([[.018,0,0],[.020,0,0],[.010,0,0]])
    expected=np.array([0,.002,-.008])
    assert h.cylinder_distances(points,[0,0,0],[0,0,1],.018)==pytest.approx(expected)
    rotation=np.array([[0,0,1],[1,0,0],[0,1,0]])
    offset=np.array([4,-29,7])
    assert h.cylinder_distances(points@rotation.T+offset,offset,rotation@np.array([0,0,1]),.018)==pytest.approx(expected)


def test_critical_guard_contract_matches_actual_439_handler(tmp_path):
    import json, shutil, sqlite3
    from movie_factory import failure_recovery438 as f, production_knowledge as pk
    def bind(p):return dict(path=p,sha256=pk.file_hash(tmp_path/p))
    (tmp_path/'authority.md').write_text('Synthetic authorized test')
    b=dict(intent='static grasp',protected=['horse'],references=[],requirements=[],
           work_unit=dict(allowed_domains=['hand'],frozen_domains=['horse']),
           production_contract397=dict(criteria=[],operations=[dict(id='target439')]))
    code={}
    for label,path in [('handler','src/movie_factory/adapters/blender/nihang_grasp439.py'),('writer','src/movie_factory/failure_recovery438.py')]:
        p=tmp_path/path;p.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(__import__('pathlib').Path(__file__).parents[1]/path,p);code[label]=bind(path)
    proof=dict(status='PASS',guard='GRASP439_PRESERVATION',definition=h.GUARD_DEFINITION,**code,checks={'fixture':True})
    (tmp_path/'proof.json').write_text(json.dumps(proof))
    guard=dict(id=proof['guard'],definition=h.GUARD_DEFINITION,**code,qualification=bind('proof.json'))
    b['production_contract397']['failure_policy438']=dict(version=1,scope_digest=f.scope_digest(b),authority=bind('authority.md'),purpose='production',guards=[guard])
    recipe=dict(edits=[dict(kind=h.KIND)])
    assert f.native_admission(tmp_path,sqlite3.connect(':memory:'),dict(brief=b),'target439',recipe) is None
    b['production_contract397'].pop('failure_policy438')
    with pytest.raises(f.RecoveryError,match='CONTRACT_REQUIRED'):
        f.native_admission(tmp_path,sqlite3.connect(':memory:'),dict(brief=b),'target439',recipe)
