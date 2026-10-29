"""Closed inspection and transport classification; no live Blender/provider."""
import pytest
from types import SimpleNamespace as NS
from movie_factory.adapters.blender import horse_forward412 as f,nihang_patch as p
from movie_factory import production_contracts as pc
from movie_factory.production_workflow import Blocked
E={'kind':'mounted_forward412_inspect','target':'horse'}
def test_closed_payload_and_outer_registration():
 f.validate(E);p.validate(dict(operation='nihang_patch',frame=283,width=512,height=512,samples=8,edits=[E]))
@pytest.mark.parametrize('field',['code','path','frames','strength'])
def test_no_extra_fields(field):
 with pytest.raises(ValueError):f.validate(dict(E,**{field:'not allowed'}))
def test_existing_owners_reach_export_handler(monkeypatch):
 import importlib.util
 module=NS(inspect=lambda *a:{'synthetic':True})
 monkeypatch.setattr(importlib.util,'module_from_spec',lambda s:module)
 monkeypatch.setattr(importlib.util,'spec_from_file_location',lambda *a:NS(loader=NS(exec_module=lambda m:None)))
 bpy=NS(data=NS(objects={'horse':object(),'horse.rig':object()}),context=NS(scene=NS(frame_set=lambda f:None),view_layer=NS(update=lambda:None)))
 assert p.apply(bpy,{'frame':283,'edits':[E]})==[{'forward412':{'synthetic':True}}]
 with pytest.raises(ValueError):p.apply(NS(data=NS(objects={})),{'frame':283,'edits':[E]})
def test_export_transport_cannot_be_anatomy_proof():
 op={'id':'source','class':'control','requires':[],'produces':['transport']};state={'brief':{'production_contract397':{'operations':[op],'input_proofs':[]}}}
 pc.native_operation(None,state,'source',{'edits':[E]},{},{})
 for key,val in [('produces',['target_form']),('class','fit')]:
  bad=dict(op,**{key:val});state['brief']['production_contract397']['operations']=[bad]
  with pytest.raises(Blocked):pc.native_operation(None,state,'source',{'edits':[E]},{},{})
