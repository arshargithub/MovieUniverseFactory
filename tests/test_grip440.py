import copy,json
from pathlib import Path
import pytest
from movie_factory.adapters.blender import nihang_grasp440 as h,nihang_patch
from movie_factory.production_contracts import native_operation

def recipe():
    r=json.loads((Path(__file__).parents[1]/'results/nihang439-grasp/c362-target439-recipe.json').read_text())
    r['edits'][0].update(kind=h.KIND,phase='transfer',source=copy.deepcopy(h.SOURCE))
    return r

def test_transfer_has_exact_closed_source_and_phase():
    r=recipe();assert nihang_patch.validate(r)
    for changed in [dict(source=dict(h.SOURCE,path='/tmp/arbitrary.blend')),dict(source=dict(h.SOURCE,sha256='0'*64)),dict(phase='static'),dict(code='x')]:
        e=copy.deepcopy(r['edits'][0]);e.update(changed)
        with pytest.raises(ValueError):h.validate(e)

def test_transfer_consumes_native_qualified_form_not_transport():
    r=recipe();parent=dict(path='qualified.blend',sha256='a'*64)
    op=dict(id='transfer',**{'class':'integration'},requires=['target_form'],produces=['transport'],prerequisite_steps=[])
    state=dict(brief=dict(production_contract397=dict(operations=[op],input_proofs=[dict(kind='target_form',consumer_steps=['transfer'],artifact=parent)])))
    assert native_operation(None,state,'transfer',r,{}, {},parent=parent)==op
    for bad in [dict(requires=[]),dict(requires=['transport']),dict(produces=['pose_form']),dict(**{'class':'target'})]:
        s=copy.deepcopy(state);s['brief']['production_contract397']['operations'][0].update(bad)
        with pytest.raises(ValueError):native_operation(None,s,'transfer',r,{}, {},parent=parent)
    with pytest.raises(ValueError):native_operation(None,state,'transfer',r,{}, {},parent=dict(parent,sha256='b'*64))

def test_both_transfer_and_base_guard_contracts_are_required(tmp_path):
    import shutil,sqlite3
    from movie_factory import failure_recovery438 as f,production_knowledge as pk
    root=Path(__file__).parents[1]
    bind=lambda p:dict(path=p,sha256=pk.file_hash(tmp_path/p))
    (tmp_path/'authority.md').write_text('Synthetic test authority')
    b=dict(intent='transfer',protected=['horse'],references=[],requirements=[],work_unit=dict(allowed_domains=['hand'],frozen_domains=['horse']),production_contract397=dict(criteria=[],operations=[dict(id='transfer')]))
    writer='src/movie_factory/failure_recovery438.py';p=tmp_path/writer;p.parent.mkdir(parents=True);shutil.copyfile(root/writer,p)
    guards=[]
    for module,guard in [(h,'GRASP440_SOURCE_FORM'),(h.base,'GRASP439_PRESERVATION')]:
        name=Path(module.__file__).name;handler='src/movie_factory/adapters/blender/'+name;p=tmp_path/handler;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(root/handler,p)
        proof=dict(status='PASS',guard=guard,definition=module.GUARD_DEFINITION,handler=bind(handler),writer=bind(writer),checks={'fixture':True})
        fn=guard+'.json';(tmp_path/fn).write_text(json.dumps(proof));guards.append(dict(id=guard,definition=module.GUARD_DEFINITION,handler=bind(handler),writer=bind(writer),qualification=bind(fn)))
    b['production_contract397']['failure_policy438']=dict(version=1,scope_digest=f.scope_digest(b),authority=bind('authority.md'),purpose='production',guards=guards)
    assert f.native_admission(tmp_path,sqlite3.connect(':memory:'),dict(brief=b),'transfer',recipe()) is None
    for index in [0,1]:
        q=copy.deepcopy(b);q['production_contract397']['failure_policy438']['guards'].pop(index)
        with pytest.raises(f.RecoveryError):f.native_admission(tmp_path,sqlite3.connect(':memory:'),dict(brief=q),'transfer',recipe())
