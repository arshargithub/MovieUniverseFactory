import copy
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pytest
from movie_factory import director_acceptance519 as d
from movie_factory.adapters.blender import nihang_drop524 as h,nihang_connection519 as connection,nihang_control as c

def proof():return dict(id=d.ID523,kind='target_form',conditions=copy.deepcopy(d.CONDITIONS523),artifact=dict(path='accepted.blend',sha256=d.SOURCE523_SHA),director_acceptance519=dict(path=d.RECORD523,sha256=d.RECORD523_SHA),consumer_steps=['drop'])
def record():return dict(decision='DIRECTOR_ACCEPTED_EXACT_CONNECTION_PROOF',frames=[276,300],human_source={},native=proof()['artifact'],clip={},prior_static={},images=[{}])
def test_exact523_form_input_only():
 with patch.object(d.rc,'binding'),patch.object(d.pk,'read_json',return_value=record()):assert d.validate(Path('.'),proof())['frames']==[276,300]
@pytest.mark.parametrize('field,value',[('kind','continuous'),('conditions',dict(scope='drop')),('artifact',dict(path='wrong',sha256=d.SOURCE523_SHA))])
def test523cannot_expand(field,value):
 x=proof();x[field]=value
 with patch.object(d.rc,'binding'),patch.object(d.pk,'read_json',return_value=record()):
  with pytest.raises(ValueError):d.validate(Path('.'),x)
def test_interpolation_has_exact_physical_endpoints():
 p=np.array([[0,0,0],[1,0,0],[2,0,0]],float);assert np.allclose(h.bridge_weights(p,[(0,1),(1,2)],[0],[2]),[0,.5,1])
 with pytest.raises(ValueError):h.bridge_weights(p,[(0,1)],[0],[1])
def test_drop_phase_and_render_envelope_are_closed():
 assert connection.validate(dict(kind='mounted_connection519',target='mounted leader',phase='drop_trial524'))
 q=dict(operation='nihang_frames',view='connection519_drop_full',frame=276,frames=[276,300,306],width=640,height=640,samples=4)
 c.validate(q);c.source_form_use(276,q,'drop524-diagnostic-276:306')
 for bad in [dict(q,view='production'),dict(q,frames=[275,276]),dict(q,frames=[306,307])]:
  with pytest.raises(ValueError):c.source_form_use(276,bad,'drop524-diagnostic-276:306')
def test_smooth_drop_has_hold_and_quiet_endpoints():
 assert h.smooth(-1)==0 and h.smooth(2)==1 and h.smooth(.5)==.5
 assert h.smooth(.001)<1e-7 and 1-h.smooth(.999)<1e-7

def test_roundoff_bound_retains_broad_weld_negative_control():
 points=np.array([[7,-29,5],[7.1,-29.2,5.1]])
 bound=h.output_roundoff_limit(points)
 assert 11.53e-6<bound<20e-6
 assert 27.18e-6>bound  # actual rejected568broad-mask weld must remain rejected
 assert h.output_roundoff_limit(np.array([[1.,1.,1.]]))<bound

def test_partial_tag_cannot_define_complete_physical_rim():
 a=[(i,(i+1)%48) for i in range(48)];b=[(48+i,48+(i+1)%501) for i in range(501)]
 parts=h.boundary_components(a+b);partial=set(range(2,31));prox=next(p for p in parts if partial<=set(p['indices']))
 assert len(prox['indices'])==48 and prox['closed']
 assert len(prox['indices'])-len(partial)==19
 assert sorted(len(p['indices']) for p in parts)==[48,501]

def test_fixed_stitch_uses_one_to_one_cyclic_topology():
 from movie_factory.adapters.blender.nihang_drop524_stitch import cyclic_match,ordered_cycle
 t=np.arange(21)*2*np.pi/21;a=np.c_[np.cos(t),np.sin(t),np.zeros(21)];b=np.roll(a[::-1],8,axis=0)
 ids,error=cyclic_match(a,b)
 assert error==0 and len(set(ids))==21 and np.array_equal(a,b[ids])
 loop=ordered_cycle([(i,(i+1)%21) for i in range(21)])
 assert len(loop)==21
 with pytest.raises(ValueError):ordered_cycle([(0,1),(1,2)])

def test_grounded_drop_window_cannot_inherit_later_unqualified_keys():
 q=dict(operation='nihang_frames',view='connection519_drop_full',frame=276,frames=[276,298,300],width=640,height=640,samples=4)
 c.source_form_use(276,q,'drop524-diagnostic-276:300')
 with pytest.raises(ValueError):c.source_form_use(276,dict(q,frames=[300,301]),'drop524-diagnostic-276:300')

def test_compact_carry_reduces_forward_shelf_and_preserves_low_pose_and_pole_rotation():
 assert h.drop_angles(0,True)==(20,-20)
 assert h.drop_angles(1,True)==h.drop_angles(1,False)==(-45,20)
 for u in np.linspace(0,1,25):
  assert abs(sum(h.drop_angles(u,True))-sum(h.drop_angles(u,False)))<1e-12
