"""An early top-up enrolls future reserves without renewing current reserves."""
import copy
import pytest
from movie_factory import standing_authority528 as a
from test_standing_authority528 import case


def test_untouched_old_cycle_can_enroll_future_range(case):
    root,c,b,s,g=case
    state=copy.deepcopy(s)
    state.update(cycle=10,stage='BRIEFING',planning_step='GROUNDING',
                 planning_artifacts={})
    # Fixture's patched _state closes over s.
    s.clear();s.update(state)
    assert a.grant(c,'t','early-topup') == g
    with c.connect() as con:
        assert a.active(root,con,s) is None
        assert a.active(root,con,dict(s,cycle=11)) == g
    assert s['cycle']==10 and s['max_corrections']==35


@pytest.mark.parametrize('change',[
    {'stage':'EXECUTING'}, {'planning_step':'DERIVING'},
    {'planning_artifacts':{'GROUNDING':{'admitted':True}}},
    {'candidate':{'version':'already-executed'}}, {'cycle':9},
])
def test_cannot_preenroll_from_admitted_or_wrong_cycle(case,change):
    root,c,b,s,g=case
    s.update(cycle=10,stage='BRIEFING',planning_step='GROUNDING',planning_artifacts={})
    s.update(change)
    with pytest.raises(ValueError,match='GRANT_RANGE'):
        a.grant(c,'t','invalid-topup')
