import copy
from pathlib import Path
from unittest.mock import patch
import pytest
from movie_factory import director_acceptance519 as d
from movie_factory.adapters.blender import nihang_connection519 as h,nihang_patch as p

def proof():
    return dict(id=d.ID,kind='target_form',conditions=copy.deepcopy(d.CONDITIONS),consumer_steps=['connect'],
        artifact=dict(path='accepted.blend',sha256=d.SOURCE_SHA),director_acceptance519=dict(path=d.RECORD,sha256=d.RECORD_SHA))

def acceptance():
    return dict(decision='DIRECTOR_ACCEPTED_EXACT_STATIC_GRIP_WRIST_WITH_DEFERRALS',frame=276,
        source={},native_pose={},native_reopen=proof()['artifact'],images=[{}]*6)

def test_exact_human_static_input_does_not_register_agent_proof():
    with patch.object(d.rc,'binding'),patch.object(d.pk,'read_json',return_value=acceptance()):
        assert d.validate(Path('.'),proof())['frame']==276

@pytest.mark.parametrize('field,value',[('kind','continuous'),('id','other'),('conditions',dict(proof_kind='target_form',scope='whole_arm')),
    ('artifact',dict(path='different.blend',sha256=d.SOURCE_SHA)),('director_acceptance519',dict(path=d.RECORD,sha256='0'*64))])
def test_director_acceptance_cannot_expand_or_substitute(field,value):
    x=proof();x[field]=value
    with patch.object(d.rc,'binding'),patch.object(d.pk,'read_json',return_value=acceptance()):
        with pytest.raises(ValueError,match='DIRECTOR519'):d.validate(Path('.'),x)

def test_closed_inspection_no_code_or_authoring_phase():
    e=dict(kind='mounted_connection519',target='mounted leader',phase='inspect')
    assert h.validate(e)==e
    recipe=dict(operation='nihang_patch',frame=276,width=512,height=512,samples=4,edits=[e])
    assert p.validate(recipe)==recipe
    for bad in [dict(e,code='bpy.ops'),dict(e,phase='bind'),dict(e,target='horse')]:
        with pytest.raises(ValueError):h.validate(bad)

def test_drop524_inspection_is_closed_and_exact_source():
    e=dict(kind='mounted_connection519',target='mounted leader',phase='inspect_drop524')
    assert h.validate(e)==e
    assert h.DROP_SOURCE524=='1bab3d4982a909eaae4d88e9c290b133b69d2632c1c82d7d88f40cbbfa2c876c'
    for bad in [dict(e,frame=300),dict(e,code='execute'),dict(e,phase='author_drop')]:
        with pytest.raises(ValueError):h.validate(bad)

def test_admitted_adapter_dispatch_uses_closed_inspector_and_keeps_original():
    from types import SimpleNamespace
    e=dict(kind='mounted_connection519',target='mounted leader',phase='inspect')
    bpy=SimpleNamespace(data=SimpleNamespace(objects=SimpleNamespace(get=lambda name:object())),
        context=SimpleNamespace(scene=SimpleNamespace(frame_set=lambda f:None),view_layer=SimpleNamespace(update=lambda:None)))
    sentinel={'readback':'only'}
    with patch.object(h,'run',return_value=sentinel):
        # Runtime loads fresh modules, so exercise dispatch with the loader mocked.
        import importlib.util
        original=importlib.util.spec_from_file_location
        class Loader:
            def create_module(self,spec):return None
            def exec_module(self,m):
                m.validate=h.validate;m.run=lambda *args:sentinel;m.load=lambda name:None
        def spec(name,path):
            return importlib.util.spec_from_loader(name,Loader()) if 'connection519' in name else original(name,path)
        with patch.object(importlib.util,'spec_from_file_location',side_effect=spec):
            result=p.apply(bpy,dict(frame=276,edits=[e]),diagnostic_dir=Path('/tmp'))
        assert result is not None

def test_rigid_arc_preserves_fist_form_and_pivot_under_proof_rotation():
    import numpy as np
    origin=np.array([.3,-.2,1.]);p=np.array([[1.,0.,0.],[0.,2.,1.],[-.4,.2,1.]])
    m=h.rigid_arc(.11,[.2,.5,1.],origin)
    q=(np.c_[p,np.ones(len(p))]@m.T)[:,:3]
    assert np.allclose(m@np.r_[origin,1],np.r_[origin,1])
    assert np.allclose(np.linalg.norm(q[:,None]-q[None,:],axis=-1),np.linalg.norm(p[:,None]-p[None,:],axis=-1))

