import copy
import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_rein466 as h,nihang_patch as patch


def samples():
    return [dict(frame=f,shoulder=[0,0,1],elbow=[.3,-.2,.8],
                 wrist=[.2,-.6,.65],bit=[0,-1,1+np.clip((f-303)/21,0,1)*.5],
                 lengths=[.5,.5]) for f in h.FRAMES]


def test_responds_to_horse_task_not_elbow_angle_keys():
    source=samples();a=h.response_path(source,'follow-a');flat=copy.deepcopy(source)
    for s in flat:s['bit']=[0,-1,1]
    b=h.response_path(flat,'follow-a')
    at=lambda seq,f:next(x for x in seq if x['frame']==f)
    assert at(a,324)['wrist'][2]>at(b,324)['wrist'][2]+.15
    assert at(a,314)['wrist'][2]<at(a,324)['wrist'][2]
    assert all(np.isfinite(x['wrist']).all() for x in a)


def test_phase_boundaries_and_outside_are_exact_source():
    source=samples();a=h.response_path(source,'follow-a')
    for s,x in zip(source,a):
        if s['frame']<=276 or s['frame']>=391:assert x['wrist']==s['wrist']
    assert h.envelope(303)==1 and h.envelope(324)==1
    assert h.envelope(276)==h.envelope(391)==0
    # Quintic envelope joins do not create an instantaneous velocity reset.
    for boundary in [276,296,367,391]:
        left=(h.envelope(boundary)-h.envelope(boundary-.001))/.001
        right=(h.envelope(boundary+.001)-h.envelope(boundary))/.001
        assert abs(left-right)<1e-5


def test_solver_preserves_segments_without_prescribing_joint_angle():
    sh=np.array([0.,0.,0.]);el=np.array([.3,0.,-.4]);w=np.array([.3,-.5,-.4])
    for nw in [[.2,-.7,-.2],[.3,-.5,.15]]:
        e=h.elbow(sh,el,w,nw)
        assert np.linalg.norm(e-sh)==pytest.approx(.5)
        assert np.linalg.norm(np.array(nw)-e)==pytest.approx(.5)
    with pytest.raises(ValueError,match='REACH'):h.elbow(sh,el,w,[0,0,2])


@pytest.mark.parametrize('phase',['inspect','response'])
def test_registered_payload_is_closed(phase):
    e=dict(kind=h.KIND,target='mounted leader',phase=phase,variant='follow-a')
    patch.validate(dict(operation='nihang_patch',frame=303,width=432,height=768,samples=4,edits=[e]))
    for key,value in [('phase','exec'),('variant','arbitrary'),('code','bad'),('target','other')]:
        bad=dict(e);bad[key]=value
        with pytest.raises(ValueError):h.validate(bad)


def test_reach_projection_is_explicit_and_never_changes_outside():
    ss=samples()
    for s in ss:s['bit'][2]+=max(0,s['frame']-303)*.3
    result=h.response_path(ss,'follow-a')
    assert any(x['reach_projection']>0 for x in result)
    assert next(x for x in result if x['frame']==391)['wrist']==ss[391-252]['wrist']


def test_compliant_response_does_not_hoist_hand_with_metres_of_bit_motion():
    ss=samples()
    for s in ss:s['bit'][2]+=max(0,s['frame']-303)*.3
    result=h.response_path(ss,'follow-b')
    assert max(x['wrist'][2] for x in result)<.82
    assert next(x for x in result if x['frame']==324)['wrist'][2]>.72
    assert max(x['reach_projection'] for x in result)==0


def test_outward_workspace_is_continuous_not_an_angle_channel():
    ss=samples();b=h.response_path(ss,'follow-b');c=h.response_path(ss,'follow-c')
    for s,x,y in zip(ss,b,c):
        if s['frame'] in [303,314,324]:
            assert y['wrist'][0] == pytest.approx(x['wrist'][0]-.05)
            assert y['wrist'][1:] == pytest.approx(x['wrist'][1:])
        if s['frame']<=276 or s['frame']>=391:assert y['wrist']==s['wrist']


def test_opening_reach_preserves_the_later_path_and_joint_lengths():
    ss=samples();out=h.opening_path(ss)
    for a,b in zip(ss,out):
        if a['frame']<=276 or a['frame']>=310:assert b['wrist']==a['wrist']
        if a['frame']==296:
            sh=np.array(a['shoulder']);assert np.linalg.norm(np.array(b['wrist'])-sh)>np.linalg.norm(np.array(a['wrist'])-sh)
    assert h.opening_weight(296)==1 and h.opening_weight(310)==0
    assert h.opening_weight(303)==pytest.approx(.5)


def test_opening_recipe_cannot_use_another_phase_or_source_family():
    for phase in ['start_inspect','start']:
        h.validate(dict(kind=h.KIND,target='mounted leader',phase=phase,variant='follow-d'))
        with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase=phase,variant='follow-c'))
    with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='response',variant='follow-d'))
