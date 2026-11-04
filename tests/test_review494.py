"""Synthetic494model authority and pending-human queue controls; no art qualification."""
import copy,json
from pathlib import Path
import pytest
from movie_factory import stage_routing as routing, output_review485 as o
from movie_factory import production_knowledge as pk, staged_runner as sr, production_workflow as wf
from test_output_review485 import case, write, completed, observed


def directive(root, model=routing.ASTRA):
    source=write(root,'director494.md','SYNTHETIC use the selected model until explicit change')
    p=root/routing.DIRECTIVE_PATH;p.parent.mkdir(parents=True,exist_ok=True)
    data=dict(version=1,decision='set_stage_model_default',model=model,effort='high',
              actors=list(routing.ACTORS),expiry='until_explicit_director_change',
              human_source=source,human_excerpt='use the selected model until explicit change')
    p.write_text(json.dumps(data));return data


@pytest.mark.parametrize('actor',routing.ACTORS)
def test_explicit_default_selects_astra_for_all_stages(tmp_path,actor):
    directive(tmp_path)
    route=routing.resolve(routing.policy('general'),actor,tmp_path)
    assert route['model']==routing.ASTRA and route['effort']=='high'
    assert route['escalation'] is None and route['assignment_call'] is None
    routing.validate_request(dict(actor=actor,runtime_route=route),tmp_path)


def test_directive_cannot_be_forged_or_changed_between_route_and_dispatch(tmp_path):
    directive(tmp_path);route=routing.resolve(routing.policy('general'),'builder',tmp_path)
    (tmp_path/'director494.md').write_text('different authority')
    with pytest.raises(wf.Blocked,match='MODEL_DIRECTIVE_AUTHORITY'):
        routing.validate_request(dict(actor='builder',runtime_route=route),tmp_path)


def test_explicit_return_invalidates_old_astra_route(tmp_path):
    directive(tmp_path);old=routing.resolve(routing.policy('general'),'reviewer',tmp_path)
    directive(tmp_path,routing.SOL)
    with pytest.raises(wf.Blocked,match='STALE_MODEL_DIRECTIVE'):
        routing.validate_request(dict(actor='reviewer',runtime_route=old),tmp_path)
    assert routing.resolve(routing.policy('general'),'reviewer',tmp_path)['model']==routing.SOL


def astra_runtime(case,monkeypatch):
    directive(case['root']);case['runtime']['model']=routing.ASTRA
    class Fake:
        def __init__(self,cwd,logger,**kw):
            assert kw==dict(expected_model=routing.ASTRA,expected_effort='high')
            self.cwd=Path(cwd)
        def infer(self,request):
            routing.validate_request(request,self.cwd)
            return dict(result=copy.deepcopy(case['result']),runtime=copy.deepcopy(case['runtime']))
        def close(self):pass
    monkeypatch.setattr(sr,'CodexProtocol',Fake)


def test_directive_transport_and_sol_profile_does_not_qualify_astra(case,monkeypatch):
    astra_runtime(case,monkeypatch)
    _,receipt,_=completed(case)
    assert receipt['visual_verdict']=='PASS'
    assert receipt['qualification']=='NOT_QUALIFIED'


def test_default_model_does_not_renew_finite_grant(case,monkeypatch):
    astra_runtime(case,monkeypatch)
    observed(case,'1');observed(case,'2')
    with pytest.raises(ValueError,match='CALL_LIMIT'):observed(case,'3')


def static_case(case,monkeypatch,*,visual='PASS',missing_tech=False):
    astra_runtime(case,monkeypatch)
    state=case['state'];state.update(task='sikh335-supporting-appearance',cycle=454)
    state['brief']=json.loads(json.dumps(state['brief']).replace('"grasp"','"grasp_form475"'))
    packet=case['packet'];packet.update(task=state['task'],cycle=454,
        contract=pk.digest(state['brief']['production_contract397']))
    packet['criteria'][0]['id']='grasp_form475'
    for v in packet['views']:v['cells']=['grasp_form475:plant']
    for v in case['result']['readiness']:v['visible_cells']=['grasp_form475:plant']
    case['result']['cells'][0].update(id='grasp_form475:plant',status=visual)
    authority=write(case['root'],'bounded-grip.json',dict(decision='approve_bounded_grip_static_review',
        task=state['task'],human_source=case['authority'],human_excerpt='SYNTHETIC test authority only',
        cycle_window=[454,463],max_calls=2,criteria=['grasp_form475'],call_grant='grip-grant'))
    o.authorize_calls(case['c'],authority,2,'production','grip-grant')
    request=o.prepare(case['c'],packet,'grip-prepare');prompt,images=o.model_input(packet)
    response=o.run_frozen(case['c'],'grip-grant',prompt,images,case['root']/'grip-neutral',
        case['root']/'grip-response.json','grip-call',request=request)
    o.observe(case['c'],request,response['result'],'grip-call','grip-observe')
    checks=[dict(id=k,status='PASS',observation='Synthetic guard',evidence=case['authority'])
            for k in ['native_transport','protected_domains','grip_contact'] if not (missing_tech and k=='grip_contact')]
    o.technical(case['c'],request,checks,'grip-tech');receipt=o.seal(case['c'],request,'grip-receipt')
    pointer=dict(id=receipt['id'],digest=pk.digest(receipt))
    return authority,pointer


def test_pending_human_queue_never_becomes_art_acceptance(case,monkeypatch):
    authority,pointer=static_case(case,monkeypatch)
    q=o.queue_static_review494(case['c'],case['state'],case['packet']['candidate'],pointer,authority,'queue')
    assert q['status']=='AWAITING_DIRECTOR_STATIC_REVIEW' and not q['production_approved']
    with case['c'].connect() as con:
        with pytest.raises(ValueError,match='REVIEWER_NOT_QUALIFIED'):
            o._receipt(case['root'],con,pointer)


@pytest.mark.parametrize('visual',['FAIL','NOT_RUN'])
def test_failed_or_missing_image_judgment_cannot_enter_queue(case,monkeypatch,visual):
    authority,pointer=static_case(case,monkeypatch,visual=visual)
    with pytest.raises(ValueError,match='STATIC494_CANDIDATE'):
        o.queue_static_review494(case['c'],case['state'],case['packet']['candidate'],pointer,authority,'queue')


def test_missing_contact_check_cannot_enter_queue(case,monkeypatch):
    authority,pointer=static_case(case,monkeypatch,missing_tech=True)
    with pytest.raises(ValueError,match='STATIC494_TECHNICAL_COVERAGE'):
        o.queue_static_review494(case['c'],case['state'],case['packet']['candidate'],pointer,authority,'queue')


@pytest.mark.parametrize('change',['cycle','task','candidate','new_evidence'])
def test_scope_and_freshness_stay_binding(case,monkeypatch,change):
    authority,pointer=static_case(case,monkeypatch)
    s=case['state'];c=copy.deepcopy(case['packet']['candidate'])
    if change=='cycle':s['cycle']=464
    elif change=='task':s['task']='other'
    elif change=='candidate':c['version']='different'
    else:
        with case['c'].transaction() as con:
            o.expose(case['root'],con,s,[c['artifacts']['native']],['grasp_form475'],
                     {'new_view':c['artifacts']['reveal']},'new-exposure')
    with pytest.raises(ValueError):
        o.queue_static_review494(case['c'],s,c,pointer,authority,'queue')
