import ast,json
from pathlib import Path
import numpy as np
from movie_factory.adapters.blender import nihang_grip_donor502 as d
from movie_factory.adapters.blender.nihang_grip_trim502 import inside

ROOT=Path(__file__).resolve().parents[1]

def test_actual_native_wrist_samples_discriminate_wrong_coordinate_role():
    f=json.loads((ROOT/'results/grip503-axis/axis-regression-fixture.json').read_text())
    pts=np.array(f['points']);w=np.array(f['wrist'])
    assert len(pts)==4
    assert not inside(pts,w,np.array(f['wrong_rest_axis'])).any()
    assert inside(pts,w,np.array(f['posed_axis'])).all()

def test_mask_and_trim_consume_posed_axis_not_rest_axis():
    tree=ast.parse(Path(d.__file__).read_text())
    run=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='run')
    trims=[n for n in ast.walk(run) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='trim']
    assert len(trims)==1 and isinstance(trims[0].args[3],ast.Name)
    assert trims[0].args[3].id=='forearm_direction'
    stores={n.id for n in ast.walk(run) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store)}
    assert 'direction' not in stores and {'rest_direction','forearm_direction'}<=stores
    assert 'GRIP502_POSED_AXIS_ROLE' in Path(d.__file__).read_text()
