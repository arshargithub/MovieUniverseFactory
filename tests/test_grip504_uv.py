"""Regression for the actual529UV enumeration failure; not bpy qualification."""
import ast
from pathlib import Path
from movie_factory.adapters.blender import nihang_grip_join503 as j

def test_no_unsupported_active_enum_and_preserved_named_source():
    tree=ast.parse(Path(j.__file__).read_text())
    literals={n.value for n in ast.walk(tree) if isinstance(n,ast.Constant) and isinstance(n.value,str)}
    assert 'ACTIVE' not in literals
    assert '502 featureless pigment only' in literals
    assigns=[n for n in ast.walk(tree) if isinstance(n,ast.Assign)]
    fields={n.attr:n for a in assigns for n in a.targets if isinstance(n,ast.Attribute)}
    assert {'layers_uv_select_src','layers_uv_select_dst','active_render','active_index'}<=fields.keys()
    assert 'GRIP503_SURFACE_CHANGED_GEOMETRY' in literals
