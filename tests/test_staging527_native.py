"""Finite native vocabulary and unqualified-media scope regressions."""
import pytest
from movie_factory.adapters.blender import nihang_connection519 as a,nihang_control as c

def test_closed_inspection_and_body_profile():
 for phase in ['inspect_staging527','stage_body527','stage_support527']:
  assert a.validate(dict(kind='mounted_connection519',target='mounted leader',phase=phase))
 with pytest.raises(ValueError):a.validate(dict(kind='mounted_connection519',target='mounted leader',phase='stage_body527',yaw=999))
 with pytest.raises(ValueError):a.validate(dict(kind='mounted_connection519',target='mounted leader',phase='arbitrary'))

def test_staging_proof_is_not_unbounded_production_or_hoist():
 q=dict(operation='nihang_frames',view='connection519_stage_reference',frame=276,frames=[276,300],width=640,height=640,samples=4)
 assert c.validate(q)
 c.source_form_use(276,q,'staging527-diagnostic-276:300')
 for bad in [dict(q,view='production'),dict(q,frames=[276,301])]:
  with pytest.raises(ValueError):c.source_form_use(276,bad,'staging527-diagnostic-276:300')
