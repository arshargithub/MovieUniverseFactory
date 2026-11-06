import ast
from pathlib import Path
import pytest
from movie_factory.adapters.blender import nihang_grip_fk482 as h

def test_wrist_diagnostic_is_a_closed_recipe():
 assert h.validate(dict(kind=h.KIND,target='mounted leader',phase='wrist_diagnostic506'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='wrist_diagnostic506',code='arbitrary'))

def test_diagnostic_has_restore_and_no_geometry_authoring_api():
 p=Path('src/movie_factory/adapters/blender/nihang_wrist506.py');s=p.read_text();ast.parse(s)
 assert 'finally:' in s and 'WRIST506_DIAGNOSTIC_GEOMETRY_DRIFT' in s
 assert '.co =' not in s and '.foreach_set(' not in s and 'modifier_apply' not in s
 assert "ctx['source']['sha256']!=SOURCE" in s
