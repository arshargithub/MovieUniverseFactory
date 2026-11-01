"""Read-only admission and analytic grip-station geometry; no artistic qualification."""
import ast,copy,inspect,math
import numpy as np
import pytest
from movie_factory.adapters.blender import nihang_spear455 as h,nihang_patch
from movie_factory.production_contracts import native_operation

def test_closed_source_inspection_route():
 e=dict(kind=h.KIND,target='mounted leader');assert h.validate(e);r=dict(operation='nihang_patch',frame=333,width=64,height=64,samples=1,edits=[e]);assert nihang_patch.validate(r)
 for extra in [dict(frame=343),dict(offset=.1),dict(target='horse'),dict(code='x')]:
  v=dict(e,**extra)
  with pytest.raises(ValueError):h.validate(v)
 op=dict(id='inspect',**{'class':'control'},requires=[],produces=['transport'],prerequisite_steps=[]);state=dict(brief=dict(production_contract397=dict(operations=[op])));assert native_operation(None,state,'inspect',r,{},{})==op
 for extra in [dict(**{'class':'target'}),dict(produces=['pose_form']),dict(requires=['target_form'])]:
  v=copy.deepcopy(state);v['brief']['production_contract397']['operations'][0].update(extra)
  with pytest.raises(ValueError):native_operation(None,v,'inspect',r,{},{})
 assert h.FRAMES==tuple(range(252,392));source=inspect.getsource(h.run)
 tree=ast.parse(source);assert not any(isinstance(n,ast.Attribute) and isinstance(n.ctx,ast.Store) and n.attr in {'matrix_world','matrix_basis','location','rotation_quaternion','scale'} for n in ast.walk(tree));assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='keyframe_insert' for n in ast.walk(tree))

def test_station_roots_preserve_lengths_target_angle_and_report_unreachable():
 s=np.array([0.,0,0]);e=np.array([.5,0,0]);w=np.array([.75,math.sqrt(3)/4,0]);axis=np.array([1.,0,0]);roots=h.station_candidates(s,e,w,axis);assert len(roots)==2 and roots==sorted(roots,key=abs)
 for t in roots:assert np.linalg.norm(w+t*axis-s)==pytest.approx(math.sqrt(.5),abs=1e-10)
 assert h.angle_degrees(s,e,w)==pytest.approx(120.)
 row=dict(frame=333,shoulder=s,elbow=e,wrist=w,axis_rig_per_world_m=axis);good=h.feasibility(row,roots[0]);assert good['reachable'] and good['angle']==pytest.approx(90.);assert not h.feasibility(row,2.)['reachable']
 assert h.station_candidates(s,e,w,np.array([0.,1.,0]))==[]
 for bad in [([0,0],[0,1,0],[1,1,0],[0,0,1]),([0,0,0],[0,1,0],[1,1,0],[0,0,float('nan')])]:
  with pytest.raises(ValueError):h.station_candidates(*bad)

def test_station_closed_scope_and_phase_specific_native_contract():
 for phase in ['static','transfer']:
  e=dict(kind=h.STATION_KIND,target='mounted leader',phase=phase,offset=-.1562922822027839);assert h.validate_station(e)
  r=dict(operation='nihang_patch',frame=333,width=64,height=64,samples=1,edits=[e]);assert nihang_patch.validate(r)
  op=dict(id='station',**{'class':'target' if phase=='static' else 'integration'},requires=[] if phase=='static' else ['target_form'],produces=['transport'],prerequisite_steps=[]);parent=dict(path='qualified.blend',sha256='a'*64);state=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[dict(kind='target_form',consumer_steps=['station'],artifact=parent)] if phase=='transfer' else [])));assert native_operation(None,state,'station',r,{},{},parent=parent)==op
  for patch in [dict(phase='bypass'),dict(offset=float('nan')),dict(offset=.31),dict(offset=True),dict(source='another'),dict(target='horse')]:
   with pytest.raises(ValueError):h.validate_station(dict(e,**patch))
  bad=copy.deepcopy(state);bad['brief']['production_contract397']['operations'][0]['produces']=['pose_form']
  with pytest.raises(ValueError):native_operation(None,bad,'station',r,{},{})
  if phase=='transfer':
   bad=copy.deepcopy(state);bad['brief']['production_contract397']['operations'][0]['requires']=[]
   with pytest.raises(ValueError):native_operation(None,bad,'station',r,{},{})
 assert h.STATION_SOURCE_DEFINITION=={'source_valid':0} and h.STATION_DEFINITION['horse']==h.STATION_DEFINITION['flag_data']==0

def test_station_elbow_preserves_lengths_and_rejects_unreachable():
 s=np.array([0.,0,0]);e=np.array([.35,.12,0]);w=np.array([.5,.4,0]);nw=w+np.array([0,-.13,0]);ne=np.array(h.station_elbow(s,e,w,nw))
 assert np.linalg.norm(ne-s)==pytest.approx(np.linalg.norm(e-s),abs=1e-10)
 assert np.linalg.norm(nw-ne)==pytest.approx(np.linalg.norm(w-e),abs=1e-10)
 for bad in [s,[4,0,0]]:
  with pytest.raises(ValueError):h.station_elbow(s,e,w,bad)
 # Actual source diagnostic rows are independent inputs; no Blender/art pass.
 import json
 from pathlib import Path
 p=Path('.runtime/factory-native/leader455-c378-arm-inspect455/spear455-inspect.json')
 if p.exists():
  data=json.loads(p.read_text());offset=data['candidates'][0]['offset_world_m']
  for row in data['rows']:
   s,e,w,axis=[np.array(row[k]) for k in ['shoulder','elbow','wrist','axis_rig_per_world_m']];nw=w+axis*offset;ne=h.station_elbow(s,e,w,nw)
   assert np.linalg.norm(np.array(ne)-s)==pytest.approx(np.linalg.norm(e-s),abs=1e-10)
   if row['frame'] in [333,343]:assert h.angle_degrees(s,ne,nw)==pytest.approx(90.,abs=1e-3)
