import pytest
from movie_factory.adapters.blender import nihang_tail426 as tail
from movie_factory.adapters.blender import nihang_patch as patch


@pytest.mark.parametrize('change', [dict(target='horse.rig'), dict(kind='exec'),
                                  dict(code='print(1)'), dict(path='/tmp/a')])
def test_inspection_vocabulary_is_closed(change):
    edit = dict(kind='mounted_tail426_inspect', target='horse')
    edit.update(change)
    with pytest.raises(ValueError):
        tail.validate(edit)


def test_tail_inspection_is_integrated_with_validated_patch():
    recipe = dict(operation='nihang_patch', frame=333, width=720, height=1280,
                  samples=16, edits=[dict(kind='mounted_tail426_inspect', target='horse')])
    assert patch.validate(recipe) == recipe


@pytest.mark.parametrize('kind,classification,produces,valid',[
 ('mounted_tail426_inspect','control',['transport'],True),
 ('mounted_tail426_inspect','target',['transport'],False),
 ('mounted_tail426_build','target',['transport'],True),
 ('mounted_tail426_build','control',['transport'],False),
 ('mounted_tail426_build','target',['pose_form'],False),
 ('mounted_tail426_build','finish',['transport'],False),
])
def test_tail_authoring_cannot_self_qualify_art(tmp_path,kind,classification,produces,valid):
    from movie_factory.production_contracts import native_operation
    op=dict(id='tail',**{'class':classification},requires=[],produces=produces,prerequisite_steps=[])
    state=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[])))
    recipe=dict(edits=[dict(kind=kind,target='horse')])
    if valid:assert native_operation(tmp_path,state,'tail',recipe,{}, {})==op
    else:
        with pytest.raises(ValueError):native_operation(tmp_path,state,'tail',recipe,{}, {})
