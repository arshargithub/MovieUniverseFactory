import ast
from pathlib import Path
import pytest
from movie_factory.adapters.blender import nihang_grip_fk482 as h

def test_alignment_diagnostic_closed():
    assert h.validate(dict(kind=h.KIND,target='mounted leader',phase='wrist_inspect508'))
    with pytest.raises(ValueError):h.validate(dict(kind=h.KIND,target='mounted leader',phase='wrist_inspect508',code='arbitrary'))

def test_alignment_diagnostic_restores_and_does_not_author_vertices():
    s=Path('src/movie_factory/adapters/blender/nihang_wrist508.py').read_text();ast.parse(s)
    assert 'finally:' in s and 'WRIST508_DIAGNOSTIC_DRIFT' in s and 'WRIST508_EXACT_SOURCE' in s
    assert 'foreach_set(' not in s and '.co =' not in s

def test_fixed_views_keep_actual_source550_camera_matrices():
    import json
    from movie_factory.adapters.blender import nihang_wrist508 as q,nihang_control as c
    import hashlib
    p=Path(q.CAMERAS);assert hashlib.sha256(p.read_bytes()).hexdigest()==q.CAMERAS_SHA
    for view,row in json.loads(p.read_text()).items():
        source=json.loads(Path(row['source']['path']).read_text())[0]
        assert row['matrix']==source['camera_matrix'] and view in c.WRIST508_VIEWS
        recipe=dict(operation='nihang_frames',frame=276,frames=[276],width=768,height=768,samples=8,view=view)
        assert c.validate(recipe)==recipe
        with pytest.raises(ValueError):c.validate(dict(recipe,frame=277,frames=[277]))

def test_fixed_view_aliases_preserve_the_actual_source_renderer():
    import json
    from movie_factory.adapters.blender import nihang_wrist508 as q,nihang_control as c
    for alias,row in json.loads(Path(q.CAMERAS).read_text()).items():
        source=json.loads(Path(row['source']['path']).read_text())[0]
        assert c.render_engine_for_view(alias)==c.render_engine_for_view(source['view'])=='BLENDER_EEVEE'
    assert c.render_engine_for_view('production')=='CYCLES'
    assert c.render_engine_for_view('leader_fullrear455')=='BLENDER_EEVEE'

def test_fixed_camera_constructor_executes_without_blender_or_rig_landmarks(monkeypatch):
    import json,sys,numpy as np
    from types import SimpleNamespace as N
    from movie_factory.adapters.blender import nihang_wrist508 as q
    monkeypatch.setitem(sys.modules,'mathutils',N(Matrix=lambda x:np.asarray(x,float)))
    linked=[]
    fake=N(data=N(cameras=N(new=lambda name:N(name=name)),lights=N(new=lambda name,kind:N(name=name)),objects=N(new=lambda name,data:N(name=name,data=data))),context=N(scene=N(collection=N(objects=N(link=linked.append)))))
    for view,row in json.loads(Path(q.CAMERAS).read_text()).items():
        camera=q.camera(fake,view)
        assert np.array_equal(camera.matrix_world,np.asarray(row['matrix']))
        assert camera.data.type==row['type']