def test_moving_views_require_verified_window_and_never_unbound_or_production():
    from movie_factory.adapters.blender import nihang_control as c
    r=dict(operation='nihang_frames',frame=276,frames=[264,276,288],width=512,height=512,samples=4,view='connection519_palmar')
    assert c.validate(r)==r
    with pytest.raises(ValueError):c.source_form_use(276,r)
    c.source_form_use(276,r,h.MOVING_MARKER)
    for bad in [dict(r,view='production'),dict(r,frames=[263,276]),dict(r,frames=[276,289])]:
        with pytest.raises(ValueError):c.source_form_use(276,bad,h.MOVING_MARKER)
    assert c.render_engine_for_view(r['view'])=='BLENDER_EEVEE'

def test_actual_source_clock_is_not_assumed_from_reference_or_review_clip():
    from types import SimpleNamespace
    from movie_factory.adapters.blender import nihang_control as c
    assert c.playback_clock(SimpleNamespace(render=SimpleNamespace(fps=24,fps_base=1.0)))==dict(fps=24,fps_base=1.0,rate='24')
    assert c.playback_clock(SimpleNamespace(render=SimpleNamespace(fps=30,fps_base=1.001)))['rate']=='30000/1001'
    with pytest.raises(ValueError):c.playback_clock(SimpleNamespace(render=SimpleNamespace(fps=24,fps_base=0)))

@pytest.mark.parametrize('view',['connection519_chain','connection519_chain_reverse'])
def test_whole_chain_inspection_stays_inside_verified_proof_window(view):
    from movie_factory.adapters.blender import nihang_control as c
    q=dict(operation='nihang_frames',view=view,frame=276,frames=[264,276,288],width=640,height=640,samples=4)
    c.validate(q);c.source_form_use(276,q,h.MOVING_MARKER)
    with pytest.raises(ValueError):c.source_form_use(276,q)
    with pytest.raises(ValueError):c.source_form_use(276,dict(q,frames=[263,276]),h.MOVING_MARKER)


def test_valid_source_window520_excludes_unsupported_preroll_and_preserves_old_scope():
    from movie_factory.adapters.blender import nihang_control as c
    q=dict(operation='nihang_frames',view='connection519_chain_reverse',frame=276,frames=[276,288,300],width=640,height=640,samples=4)
    c.validate(q);c.source_form_use(276,q,h.VALID_MARKER520)
    for frames in [[275,276],[300,301]]:
        with pytest.raises(ValueError):c.source_form_use(276,dict(q,frames=frames),h.VALID_MARKER520)
    with pytest.raises(ValueError):c.source_form_use(276,dict(q,view='production'),h.VALID_MARKER520)
    with pytest.raises(ValueError):c.source_form_use(276,q,h.MOVING_MARKER)
    e=dict(kind='mounted_connection519',target='mounted leader',phase='carry_valid520')
    assert h.validate(e)==e
    import numpy as np
    angles=[6*np.sin((f-276)*np.pi/24) for f in h.VALID_FRAMES520]
    assert len(angles)==25 and abs(angles[0])<1e-9 and abs(angles[-1])<1e-9 and angles[12]==6


def test_failed521_diagnostic_cannot_be_used_as_verified_moving_or_production():
    from movie_factory.adapters.blender import nihang_control as c
    q=dict(operation='nihang_frames',view='connection521_palmar',frame=300,frames=[276,299,300],width=640,height=640,samples=4)
    c.validate(q);c.source_form_use(276,q,diagnostic='failed-boundary521-276:300')
    for bad in [dict(q,view='connection519_palmar'),dict(q,view='production'),dict(q,frames=[298,300])]:
        with pytest.raises(ValueError):c.source_form_use(276,bad,diagnostic='failed-boundary521-276:300')
    with pytest.raises(ValueError):c.source_form_use(276,q)
    e=dict(kind='mounted_connection519',target='mounted leader',phase='diagnose521')
    assert h.validate(e)==e


def test_weld521_is_a_closed_connection_phase_not_a_free_parameter():
    e=dict(kind='mounted_connection519',target='mounted leader',phase='carry_weld521')
    assert h.validate(e)==e
    for bad in [dict(e,distance=.1),dict(e,code='change_hand()')]:
        with pytest.raises(ValueError):h.validate(bad)


def test_rim521_selection_excludes_nearby_finger_and_unrelated_vertices():
    import numpy as np
    cloud=np.array([[0.,0.,0.],[.02,0.,0.]])
    points=np.array([[0.,0.,.00001],[.02,0.,.000019],[0.,.0001,0.],[.005,0.,0.]])
    assert h.close_points521(points,cloud).tolist()==[True,True,False,False]
    assert h.validate(dict(kind='mounted_connection519',target='mounted leader',phase='carry_rim521'))
