from movie_factory.adapters.blender import nihang_grip_fk482 as h,nihang_grip_surface505 as s
import pytest

def test_only_closed_surface_phase_is_exposed():
 assert h.validate(dict(kind=h.KIND,target='mounted leader',phase='surface_diagnostic505'))
 with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='surface_diagnostic505',code='anything'))

def test_source_is_retained534_and_diagnostic_domains_explicit():
 assert s.SOURCE=='d2af68bc28c6fc2ba9e6cac5eb8973762cc96eb61b7830bb24b0f1701cd03dd3'
 assert len(s.OBJECTS)==3 and s.OBJECTS[-1]=='504 static wrist bridge input'

def test_shading_phase_is_closed_and_does_not_author_geometry_mutations():
 import ast
 from pathlib import Path
 assert h.validate(dict(kind=h.KIND,target='mounted leader',phase='surface_smooth505'))
 tree=ast.parse(Path(s.__file__).read_text());f=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='smooth')
 calls=[n for n in ast.walk(f) if isinstance(n,ast.Call)]
 assert not any(isinstance(n.func,ast.Attribute) and n.func.attr in {'from_pydata','to_mesh_clear_geometry','normals_split_custom_set','transform'} for n in calls)
 constants={n.value for n in ast.walk(f) if isinstance(n,ast.Constant) and isinstance(n.value,str)}
 assert {'FACE','EDGE','GRIP505_SMOOTH_PROTECTION'}<=constants

def test_duplicate_node_socket_names_resolve_active_typed_port_or_fail_closed():
 from types import SimpleNamespace as N
 import pytest
 hidden=N(name='Value',type='VALUE',enabled=False,hide=True);active=N(name='Value',type='VECTOR',enabled=True,hide=False);node=N(inputs=[hidden,active],bl_idname='test')
 assert s.active_socket(node,'inputs','Value','VECTOR') is active
 with pytest.raises(ValueError,match='SOCKET_ROLE'):s.active_socket(node,'inputs','Value','VALUE')
 node.inputs.append(N(name='Value',type='VECTOR',enabled=True,hide=False))
 with pytest.raises(ValueError,match='SOCKET_ROLE'):s.active_socket(node,'inputs','Value','VECTOR')

def test_blur_is_forced_to_point_domain_before_corner_normal_setter():
 from pathlib import Path
 import ast
 tree=ast.parse(Path(s.__file__).read_text());f=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='smooth');text=ast.get_source_segment(Path(s.__file__).read_text(),f)
 assert "point_domain.domain='POINT'" in text and "setter.domain='CORNER'" in text
 assert "active_socket(point_domain,'outputs','Value','VECTOR')" in text
 assert "normal_delta<1e-6" in text
