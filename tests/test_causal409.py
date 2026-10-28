"""Closed diagnostic boundary and retained lineage replay, no live/native call."""
import numpy as np
import pytest
from movie_factory.adapters.blender import horse_causal409 as h,nihang_patch as p

@pytest.mark.parametrize('source',['old42','new80'])
def test_fixed_source_payload(source):
 e=dict(kind='mounted_causal409_export',target='horse',source=source);h.validate(e)
 p.validate(dict(operation='nihang_patch',frame=326 if source=='old42' else 339,width=640,height=640,samples=8,edits=[e]))

@pytest.mark.parametrize('fault',['path','code','frame','repair','url'])
def test_no_unbound_payload(fault):
 with pytest.raises(ValueError):h.validate(dict(kind='mounted_causal409_export',target='horse',source='old42',**{fault:'arbitrary'}))

def test_unknown_source_rejected():
 with pytest.raises(ValueError):h.validate(dict(kind='mounted_causal409_export',target='horse',source='other'))

def test_wrong_pinned_file_fails(tmp_path):
 p=tmp_path/'x.blend';p.write_bytes(b'not a pinned source')
 with pytest.raises(ValueError,match='SOURCE_HASH'):h.pinned(tmp_path,('x.blend','0'*64))


def test_causal_registration_cannot_claim_anatomy_or_fit():
 from movie_factory import production_contracts as pc
 from movie_factory.production_workflow import Blocked
 recipe=dict(edits=[dict(kind='mounted_causal409_export')])
 op=dict(id='inspect',**{'class':'control'},requires=[],produces=['transport'])
 s=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
 pc.native_operation(None,s,'inspect',recipe,{}, {})
 for bad in [dict(op,produces=['target_form']),dict(op,**{'class':'fit'})]:
  s['brief']['production_contract397']['operations']=[bad]
  with pytest.raises(Blocked,match='TRANSPORT_ONLY'):pc.native_operation(None,s,'inspect',recipe,{}, {})


def test_existing_owner_preflight_reaches_diagnostic(monkeypatch):
 from types import SimpleNamespace as NS
 import importlib.util
 fake=NS(run=lambda *args: {'synthetic_diagnostic':True})
 monkeypatch.setattr(importlib.util,'module_from_spec',lambda spec:fake)
 monkeypatch.setattr(importlib.util,'spec_from_file_location',lambda *args:NS(loader=NS(exec_module=lambda m:None)))
 recipe={'frame':326,'edits':[dict(kind='mounted_causal409_export',target='horse',source='old42')]}
 bpy=NS(data=NS(objects={'horse':object(),'horse.rig':object()}),context=NS(scene=NS(frame_set=lambda f:None),view_layer=NS(update=lambda:None)))
 assert p.apply(bpy,recipe)[0]['causal409']=={'synthetic_diagnostic':True}
 with pytest.raises(ValueError,match='OWNERS'):p.apply(NS(data=NS(objects={})),recipe)
