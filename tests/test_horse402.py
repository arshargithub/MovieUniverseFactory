"""Fixed-source integration boundaries, not anatomy qualification."""
from pathlib import Path
import pytest
from test_production_workflow import setup
from movie_factory.adapters.blender import horse402 as h, nihang_patch as p, nihang_control as c
from movie_factory import production_contracts as pc


def test_source_and_attribution():
    d=h.validate_glb(Path(h.SOURCE))
    assert d['asset']['extras']['author'].startswith('abhayexe')
    assert len(d['skins'][0]['joints'])==42


@pytest.mark.parametrize('field',['path','url','code','download','mode'])
def test_untrusted_payload_rejected(field):
    with pytest.raises(ValueError):h.validate(dict(kind='abhay_import402',target='abhay402',**{field:'arbitrary'}))


def test_recipe_and_views():
    p.validate(dict(operation='nihang_patch',frame=283,width=640,height=640,samples=8,edits=[dict(kind='abhay_import402',target='abhay402')]))
    for view in h.VIEWS:
        c.validate(dict(operation='nihang_frames',frame=283,frames=[283,333,339],view=view,width=640,height=640,samples=8))


def test_absolute_aim_uses_anatomical_segments_and_closed_payload():
    edit=dict(kind='abhay_retarget_aim404',target='abhay402')
    h.validate(edit)
    p.validate(dict(operation='nihang_patch',frame=283,width=720,height=720,samples=12,edits=[edit]))
    pairs=h.semantic_aim_pairs()
    assert len(pairs)==14 and len(set(pairs))==14
    assert all(a not in {'Foot','Finger0'} and 'Nub' not in b for _,a,b in pairs)
    assert ('L','UpperArm','Forearm') in pairs and ('R','UpperArm','Forearm') in pairs
    with pytest.raises(ValueError):h.validate(dict(edit,aim='arbitrary'))


def test_wrong_source_bytes_fail(tmp_path):
    q=tmp_path/'bad.glb';q.write_bytes(b'bad')
    with pytest.raises(ValueError,match='HASH'):h.validate_glb(q)


def test_import_is_never_anatomy_proof():
    # Real dispatch classification enforces transport-only import before any image review.
    recipe=dict(edits=[dict(kind='abhay_import402',target='abhay402')])
    for bad in [dict(id='import',**{'class':'target'},requires=[],produces=['target_form']),
                dict(id='import',**{'class':'control'},requires=[],produces=['pose_form'])]:
        with pytest.raises(ValueError,match='SOURCE_IMPORT_IS_TRANSPORT_ONLY'):
            pc.native_operation(None, {'brief':{'production_contract397':{'operations':[bad]}}}, 'import', recipe, {}, {})


def test_source_packet_projection_is_lossless_and_keeps_active_contracts():
    import copy,json
    packet=dict(planning_step='GROUNDING',planning_inputs={},source_context={'documents':{}},direction={'context_sources':[{'id':str(i),'statement':'Must preserve all original authority '+str(i),'binding':{'path':'x'+str(i),'sha256':'a'*64}} for i in range(30)]},retrospective={'trigger_events386':['native-step:original-task-cycle-'+str(i)+'-some-long-event-name' for i in range(40)],'gates':{'form':{'status':'OPEN'}}},required='Actual mandatory outcome and judgment')
    old=copy.deepcopy(packet)
    result=pc.compact_packet(packet,{},maximum=5000,source_transport402=True)
    expanded=pc.expand_packet402(result)
    for key in old:assert expanded[key]==old[key]
    assert result['required']==old['required']
    assert result['retrospective']['gates']==old['retrospective']['gates']
    damaged=copy.deepcopy(result);key=next(iter(damaged['source_context']['shared_metadata402']));damaged['source_context']['shared_metadata402'][key].append('bad')
    with pytest.raises(ValueError,match='CORRUPT_SHARED'):pc.expand_packet402(damaged)


def test_neutral_source_exception_cannot_qualify_motion():
    import json,copy
    from movie_factory import work_units
    b=json.loads(Path('results/horse402/revised-brief.json').read_text())
    work_units.validate(b)
    bad=copy.deepcopy(b);bad['production_contract397']['operations'][-1]['produces']=['pose_form']
    with pytest.raises(ValueError,match='SOURCE_FORM_CANNOT_QUALIFY_MOTION'):work_units.validate(bad)
    bad=copy.deepcopy(b);bad['work_unit']['phase']='appearance_structural'
    with pytest.raises(ValueError,match='UNIT_APPEARANCE_POSES'):work_units.validate(bad)


def test_predispatch_transport_repair_preserves_limits_and_is_once(setup,monkeypatch):
    from test_production_workflow import direction,bind
    from movie_factory import production_workflow as wf
    root,c,b,_=setup;c.create('t','production',bind(root,'authority.md'),'create',2,direction(b));
    from movie_factory.native_admission import Bridge
    Bridge(c);before=c.state('t')
    monkeypatch.setattr(c,'routing',lambda _:dict(continuation_task='t',request={'authority':before['authority']}))
    after=c.repair_predispatch_transport('t','synthetic',{'test':bind(root,'evidence.jpg')},'Reviewed synthetic transport-only implementation correction','repair01')
    assert (after['cycle'],after['max_corrections'],after['direction'])==(before['cycle'],before['max_corrections'],before['direction'])
    assert after['planning_step']=='GROUNDING'
    with pytest.raises(wf.Blocked,match='REPAIR_EXHAUSTED'):c.repair_predispatch_transport('t','synthetic',{'test':bind(root,'evidence.jpg')},'Again','repair02')
