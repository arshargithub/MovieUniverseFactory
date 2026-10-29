"""Closed explicit manualfield; no live Blender or externalcalls."""
from pathlib import Path
from types import SimpleNamespace as NS
import pytest,numpy as np,json,re
from movie_factory.adapters.blender import horse_manual412 as m,nihang_patch as patch
from movie_factory import production_contracts as pc
from movie_factory.production_workflow import Blocked
ROOT=Path(__file__).resolve().parents[1]
E=dict(kind='mounted_manual412_field',target='horse',mode='apply')
def test_case_finite_and_local():
 d,fields=m.read_fields(ROOT);ids,v,k=fields[0];assert 1<=len(ids)<=800;assert np.linalg.norm(v,axis=1).max()<.14;assert np.all(np.diff(k[:,0])>0);assert np.isfinite(k).all()
 t=np.arange(276,d['previous_frontier']+.01,.5);actual=m.expected_field(t,fields)
 if d.get('previous_cages'):
  previous=re.search(r'horse416-c(\d+)-apply',d['previous_cages']['path']).group(1)
  old=json.loads((ROOT/f'results/horse417/cases/c{previous}.json').read_text())
  prior=[(np.array(x['vertex_ids']),np.array(x['vectors_m']),np.array(x['knots'])) for x in old['fields']]
  assert np.allclose(actual,m.expected_field(t,prior),atol=3e-6)
 else:assert not actual.any()
 assert np.linalg.norm(m.expected_field(np.array([d['target_frame']]),fields),axis=2).max()>0
def test_payload_closed_and_zero_supported():
 for mode in ['zero','apply']:m.validate(dict(E,mode=mode));patch.validate(dict(operation='nihang_patch',frame=337,width=960,height=960,samples=8,edits=[dict(E,mode=mode)]))
 for key in ['code','path','vertices','strength','frames']:
  with pytest.raises(ValueError):m.validate(dict(E,**{key:None}))
 with pytest.raises(ValueError):m.validate(dict(E,mode='other'))
def test_actual_handler_reached_with_owner_preflight(monkeypatch):
 import importlib.util
 obj=NS(run=lambda *args:{'synthetic':True});monkeypatch.setattr(importlib.util,'module_from_spec',lambda x:obj);monkeypatch.setattr(importlib.util,'spec_from_file_location',lambda *a:NS(loader=NS(exec_module=lambda m:None)))
 b=NS(data=NS(objects={'horse':object(),'horse.rig':object()}),context=NS(scene=NS(frame_set=lambda x:None),view_layer=NS(update=lambda:None)))
 assert patch.apply(b,dict(frame=337,edits=[E]))==[{'manual412':{'synthetic':True}}]
def test_manualtarget_cannot_claim_existing_form_or_cache():
 op=dict(id='apply',**{'class':'target'},requires=[],produces=['transport']);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 pc.native_operation(None,s,'apply',dict(edits=[E]),{}, {})
 for key,val in [('class','fit'),('produces',['target_form']),('requires',['pose_form'])]:
  s['brief']['production_contract397']['operations']=[dict(op,**{key:val})]
  with pytest.raises(Blocked):pc.native_operation(None,s,'apply',dict(edits=[E]),{}, {})

def test_incremental_fields_preserve_prior_prefix_and_reject_unsafe_sum():
 ids=np.array([1]);k=np.array([[335,0],[336,1]]);a=(ids,np.array([[0,.02,0]]),k);b=(ids,np.array([[0,0,.03]]),np.array([[336,0],[337,1]]));t=np.array([335,335.5,336,336.5,337]);old=m.expected_field(t,[a]);new=m.expected_field(t,[a,b]);assert np.array_equal(old[:3],new[:3]);assert np.array_equal(m.expected_field(t,[a,b],True),np.zeros_like(new))
 with pytest.raises(ValueError):m.expected_field(t,[(ids,np.array([[.1,0,0]]),k)]*2)

def test_clay_is_diagnostic_not_anatomy_proof():
 op=dict(id='clay',**{'class':'control'},requires=[],produces=['transport']);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])));e=dict(kind='mounted_anatomy386_clay',target='horse')
 pc.native_operation(None,s,'clay',dict(edits=[e]),{}, {})
 for key,val in [('class','fit'),('produces',['target_form'])]:
  s['brief']['production_contract397']['operations']=[dict(op,**{key:val})]
  with pytest.raises(Blocked):pc.native_operation(None,s,'clay',dict(edits=[e]),{}, {})
