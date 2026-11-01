import copy, math
import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_arms463 as h, nihang_patch as patch


def test_reference_plant_geometry_opens_elbow_without_length_change():
    # Retained303rig landmarks and the analytic reference-a target, not skin proof.
    s=np.array([.1966,-.0359,1.5179]);e=np.array([.3865,-.0145,1.309]);w=np.array([.4504,-.2931,1.2805])
    nw=np.array([.25046,-.46833,1.16772]);p=np.array([.1,-1.,-.3])
    ne=np.array(h.elbow(s,e,w,nw,p))
    assert np.linalg.norm(ne-s)==pytest.approx(np.linalg.norm(e-s))
    assert np.linalg.norm(nw-ne)==pytest.approx(np.linalg.norm(w-e))
    angle=math.degrees(math.acos(float((s-ne)@(nw-ne)/np.linalg.norm(s-ne)/np.linalg.norm(nw-ne))))
    assert 150<angle<170


def test_unreachable_goal_is_not_clamped_or_shortened():
    with pytest.raises(ValueError,match='REACH'):
        h.elbow([0,0,0],[0,0,1],[0,1,1],[0,0,4],[0,1,0])


def test_phase_curve_has_no_internal_derivative_snap():
    keys=[(0,0.,150.),(10,.3,120.),(20,.8,140.),(30,1.,130.)]
    for t in [10,20]:
        left=(h.interpolate(t,keys)-h.interpolate(t-.001,keys))/.001
        right=(h.interpolate(t+.001,keys)-h.interpolate(t,keys))/.001
        assert np.max(np.abs(left-right))<.003


@pytest.mark.parametrize('phase',['plant','rein','hoist','transfer'])
def test_registered_closed_recipe(phase):
    e=dict(kind=h.KIND,target='mounted leader',phase=phase,variant='reference-a')
    patch.validate(dict(operation='nihang_patch',frame=303,width=432,height=768,samples=4,edits=[e]))


@pytest.mark.parametrize('key,value',[('phase','eval'),('variant','arbitrary'),('target','other actor'),('code','print(1)')])
def test_unreviewed_payload_fails(key,value):
    e=dict(kind=h.KIND,target='mounted leader',phase='plant',variant='reference-a');e[key]=value
    with pytest.raises(ValueError):h.validate(e)


def test_patch_dispatch_passes_diagnostic_directory(monkeypatch,tmp_path):
    import importlib.util
    from types import SimpleNamespace
    calls=[]
    module=SimpleNamespace(run=lambda bpy,out,e:calls.append((bpy,out,e)) or {'report':'arms463.json'})
    loader=SimpleNamespace(exec_module=lambda m:None)
    monkeypatch.setattr(importlib.util,'spec_from_file_location',lambda *a:SimpleNamespace(loader=loader))
    monkeypatch.setattr(importlib.util,'module_from_spec',lambda s:module)
    bpy=SimpleNamespace(data=SimpleNamespace(objects=SimpleNamespace(get=lambda name:True)),context=SimpleNamespace(scene=SimpleNamespace(frame_set=lambda n:None),view_layer=SimpleNamespace(update=lambda:None)))
    e=dict(kind=h.KIND,target='mounted leader',phase='plant',variant='reference-a')
    result=patch.apply(bpy,dict(frame=303,edits=[e]),tmp_path)
    assert calls==[(bpy,tmp_path,e)]
    assert result==[{'arms463':{'report':'arms463.json'}}]


def accepted_keys():
    p=[.05385,-.4324,-.35018];angle=157.16044350552215;tilt=26.
    return angle,p,tilt,[(276,154.,*p,tilt),(294,156.,*p,tilt),(303,angle,*p,tilt),
          (310,152.,.12,-.44,-.22,23.),(314,142.,.15,-.42,-.08,19.),
          (324,122.,.22,-.34,.22,-24.),(333,116.,.24,-.32,.27,-28.),
          (343,132.,.23,-.36,.13,-20.),(350,128.,.23,-.36,.16,-17.),(367,128.,.23,-.36,.16,-17.)]


def test_new_prelude_preserves_proved_plant_and_all_later_targets():
    angle,p,tilt,old=accepted_keys();new=h.command_keys(angle,p,tilt)
    for f in [301,*range(303,392)]:
        assert np.max(np.abs(h.interpolate(f,new)-h.interpolate(f,old)))<1e-12


def test_reference_downstroke_has_preparation_and_meaningful_hand_drop():
    angle,p,tilt,old=accepted_keys();new=h.command_keys(angle,p,tilt)
    start=h.interpolate(276,new);release=h.interpolate(289,new);low=h.interpolate(301,new)
    assert np.max(np.abs(start-release))<1e-12
    assert low[0]-start[0]>35  # This task's near-extended impact after bent prep.
    def hand_z(row):
        a,b=.282,.287;d=math.sqrt(a*a+b*b-2*a*b*math.cos(math.radians(row[0])))
        return row[3]/np.linalg.norm(row[1:4])*d
    assert hand_z(start)-hand_z(low)>.3
    assert h.TARGETS['transfer']==h.FRAMES  # Stable solver handles, no275/276snap.
