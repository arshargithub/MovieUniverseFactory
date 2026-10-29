from pathlib import Path
from types import SimpleNamespace as NS
import pytest
from movie_factory.adapters.blender import original_material417 as m,nihang_patch as patch
from movie_factory import production_contracts as pc
from movie_factory.production_workflow import Blocked
E={'kind':'mounted_original_material417','target':'horse'}
def test_visibility_only_payload_closed():
 m.validate(E);patch.validate(dict(operation='nihang_patch',frame=319,width=960,height=960,samples=8,edits=[E]))
 for field in ['path','code','material','normal_policy','vertices']:
  with pytest.raises(ValueError):m.validate(dict(E,**{field:'arbitrary'}))
 for target in ['horse.rig','other','../horse']:
  with pytest.raises(ValueError):m.validate(dict(E,target=target))
def test_control_cannot_claim_art_or_fitting():
 op=dict(id='source',**{'class':'control'},requires=[],produces=['transport']);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 pc.native_operation(None,s,'source',dict(edits=[E]),{}, {})
 for key,value in [('class','target'),('requires',['target_form']),('produces',['transport','target_form'])]:
  s['brief']['production_contract397']['operations']=[dict(op,**{key:value})]
  with pytest.raises(Blocked):pc.native_operation(None,s,'source',dict(edits=[E]),{}, {})
def test_corrective_plus_original_coat_remains_unqualified_authoring():
 op=dict(id='candidate',**{'class':'target'},requires=[],produces=['transport']);s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])));recipe=dict(edits=[dict(kind='mounted_manual412_field',target='horse',mode='apply'),E]);pc.native_operation(None,s,'candidate',recipe,{}, {})
 s['brief']['production_contract397']['operations'][0]['produces']=['target_form']
 with pytest.raises(Blocked):pc.native_operation(None,s,'candidate',recipe,{}, {})
def test_registered_handler_dispatch_owner_guard(monkeypatch):
 import importlib.util
 marker=NS(run=lambda *args:{'synthetic':True});monkeypatch.setattr(importlib.util,'module_from_spec',lambda x:marker);monkeypatch.setattr(importlib.util,'spec_from_file_location',lambda *a:NS(loader=NS(exec_module=lambda x:None)))
 b=NS(data=NS(objects={'horse':object(),'horse.rig':object()}),context=NS(scene=NS(frame_set=lambda x:None),view_layer=NS(update=lambda:None)))
 assert patch.apply(b,dict(frame=319,edits=[E]))==[{'material417':{'synthetic':True}}]
 b.data.objects.pop('horse.rig')
 with pytest.raises(ValueError):patch.apply(b,dict(frame=319,edits=[E]))
