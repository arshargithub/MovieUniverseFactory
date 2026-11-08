"""Closed facing-authoring math/protocol; not visual qualification."""
import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_head529 as h,nihang_connection519 as a,nihang_control as c

@pytest.mark.parametrize('degrees',[-60,-25,0,25,60])
def test_aligns_horizontal_anatomical_face_not_pitch_or_a_bone_local_guess(degrees):
    t=np.radians(degrees);face=np.array([np.sin(t),-np.cos(t),-.22])
    yaw,target,observed=h.facing_delta(np.array([1.,0,1]),np.array([-1.,0,1]),np.array([0.,0,1]),np.zeros(3),np.zeros(3),face)
    rot=np.array([[np.cos(yaw),-np.sin(yaw),0],[np.sin(yaw),np.cos(yaw),0],[0,0,1]])
    assert np.max(abs(rot@observed-target))<1e-10
    assert (rot@face)[2]==face[2]

def test_degenerate_source_facing_fails_closed():
    with pytest.raises(ValueError):h.facing_delta(np.zeros(3),np.zeros(3),np.ones(3),np.zeros(3),np.zeros(3),np.ones(3))

def test_actual_visible_scope_is_aligned_and_external_boundaries_return_to_source():
    assert h.blend_weight(252)==h.blend_weight(391)==0
    assert all(h.blend_weight(f)==1 for f in range(264,381))
    assert all(h.blend_weight(a)<h.blend_weight(a+1) for a in range(252,264))

def test_cervical_skin_is_not_cut_at_a_high_neck_bone_and_shoulders_stay_frozen():
    points=np.array([[0,.03,.05],[0,0,-.01],[.20,0,.05],[0,0,.31],[.16,0,.06]])
    mask,_,_=h.head_neck_region(points,np.array([.02,0,0]),np.array([-.02,0,0]),np.array([0,0,.18]),np.array([0,0,.1]))
    assert mask.tolist()==[True,False,False,True,False]
    # Actual621worst witness lies in lower-neck skin above the clavicle anchor.
    witness=np.array([[7.432188987731934,-28.965045928955078,5.282211780548096]])
    l=np.array([7.455815315246582,-29.0200138092041,5.229839324951172]);r=np.array([7.487086772918701,-28.982675552368164,5.229839324951172])
    head=np.array([7.468442916870117,-28.98395347595215,5.409389019012451]);neck=np.array([7.485324382781982,-29.01296615600586,5.307915687561035]);assert h.head_neck_region(witness,l,r,head,neck)[0][0]
    #622identified a genuine lower-jaw point, not a shoulder/torso point.
    jaw=np.array([[7.433457374572754,-28.862449645996094,5.381834983825684]])
    assert h.head_neck_region(jaw,l,r,head,neck)[0][0]

def test_no_unbounded_head_recipe_or_production_view():
    e=dict(kind='mounted_connection519',target='mounted leader',phase='head_align529');assert a.validate(e)
    assert a.validate(dict(e,phase='head_diagnose529'))
    with pytest.raises(ValueError):a.validate(dict(e,yaw=12))
    recipe=dict(operation='nihang_frames',view='connection519_headTorso529',frame=276,frames=[276,296,301],width=640,height=640,samples=4)
    assert c.validate(recipe);c.source_form_use(276,recipe,'staging527-diagnostic-276:301')
    with pytest.raises(ValueError):c.source_form_use(276,dict(recipe,frames=[325]),'staging527-diagnostic-276:301')

def test_head_authoring_is_not_a_transport_only_read_control(tmp_path):
    from movie_factory.production_contracts import native_operation
    recipe=dict(operation='nihang_patch',frame=276,width=640,height=640,samples=4,edits=[dict(kind='mounted_connection519',target='mounted leader',phase='head_align529')])
    op=dict(id='head',**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[])
    with pytest.raises(ValueError):native_operation(tmp_path,dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[]))),'head',recipe,{}, {})


def test_source_specific_skin_bound_does_not_hide_old_roundoff_failure():
    assert h.skin_pixel_bound(.000194)<.25
    assert h.skin_pixel_bound(.001)>.25
    assert h.skin_pixel_bound(0)==0
