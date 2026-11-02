"""Synthetic permission boundaries; these tests do not run Blender."""
import json
import pytest
from movie_factory import native_startup_recovery as recovery, production_knowledge as pk


def fixture(root):
    def bound(name):
        return dict(path=name, sha256=pk.file_hash(root/name))
    (root/'director.md').write_text('SYNTHETIC: approve two startup recoveries')
    (root/'failure.json').write_text(json.dumps(dict(run_id='failed', cycle=367,
        status='VERIFIED_BEFORE_PYTHON_SCENE_LOAD')))
    a=dict(decision='approve_startup_recoveries', task='existing', cycle=367,
        original_max_corrections=375, starting_count=3, additional_recoveries=2,
        maximum_count=5, failed_run='failed', recipe_sha256s=['a'*64],
        human_source=bound('director.md'), failure=bound('failure.json'))
    (root/'approval.json').write_text(json.dumps(a))
    s=dict(task='existing', cycle=367, max_corrections=375, technical_recoveries=3,
        planning_artifacts={'STRATEGIZING':{'steps':[{'native_recipe':{'sha256':'a'*64}}]}},
        recovery_history=[])
    return s, a, bound('approval.json')


def test_two_consumptions_and_no_fifth_reset(tmp_path):
    s,a,b=fixture(tmp_path)
    assert recovery.allowance_limit(tmp_path,s,b,retry=True)==5
    s['technical_recoveries']=4
    s['recovery_history']=[dict(startup_allowance=b,verified_startup_failure=True)]
    assert recovery.allowance_limit(tmp_path,s,b)==5
    assert recovery.allowance_limit(tmp_path,s,b,retry=True)==5
    s['technical_recoveries']=5
    assert recovery.allowance_limit(tmp_path,s,b)==5
    with pytest.raises(ValueError): recovery.allowance_limit(tmp_path,s,b,retry=True)
    s['technical_recoveries']=6
    with pytest.raises(ValueError): recovery.allowance_limit(tmp_path,s,b)


def test_replanning_uses_exact_retained_recipes_only(tmp_path):
    s,a,b=fixture(tmp_path);s['technical_recoveries']=4
    s['planning_artifacts']={}
    s['recovery_history']=[dict(startup_allowance=b,verified_startup_failure=True,
        recipes=[{'sha256':'a'*64}])]
    assert recovery.allowance_limit(tmp_path,s,b)==5
    s['recovery_history'][0]['recipes']=[{'sha256':'b'*64}]
    with pytest.raises(ValueError): recovery.allowance_limit(tmp_path,s,b)


@pytest.mark.parametrize('fault',['task','cycle','ceiling','recipe','count','extra',
    'maximum','origin','unverified','fresh_approval','changed_human'])
def test_reject_scope_changes_and_reuse(tmp_path,fault):
    s,a,b=fixture(tmp_path)
    if fault=='task':s['task']='another'
    if fault=='cycle':s['cycle']=368
    if fault=='ceiling':s['max_corrections']=376
    if fault=='recipe':s['planning_artifacts']['STRATEGIZING']['steps'][0]['native_recipe']['sha256']='b'*64
    if fault=='count':s['technical_recoveries']=2
    if fault in {'extra','maximum','origin'}:
        if fault=='extra':a['additional_recoveries']=3;a['maximum_count']=6
        if fault=='maximum':a['maximum_count']=8
        if fault=='origin':a['failed_run']='other'
        (tmp_path/'approval.json').write_text(json.dumps(a));b['sha256']=pk.file_hash(tmp_path/'approval.json')
    if fault in {'unverified','fresh_approval'}:
        s['technical_recoveries']=4
        s['recovery_history']=[dict(startup_allowance=b if fault=='unverified' else {},verified_startup_failure=fault!='unverified')]
    if fault=='changed_human':(tmp_path/'director.md').write_text('changed')
    with pytest.raises(Exception): recovery.allowance_limit(tmp_path,s,b,retry=True)


def test_explicit473three_from_actual_count(tmp_path):
    s,a,b=fixture(tmp_path)
    a.update(version=2,starting_count=4,additional_recoveries=3,maximum_count=7)
    (tmp_path/'approval.json').write_text(json.dumps(a));b['sha256']=pk.file_hash(tmp_path/'approval.json')
    s['technical_recoveries']=4
    assert recovery.allowance_limit(tmp_path,s,b,retry=True)==7
    s['technical_recoveries']=5;s['recovery_history']=[dict(startup_allowance=b,verified_startup_failure=True)]
    assert recovery.allowance_limit(tmp_path,s,b,retry=True)==7
    s['technical_recoveries']=7
    assert recovery.allowance_limit(tmp_path,s,b)==7
    with pytest.raises(ValueError):recovery.allowance_limit(tmp_path,s,b,retry=True)
    s['technical_recoveries']=5;s['recovery_history']=[dict(startup_allowance={},verified_startup_failure=True)]
    with pytest.raises(ValueError):recovery.allowance_limit(tmp_path,s,b,retry=True)
