import copy,inspect
import pytest
from movie_factory.adapters.blender import nihang_wrist457 as h,nihang_patch
from movie_factory.production_contracts import native_operation


@pytest.mark.parametrize('phase',['static','transfer'])
def test_closed_phase_amount_and_typed_prerequisite(phase):
    e=dict(kind=h.KIND,target='mounted leader',phase=phase,amount=.85,outward=.045)
    assert h.validate(e)
    recipe=dict(operation='nihang_patch',frame=333,width=64,height=64,samples=1,edits=[e])
    assert nihang_patch.validate(recipe)
    parent=dict(path='qualified.blend',sha256='a'*64)
    op=dict(id='wrist',**{'class':'target' if phase=='static' else 'integration'},
            requires=[] if phase=='static' else ['target_form'],produces=['transport'],prerequisite_steps=[])
    state=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[dict(kind='target_form',consumer_steps=['wrist'],artifact=parent)] if phase=='transfer' else [])))
    assert native_operation(None,state,'wrist',recipe,{},{},parent=parent)==op
    for bad in [dict(amount=True),dict(amount=float('nan')),dict(amount=1.01),dict(amount=.49),dict(outward=True),dict(outward=.081),dict(outward=float('nan')),dict(phase='native_code'),dict(source='other.blend'),dict(target='horse')]:
        with pytest.raises(ValueError):h.validate(dict(e,**bad))
    bad=copy.deepcopy(state);bad['brief']['production_contract397']['operations'][0]['produces']=['pose_form']
    with pytest.raises(ValueError):native_operation(None,bad,'wrist',recipe,{},{},parent=parent)
    if phase=='transfer':
        bad=copy.deepcopy(state);bad['brief']['production_contract397']['operations'][0]['requires']=[]
        with pytest.raises(ValueError):native_operation(None,bad,'wrist',recipe,{},{},parent=parent)


def test_whole_chain_and_source_guards_are_explicit():
    source=inspect.getsource(h.run)
    assert "target['lowerarm02.R']@bones['lowerarm02.R'].matrix_local.inverted()@bones['wrist.R'].matrix_local" in source
    assert 'delta@old[n]' in source  # Rigid existing fist; no new finger flexion.
    assert 'horse_clearance454' in source
    assert h.DEFINITION['horse']==0
    assert set(h.DEFINITION)=={'pose','frozen','pole','horse','local_hand','wrist_position','arm_lengths','rein_prefix','outside','static_form'}
    assert h.FRAMES==tuple(range(252,392))
    assert h.SOURCE_SHA=='e4fe22fe7eafb28cb78200dab5806eda899905a84b3d67c9493614e03516ca78'


def test_registration_cannot_bypass_failure_contract(tmp_path):
    from movie_factory.failure_recovery438 import native_admission
    import sqlite3
    state=dict(brief={'production_contract397':{}})
    recipe=dict(edits=[dict(kind=h.KIND,target='mounted leader',phase='static',amount=.85,outward=.045)])
    with pytest.raises(ValueError,match='CRITICAL_GUARD_CONTRACT_REQUIRED'):
        native_admission(tmp_path,sqlite3.connect(':memory:'),state,'wrist',recipe)


def test_support_is_smooth_and_preserves_apex_target():
    assert h.TARGETS==(318,333)
    assert h.support(303)==h.support(333)==0 and h.support(318)==1
    assert all(0<=h.support(f)<=1 for f in range(252,392))
    for f in [303,318,333]:
        assert abs((h.support(f+.001)-h.support(f))/.001)<1e-5
        assert abs((h.support(f)-h.support(f-.001))/.001)<1e-5
