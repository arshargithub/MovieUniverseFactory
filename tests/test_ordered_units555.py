import sqlite3
import json
from pathlib import Path
import pytest
from movie_factory import ordered_units555 as ordered, output_review485 as ledger, production_knowledge as pk

def test_successor_requires_exact_cleared_parent_and_cannot_skip_a_unit(tmp_path,monkeypatch):
    con=sqlite3.connect(':memory:');ledger.install(con)
    a={'operation':'nihang_patch','edits':['shape']};b={'operation':'nihang_patch','edits':['dress']}
    f=tmp_path/'package.json';f.write_text(json.dumps({'units':[{'name':'beard','edit_recipes':[pk.digest(a)]},{'name':'cloth','edit_recipes':[pk.digest(b)]}]}))
    ref={'path':'package.json','sha256':pk.file_hash(f)};task={'task':'actor','brief':{'micro_unit555':{'definition':ref,'unit':'beard'}}}
    ledger.append(con,'p','ordered555_plan',{'task':'actor','definition':ref})
    ordered.before_edit(tmp_path,con,task,a,{'source':1})
    with pytest.raises(ValueError,match='UPSTREAM'):ordered.before_edit(tmp_path,con,task,b,{'source':1})
    native={'path':'accepted','sha256':'one'}
    ledger.append(con,'c','ordered555_clear',{'definition':ref,'unit':'beard','native':native,'receipt':{'id':'abc'}})
    with pytest.raises(ValueError,match='PARENT_HAS_OPEN'):ordered.before_handoff(tmp_path,con,task,'director_review')
    with pytest.raises(ValueError,match='WRONG_OR_MISSING'):ordered.before_edit(tmp_path,con,task,b,native)
    task['brief']['micro_unit555']['unit']='cloth'
    with pytest.raises(ValueError,match='DEPENDENCY_NATIVE'):ordered.before_edit(tmp_path,con,task,b,{'path':'bad'})
    with pytest.raises(ValueError,match='POST_EXECUTION_RECEIPT_REQUIRED'):ordered.before_edit(tmp_path,con,task,b,native)
    monkeypatch.setattr(ledger,'_receipt',lambda root,con,r,acceptance_required: {'visual_verdict':'PASS'})
    ordered.before_edit(tmp_path,con,task,b,native)
    ledger.append(con,'d','ordered555_reopen',{'definition':ref,'unit':'beard'})
    with pytest.raises(ValueError,match='UPSTREAM'):ordered.before_edit(tmp_path,con,task,b,native)

def test_multiple_declared_outcomes_require_registered_order_even_for_new_edit_types(tmp_path):
    con=sqlite3.connect(':memory:');ledger.install(con)
    state={'task':'actor','brief':{'parent_package554':{'outcomes':['beard','cloth']}}}
    with pytest.raises(ValueError,match='REGISTER_DEPENDENCIES_FIRST'):
        ordered.before_edit(tmp_path,con,state,{'operation':'new_asset_edit'},None)
    ordered.before_edit(tmp_path,con,state,{'operation':'nihang_render'},None)

def test_static_review_cannot_replace_motion_or_bypass_outstanding_units(tmp_path):
    con=sqlite3.connect(':memory:');ledger.install(con)
    queue=dict(status='AWAITING_DIRECTOR_STATIC_REVIEW',ordered_static555=True,
               director_approved=False,production_approved=False,open_visible_defects=[])
    state={'task':'actor','brief':{'production_contract397':{'criteria':[{'human_av':True}]}}}
    with pytest.raises(ValueError,match='STATIC_ONLY'):
        ordered.validate_static_queue(tmp_path,con,state,queue)
    state['brief']['production_contract397']['criteria'][0]['human_av']=False
    with pytest.raises(ValueError,match='PARENT_HAS_OPEN_UNIT'):
        ordered.validate_static_queue(tmp_path,con,state,queue)
    with pytest.raises(ValueError,match='STATIC_PENDING_ONLY'):
        ordered.validate_static_queue(tmp_path,con,state,dict(queue,director_approved=True))


def test_prepending_a_new_unit_preserves_the_original_order_and_any_clearances(tmp_path):
    from contextlib import nullcontext
    from types import SimpleNamespace

    def bind(name, content):
        path = tmp_path / name
        path.write_text(json.dumps(content))
        return {'path': name, 'sha256': pk.file_hash(path)}

    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    ledger.install(db)
    controller = SimpleNamespace(root=tmp_path, transaction=lambda: nullcontext(db))
    authority = bind('old.json', 'Repair the groom')
    current = bind('new.json', 'Seat the turban on the same actor')
    reference = bind('reference.json', 'approved design')
    def unit(name):
        return dict(name=name, target=name, edit_recipes=[name], references=[reference])
    base = dict(task='actor', authority=authority, units=[unit('beard'), unit('drape')])
    prior = bind('package0.json', base)
    ordered.register(controller, 'actor', prior, 'initial')
    expanded = dict(base, authority=current, previous=prior, units=[unit('crown'), *base['units']])
    new = bind('package1.json', expanded)
    with pytest.raises(ValueError, match='PACKAGE_ALREADY_REGISTERED'):
        ordered.register(controller, 'actor', new, 'overwriting')
    swapped = bind('wrong.json', dict(expanded, units=[unit('crown'), *reversed(base['units'])]))
    with pytest.raises(ValueError, match='PRESERVE_OPEN_PACKAGE'):
        ordered.register(controller, 'actor', swapped, 'swap', prepend_to=prior)
    ordered.register(controller, 'actor', new, 'prepend', prepend_to=prior)
    ledger.append(db, 'cleared', 'ordered555_clear', dict(definition=new, unit='crown'))
    later = bind('third.json', dict(expanded, previous=new, units=[unit('nose'), *expanded['units']]))
    with pytest.raises(ValueError, match='PRESERVE_OPEN_PACKAGE'):
        ordered.register(controller, 'actor', later, 'would-discard-clearance', prepend_to=new)

def test_alternative_is_scoped_to_its_exact_open_unit_and_window(tmp_path):
    con = sqlite3.connect(':memory:')
    ledger.install(con)
    recipe = dict(operation='nihang_patch', edits=['separate leather'])
    plan = tmp_path/'order.json'
    plan.write_text(json.dumps({'units':[{'name':'jacket','edit_recipes':['old']}, {'name':'shamla','edit_recipes':['later']}]}))
    bound = dict(path=plan.name, sha256=pk.file_hash(plan))
    ledger.append(con, 'order','ordered555_plan', dict(task='rider',definition=bound))
    ledger.append(con, 'switch','ordered555_alternative', dict(task='rider',definition=bound,unit='jacket',recipe=pk.digest(recipe),window='strap'))
    state = dict(task='rider',brief=dict(checkpoint569='strap',micro_unit555=dict(unit='jacket',definition=bound)))
    ordered.before_edit(tmp_path,con,state,recipe,None)
    state['brief']['checkpoint569']='next'
    with pytest.raises(ValueError,match='UPSTREAM_REVIEW_REQUIRED'):
        ordered.before_edit(tmp_path,con,state,recipe,None)
