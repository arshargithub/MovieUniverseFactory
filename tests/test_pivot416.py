from pathlib import Path
import pytest
from movie_factory.adapters.blender import horse_pivot416 as m,nihang_patch as patch
from movie_factory import production_contracts as pc
from movie_factory.production_workflow import Blocked
ROOT=Path(__file__).resolve().parents[1]
E=dict(kind='mounted_pivot416',target='horse.rig',mode='apply')
def test_closed_pose_scope():
 m.validate(E);d=m.read_case(ROOT);assert 334<=d['target_frame']<=363;assert all(abs(k[s])<=25 for k in d['keys'] for s in ['L','R'])
 for key in ['code','path','bone','angle','frame']:
  with pytest.raises(ValueError):m.validate(dict(E,**{key:None}))
 for mode in ['zero','apply']:patch.validate(dict(operation='nihang_patch',frame=336,width=960,height=960,samples=8,edits=[dict(E,mode=mode)]))
def test_pose_counterfactual_never_claims_form_from_transport():
 op=dict(id='apply',**{'class':'target'},requires=[],produces=['transport']);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 for edits in [[E],[E,dict(kind='mounted_anatomy386_clay',target='horse')]]:pc.native_operation(None,s,'apply',dict(edits=edits),{}, {})
 s['brief']['production_contract397']['operations']=[dict(op,produces=['pose_form'])]
 with pytest.raises(Blocked):pc.native_operation(None,s,'apply',dict(edits=[E]),{}, {})

def test_elbow_plane_preserves_lengths_endpoints_and_reverses():
 import numpy as np
 s=np.array([.2,-.8,1.43]);e=np.array([.2,-.49,1.36]);w=np.array([.2,-.69,.91])
 for a in [-25,-10,0,10,25]:
  q=m.plane_point(s,e,w,a)
  assert abs(np.linalg.norm(q-s)-np.linalg.norm(e-s))<1e-10
  assert abs(np.linalg.norm(q-w)-np.linalg.norm(e-w))<1e-10
  assert np.max(abs(m.plane_point(s,q,w,-a)-e))<1e-10
 with pytest.raises(ValueError):m.plane_point(s,e,s,10)
