import numpy as np
from movie_factory.adapters.blender.sikh_crowd_quiet_edge import body_fraction, foot_path
from movie_factory.adapters.blender import sikh_crowd


def test_short_first_placement_remains_supported_on_both_sides_of_cut():
    frames=range(357,406)
    feet=np.array([[foot_path(n,f) for n in range(2)] for f in frames])
    x=np.array([.61,.87])+feet[:,:,0]*np.array([.54,.55])
    assert np.max(x[:20,1]-x[:20,0]) < .48
    assert np.min(np.diff(feet[:,:,0],axis=0))>=0
    assert np.min(np.diff([body_fraction(f) for f in frames]))>=0
    assert np.all(np.min(feet[:,:,1],axis=1)<.0001)
    assert np.all(feet[0,:,0]==0) and np.all(feet[-1,:,0]==1)
    assert max(feet[:20,1,1])>.03


def test_compact_placement_has_only_one_admitted_guard():
    import pytest
    from movie_factory.adapters.blender import nihang_patch
    edit=dict(kind='sikh_crowd_narrow',target='FOOT WARRIOR 0',phase='compact_placement_at_road_edge')
    recipe=dict(operation='nihang_patch',frame=357,edits=[edit],width=540,height=960,samples=8)
    nihang_patch.validate(recipe)
    with pytest.raises(ValueError):
        nihang_patch.validate(dict(recipe,edits=[dict(edit,target='FOOT WARRIOR 8')]))


def test_crowd_worker_can_load_the_step_module_as_a_standalone_handler():
    # The worker imports sikh_crowd by path, outside a Python package.
    import ast
    from pathlib import Path
    tree=ast.parse(Path(sikh_crowd.__file__).read_text())
    imports=[node for node in ast.walk(tree) if isinstance(node,ast.ImportFrom)
             and (node.module or '').endswith('sikh_crowd_quiet_edge')]
    assert len(imports)==1
    assert imports[0].level==0 and imports[0].module.startswith('movie_factory.adapters.blender.')
