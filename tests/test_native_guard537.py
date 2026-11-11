"""Synthetic transport tests; no native worker or perceptual qualification."""
import copy
import json
import sqlite3

import pytest

from movie_factory import native_guard537 as g, production_knowledge as p
from movie_factory import native_admission as native, quality_readiness511 as q


@pytest.fixture
def case(tmp_path, monkeypatch):
    def put(name, value):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))
        return dict(path=name, sha256=p.file_hash(path))
    parent = put('parent.blend', 'synthetic parent')
    asset = put('native/scene.blend', 'synthetic asset')
    recipe = dict(operation='nihang_patch', frame=330, edits=[dict(
        kind='mounted_connection519', target='mounted leader', phase='inspect_rein_form532')])
    rb = put('recipe.json', recipe)
    job = dict(recipe=recipe, parent_native=str(tmp_path / parent['path']))
    put('native/job.json', job)
    value = dict(guard_status='PASS', source_role='current536_form_regression_only',
                 frame=330, artistic_acceptance=False, production_parent=False,
                 world_contact_qualification=False,
                 source=dict(path=str(tmp_path / parent['path']), sha256=parent['sha256']),
                 raw_before={'x':'same'}, raw_after={'x':'same'}, source_actions_unchanged=True,
                 source_object_world_error=0, copy_world_reconstruction_error_m=0,
                 copy_vertex_count=3, copy_triangle_count=100,
                 source_vertex_ids=[0, 1, 2], copy_triangles=[[0,1,2]]*100,
                 copy_local_vertices=[[0,0,0],[1,0,0],[0,1,0]],
                 source_world_vertices=[[0,0,0],[1,0,0],[0,1,0]],
                 hand_local_surface={'origin':[0,0,0]}, retained_geometry='x'*2_000_001)
    binding = put('native/reinform532.json', value)
    spec = dict(path=binding['path'], sha256=binding['sha256'],
                size=(tmp_path / binding['path']).stat().st_size,
                run='producer', task='task', cycle=765, handler='fixed',
                native_sha256=asset['sha256'], source_sha256=parent['sha256'])
    monkeypatch.setattr(g, 'EXACT', spec)
    monkeypatch.setattr(native, 'engine_digest', lambda: 'fixed')
    con = sqlite3.connect(':memory:')
    con.execute('CREATE TABLE native_runs(id TEXT,record TEXT)')
    con.execute('CREATE TABLE native_reviews(run TEXT,record TEXT)')
    run = dict(id='producer', task='task', cycle=765, status='RETURNED',
               handler_digest='fixed', artifacts={'native':asset}, parent=parent,
               recipe=rb, job_digest=p.digest(job))
    review = dict(verdict='PASS', open_defects=[], proof_kinds397=['transport'],
                  run_digest=p.digest(run), evidence={'readback':binding, 'native':asset})
    def records():
        con.execute('DELETE FROM native_runs'); con.execute('DELETE FROM native_reviews')
        con.execute('INSERT INTO native_runs VALUES(?,?)', ('producer',json.dumps(run)))
        con.execute('INSERT INTO native_reviews VALUES(?,?)', ('producer',json.dumps(review)))
    records()
    return tmp_path, con, dict(task='task'), binding, asset, value, spec, run, review, put, records


def test_registered_large_guard_is_bounded_projection(case):
    root, con, state, binding, asset, *_ = case
    result = g.read(root, con, state, binding, asset)
    assert result['guard_status'] == 'PASS'
    assert len(json.dumps(result)) < 1000
    with pytest.raises(ValueError, match='INVENTORY_BOUND'):
        q.read(root, binding)


@pytest.mark.parametrize('field', ['task','hash','size','native','producer','engine','review','review_digest','source'])
def test_identity_failures_are_not_waivers(case, field):
    root, con, state, binding, asset, value, spec, run, review, put, records = case
    if field == 'task': state['task']='other'
    if field == 'hash': binding=dict(binding,sha256='0'*64)
    if field == 'size': spec['size']+=1
    if field == 'native': asset=dict(asset,sha256='0'*64)
    if field == 'producer': run['status']='FAILED'
    if field == 'engine': run['handler_digest']='stale'
    if field == 'review': review['verdict']='FAIL'
    if field == 'review_digest': review['run_digest']='stale'
    if field == 'source': run['parent']['sha256']='0'*64
    records()
    with pytest.raises(ValueError): g.read(root,con,state,binding,asset)


@pytest.mark.parametrize('mutation', ['path','scope','raw','actions','scalar','nonfinite','reconstruction','indices','count','ids','origin'])
def test_corrupt_geometry_and_failed_guards_cannot_pass(case, mutation):
    root, con, state, binding, asset, value, spec, run, review, put, records = case
    if mutation == 'path':
        other=put('other.json',value)
        with pytest.raises(ValueError,match='INVENTORY_BOUND'): g.read(root,con,state,other,asset)
        return
    if mutation == 'scope': value['production_parent']=True
    if mutation == 'raw': value['raw_after']={'x':'changed'}
    if mutation == 'actions': value['source_actions_unchanged']=False
    if mutation == 'scalar': value['source_object_world_error']=1
    if mutation == 'nonfinite': value['copy_local_vertices'][0][0]=float('nan')
    if mutation == 'reconstruction': value['copy_local_vertices'][0][0]=1
    if mutation == 'indices': value['copy_triangles'][0]=[0,1,3]
    if mutation == 'count': value['copy_vertex_count']=4
    if mutation == 'ids': value['source_vertex_ids']=[0,0,1]
    if mutation == 'origin': value['hand_local_surface']['origin']=[0,0,float('inf')]
    binding=put(binding['path'],value);spec.update(sha256=binding['sha256'],size=(root/binding['path']).stat().st_size)
    review['evidence']['readback']=binding; records()
    with pytest.raises(ValueError): g.read(root,con,state,binding,asset)


def test_small_ordinary_guard_keeps_existing_reader(case):
    root, con, state, _, asset, *rest = case
    binding=rest[-2]('small.json',dict(guard_status='FAIL',known_failures=['bad']))
    assert g.read(root,con,state,binding,asset)['guard_status']=='FAIL'
