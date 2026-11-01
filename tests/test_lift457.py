import json
from pathlib import Path
import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_lift457 as h,nihang_flag457 as flag,nihang_patch
from movie_factory.production_contracts import native_operation


def test_curve_is_bounded_c1_and_preserves_plant():
    assert h.curve(252)==h.curve(303)==[0,0,0]
    assert h.curve(391)==list(h.KEYS[-1][1:])
    for k in h.KEYS:assert h.curve(k[0])==pytest.approx(k[1:])
    values=np.array([h.curve(t) for t in np.linspace(303,367,2001)])
    assert np.min(values)>=-1e-12 and np.max(values[:,0])<=.0600001
    assert np.max(values[:,1])<=.1200001 and np.max(values[:,2])<=.0700001
    for k in h.KEYS[1:-1]:
        a=np.array(h.curve(k[0]));left=(a-h.curve(k[0]-.0001))/.0001;right=(np.array(h.curve(k[0]+.0001))-a)/.0001
        assert np.max(abs(left-right))<1e-5


def test_actual_source_target_reach_lengths_and_phase_variation():
    p=Path('.runtime/factory-native/leader457-c386-inspect457/spear455-inspect.json')
    if not p.exists():pytest.skip('Local native source control absent')
    angles=[];elev=[]
    for r in json.loads(p.read_text())['rows']:
        s,e,w=[np.array(r[k]) for k in ['shoulder','elbow','wrist']];rot=np.array(r['rig_world'])[:3,:3];pull,up,bias=h.curve(r['frame']);horizontal=rot@(w-s);horizontal[2]=0;horizontal/=np.linalg.norm(horizontal);nw=w+np.linalg.solve(rot,-horizontal*pull+[0,0,up]);ne=np.array(h.elbow(s,e,w,nw,np.linalg.solve(rot,[0,0,-bias])))
        assert np.linalg.norm(ne-s)==pytest.approx(np.linalg.norm(e-s),abs=1e-10)
        assert np.linalg.norm(nw-ne)==pytest.approx(np.linalg.norm(w-e),abs=1e-10)
        if 310<=r['frame']<=343:
            from movie_factory.adapters.blender.nihang_spear455 import angle_degrees
            angles.append(angle_degrees(s,ne,nw));v=rot@(nw-ne);elev.append(np.degrees(np.arctan2(v[2],np.linalg.norm(v[:2]))))
    assert max(angles)-min(angles)>25  # Negative control: old phase-locked90fails.
    assert max(elev)-min(elev)>15


@pytest.mark.parametrize('kind,module,phase,cls,requires',[
    (h.KIND,h,'static','target',['pose_form']),
    (h.KIND,h,'transfer','integration',['target_form']),
    (flag.KIND,flag,None,'integration',['pose_form'])])
def test_closed_registration_and_required_proof(kind,module,phase,cls,requires):
    e=dict(kind=kind,target='mounted leader')
    if phase:e['phase']=phase
    assert module.validate(e)
    with pytest.raises(ValueError):module.validate(dict(e,code='run something'))
    r=dict(operation='nihang_patch',frame=333,width=64,height=64,samples=1,edits=[e]);assert nihang_patch.validate(r)
    parent=dict(path='qualified.blend',sha256='a'*64);op=dict(id='control',**{'class':cls},requires=requires,produces=['transport'],prerequisite_steps=[])
    s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[dict(kind=requires[0],consumer_steps=['control'],artifact=parent)])))
    assert native_operation(None,s,'control',r,{},{},parent=parent)==op
    op['requires']=[]
    with pytest.raises(ValueError):native_operation(None,s,'control',r,{},{},parent=parent)
    assert module.DEFINITION['horse']==0


def test_unreachable_or_degenerate_elbow_rejected():
    with pytest.raises(ValueError):h.elbow([0,0,0],[.3,0,0],[.5,.1,0],[8,0,0],[0,0,-.1])
