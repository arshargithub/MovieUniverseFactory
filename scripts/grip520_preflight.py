"""Static native-graph preflight only; cannot qualify outputs or authorize jobs."""
from movie_factory import production_knowledge as p
from movie_factory.adapters.blender import nihang_control as control,nihang_patch as patch

def validate(root,brief,steps):
 unit=brief['work_unit'];by_id={s['id']:s for s in steps};seen=set();count=0
 for step in steps:
  recipe=p.read_json(root,step['native_recipe']['path'])
  assert recipe['operation'] in unit['operations'],('UNIT_UNDECLARED_OPERATION',step['id'])
  (patch if recipe['operation']=='nihang_patch' else control).validate(recipe)
  assert set(step['depends_on'])<=seen
  for edit in recipe.get('edits',[]):assert edit['kind'] in unit['edit_kinds']
  if recipe['operation'] in {'nihang_frames','nihang_render','nihang_evidence517'}:
   assert any(p.read_json(root,by_id[d]['native_recipe']['path'])['operation'] in {'nihang_save','nihang_patch'} for d in step['depends_on']),('RENDER_REQUIRES_REVIEWED_NATIVE',step['id'])
  seen.add(step['id']);count+=1
 return dict(steps=count,scope='Static operation/view/boundary/dependency coverage only; actual native outputs and review still required.')
