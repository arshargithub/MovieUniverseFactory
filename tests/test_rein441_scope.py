import copy,json
from pathlib import Path
import pytest

def test_static_child_names_do_not_require_fake_temporal_poses():
 from movie_factory import work_units as w
 import inspect
 source=inspect.getsource(w.validate)
 assert "current.get('proof_kind') == 'target_form'" in source
 # Real production static plan has a single declared333pose and only target
 # form output; changing it to a moving proof must fail the pose-count gate.
 root=Path(__file__).parents[1];p=root/'results/nihang429-leader/c366-brief.json'
 if not p.exists():pytest.skip('Local441plan absent')
 b=json.loads(p.read_text());assert w.validate(b)
 bad=copy.deepcopy(b);next(x for x in bad['production_contract397']['scope']['children'] if x['id']=='HR-source441')['proof_kind']='pose_form'
 with pytest.raises(ValueError,match='UNIT_APPEARANCE_POSES'):w.validate(bad)

def test_rein_actual_prop_control_views_are_closed():
 from movie_factory.adapters.blender.nihang_control import validate
 for v in ['rein441_R_A','rein441_R_B','rein441_R_edge','rein441_R_chain','rein441_R_reverse_chain']:
  assert validate(dict(operation='nihang_frames',frame=333,frames=[333],width=576,height=576,samples=8,view=v))
 with pytest.raises(ValueError):validate(dict(operation='nihang_frames',frame=333,frames=[333],width=576,height=576,samples=8,view='rein441_arbitrary'))
