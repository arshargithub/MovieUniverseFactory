"""Synthetic enforcement fixtures, including fabricated runtime/Director records.

No live inference, Blender, real artistic qualification or human approval occurs.
The separate actual-image screen must remain an adverse, unqualified result.
"""
import copy
import json
import sqlite3
from contextlib import closing

import pytest
from PIL import Image
from movie_factory import output_review485 as o, production_workflow as wf
from movie_factory import production_knowledge as pk, staged_runner as sr
from test_production_workflow import setup, start, build, review, submit, bind
from governance_fixtures397 import attach, checks


def write(root, name, value):
    p = root / name
    p.write_text(json.dumps(value) if isinstance(value, (dict, list)) else value)
    return dict(path=name, sha256=pk.file_hash(p))


@pytest.fixture
def case(tmp_path, monkeypatch):
    root = tmp_path
    c = wf.Controller(root, '.runtime/factory-entry.sqlite3')
    authority = write(root, 'authority.md', 'SYNTHETIC test authority only')
    o.adopt(c, authority, 'adopt')
    images = []
    for name in ['ref.png', 'reveal.png', 'film.png']:
        Image.new('RGB', (24, 24), (10, 20, 30)).save(root / name)
        images.append(dict(path=name, sha256=pk.file_hash(root / name)))
    native = write(root, 'source.blend', 'SYNTHETIC no native data')
    criterion = dict(id='grasp', critical=True, anchor='Natural opposed grasp', cells=['plant'],
                     kind='judgment', human_av=False)
    state = dict(task='t', cycle=7, stage='EXECUTING', brief=dict(intent='Credible staff grasp',
        production_contract397=dict(criteria=[criterion], feature_map={'grasp': ['hand']})))
    monkeypatch.setattr(c, '_state', lambda con, task: copy.deepcopy(state))
    candidate = dict(version='synthetic-v1', artifacts=dict(native=native, reveal=images[1], film=images[2]))
    views = [dict(id='V1', role='revealing', cells=['grasp:plant'], image=images[1]),
             dict(id='V2', role='intended', cells=['grasp:plant'], image=images[2])]
    references = [dict(id='R', image=images[0], role='mechanics', limits='No photographic style target')]
    packet = o.packet_from_state(state, candidate, 'hand-form', 'builder-thread', views, references)
    result = dict(readiness=[dict(id=v['id'], status='clear', visible_cells=['grasp:plant'],
                                   observation='Synthetic visible fixture') for v in views],
        cells=[dict(id='grasp:plant', status='PASS', observation='Synthetic comparison',
            reference_comparable=True, projection_limits='Synthetic structure only', mismatches=[], closed_defects=[])])
    runtime = dict(model='gpt-6.1-sol', reasoning_effort='high', new_context=True,
                   thread_id='fresh-thread', synthetic=False)
    class FakeRuntime:
        def __init__(self, cwd, logger, **kwargs):
            assert kwargs == dict(expected_model='gpt-6.1-sol', expected_effort='high')
        def infer(self, request):
            assert request['image_paths'] and request['actor'] == 'reviewer'
            return dict(result=copy.deepcopy(result), runtime=copy.deepcopy(runtime))
        def close(self): pass
    monkeypatch.setattr(sr, 'CodexProtocol', FakeRuntime)
    o.authorize_calls(c, authority, 2, 'production', 'grant')
    return dict(root=root, c=c, authority=authority, packet=packet, state=state,
                result=result, runtime=runtime)


def observed(case, suffix='', prepare=True):
    c, root, packet = case['c'], case['root'], case['packet']
    request = o.prepare(c, packet, 'prepare' + suffix) if prepare else case['request']
    prompt, images = o.model_input(packet)
    response = o.run_frozen(c, 'grant', prompt, images, root / ('neutral' + suffix),
                            root / ('response' + suffix + '.json'), 'call' + suffix, request=request)
    o.observe(c, request, response['result'], 'call' + suffix, 'observe' + suffix)
    return request


def profiled(case, qualified=True):
    root, c = case['root'], case['c']
    report = write(root, 'profile.json', dict(domain='hand-form', model='gpt-6.1-sol',
        criteria_digest=pk.digest(case['packet']['criteria']), real_image_review=True,
        positive_domain_coverage=True, held_out_labels=True, severe_false_passes=0,
        false_rejections=0, synthetic=False))
    q = write(root, 'qualification.json', dict(decision='qualify_output_review485', report=report,
        domain='hand-form', human_source=case['authority'],
        human_excerpt='SYNTHETIC test authority only')) if qualified else None
    o.register_profile(c, report, q, 'profile')


def completed(case, qualified=True):
    request = observed(case)
    evidence = write(case['root'], 'tech.json', dict(synthetic=True))
    o.technical(case['c'], request, [dict(status='PASS', observation='Synthetic checks', evidence=evidence)], 'tech')
    if qualified is not None:
        profiled(case, qualified)
    receipt = o.seal(case['c'], request, 'receipt')
    return request, receipt, dict(id=receipt['id'], digest=pk.digest(receipt))


def test_adoption_is_sticky_and_event_log_immutable(case):
    c = case['c']
    o.adopt(c, case['authority'], 'same-adoption')
    other = write(case['root'], 'other.md', 'not the same authority')
    with pytest.raises(ValueError, match='POLICY_ALREADY_ADOPTED'): o.adopt(c, other, 'other')
    with closing(c.connect()) as con:
        assert len([e for e in o.events(con) if e['kind'] == 'adopt']) == 1
        with pytest.raises(sqlite3.IntegrityError): con.execute('DELETE FROM output_review485_events')


@pytest.mark.parametrize('change', ['extra', 'anchor', 'critical', 'cell', 'intent', 'builder'])
def test_packet_cannot_weaken_original_intent_or_smuggle_construction_narrative(case, change):
    packet = copy.deepcopy(case['packet'])
    if change == 'extra': packet['builder_success'] = 'we passed every check'
    elif change in {'anchor', 'critical'}: packet['criteria'][0][change] = False if change == 'critical' else 'optional polish'
    elif change == 'cell': packet['criteria'][0]['cells'] = ['other']
    elif change == 'intent': packet['intent'] = 'merely avoid collisions'
    else:
        # Builder ID is part of provenance; same-thread runtime must fail below.
        case['runtime']['thread_id'] = packet['builder']
        with pytest.raises(ValueError, match='FRESH_CONTEXT_REQUIRED'): observed(case)
        return
    with pytest.raises(ValueError): o.prepare(case['c'], packet, 'bad')


def test_frozen_prompt_omits_paths_metrics_history_and_prior_verdicts(case):
    prompt, images = o.model_input(case['packet'])
    text = json.dumps(prompt)
    assert len(images) == 3 and 'source.blend' not in text and 'builder-thread' not in text
    assert 'solver' not in text and 'investment' not in text
    assert prompt['criteria'] == case['packet']['criteria']


def test_actual_map_shaped_cells_are_losslessly_accepted_not_rejudged(case):
    cell = case['result']['cells'][0]
    case['result']['cells'] = {cell['id']:{k:v for k,v in cell.items() if k!='id'}}
    _, receipt, _ = completed(case)
    assert receipt['visual_verdict'] == 'PASS'
    with pytest.raises(ValueError, match='CELL_KEY_ID_CONFLICT'):
        o.cell_rows({'cells': {'one': {'id':'different','status':'PASS'}}})


@pytest.mark.parametrize('variant, expected', [
    ('extra_reference', None), ('missing_candidate', 'READINESS_COVERAGE'),
    ('unknown_view', 'READINESS_COVERAGE'), ('partial_candidate', 'UNSEEN_CANNOT_PASS'),
    ('unknown_cell', 'READINESS_SCOPE'),
])
def test_reference_observation_never_counts_as_candidate_evidence(case, variant, expected):
    rows = case['result']['readiness']
    row = dict(rows[0], id=case['packet']['references'][0]['id'])
    rows.append(row)
    if variant == 'missing_candidate':
        rows.pop(0)
    if variant == 'unknown_view':
        row['id'] = 'unregistered-reference'
    if variant == 'partial_candidate':
        rows[0]['status'] = 'partial'
    if variant == 'unknown_cell':
        row['visible_cells'] = ['unscoped:body']
    if expected:
        with pytest.raises(ValueError, match=expected):
            observed(case)
    else:
        observed(case)


def test_same_agent_inline_pass_and_pre_execution_call_cannot_promote(case):
    with closing(case['c'].connect()) as con:
        with pytest.raises(ValueError, match='POST_EXECUTION_RECEIPT_REQUIRED'):
            o.validate_promotion(case['root'], con, case['state'], case['packet']['candidate'], {}, {'grasp'})
    request = o.prepare(case['c'], case['packet'], 'prepare')
    with pytest.raises(ValueError, match='REAL_REVIEW_CALL_REQUIRED'):
        o.observe(case['c'], request, case['result'], 'not-a-call', 'made-up')
    case['state']['stage'] = 'BRIEFING'
    with pytest.raises(ValueError, match='POST_EXECUTION_STATE'):
        o.prepare(case['c'], case['packet'], 'before-execution')


@pytest.mark.parametrize('state', ['occluded', 'partial', 'unknown'])
def test_unready_required_view_cannot_pass(case, state):
    case['result']['readiness'][0]['status'] = state
    with pytest.raises(ValueError, match='UNSEEN_CANNOT_PASS'): observed(case)
    from movie_factory import pass_review
    with closing(case['c'].connect()) as con:
        events = o.events(con)
        withheld = [row['data'] for row in events if row['kind'] == 'observation_withheld']
        assert len(withheld) == 1
        request = withheld[0]['request']
        queue = dict(independent_critic_request=request, candidate=case['packet']['candidate'])
        _, result, _ = pass_review.current_critic(case['root'], events, case['state'], queue, withheld=True)
        assert result == case['result']
        with pytest.raises(ValueError, match='UNVERIFIED_OBSERVATIONS'):
            pass_review.current_critic(case['root'], events, case['state'], queue)
        with pytest.raises(ValueError, match='WITHHELD_PROVENANCE'):
            pass_review.current_critic(case['root'], [e for e in events if e['kind'] != 'call_reserved'],
                                       case['state'], queue, withheld=True)
    pass_review.adopt(case['c'], case['authority'])
    summary = dict(task='t', cycle=7, candidate=case['packet']['candidate'],
                   internal=dict(status='FAIL', observation='The intended view is obscured.'),
                   independent=dict(status='NOT_RUN', reason='No registered observation.'))
    with closing(case['c'].connect()) as con, pytest.raises(ValueError, match='RETURNED_CRITIC_MUST_BE_REPORTED'):
        pass_review.other_handoff(case['root'], con, case['state'], 'method_stop',
                                  dict(pass_review_summary=write(case['root'], 'summary.json', summary)))


@pytest.mark.parametrize('variant', ['optional_form', 'blocking', 'unclosed', 'deferred', 'reference'])
def test_critical_anatomy_cannot_be_relabelled_as_optional_or_deferred(case, variant):
    cell = case['result']['cells'][0]
    if variant in {'optional_form', 'blocking'}:
        cell['mismatches'] = [dict(observation='Thumb web distorted',
            severity='optional' if variant == 'optional_form' else 'blocking', required_form=True)]
    elif variant == 'reference': cell['reference_comparable'] = False
    else:
        case['state']['brief']['output_review485'] = dict(blocking_defects=[dict(id='web', criterion='grasp', cell='plant')])
        case['packet']['criteria'][0]['blocking_defects'] = {'plant': ['web']}
        if variant == 'deferred':
            cell['closed_defects'] = [dict(id='web', resolution='later', observation='defer', views=['V1'])]
    with pytest.raises(ValueError): observed(case)


def test_technical_checks_cannot_precede_image_observation(case):
    request = o.prepare(case['c'], case['packet'], 'prepare')
    with pytest.raises(ValueError, match='OBSERVATIONS_REQUIRED'):
        o.technical(case['c'], request, [], 'early')


@pytest.mark.parametrize('status', ['FAIL', 'NOT_RUN'])
def test_cell_failure_or_unknown_derives_nonqualified_receipt(case, status):
    case['result']['cells'][0]['status'] = status
    _, receipt, _ = completed(case)
    assert receipt['visual_verdict'] == status
    assert receipt['qualification'] == 'NOT_QUALIFIED'
    assert not receipt['production_approved']


@pytest.mark.parametrize('qualified', [None, False])
def test_unqualified_screen_cannot_become_acceptance(case, qualified):
    _, receipt, pointer = completed(case, qualified)
    assert receipt['visual_verdict'] == 'PASS' and receipt['qualification'] == 'NOT_QUALIFIED'
    with closing(case['c'].connect()) as con, pytest.raises(ValueError, match='REVIEWER_NOT_QUALIFIED'):
        o._receipt(case['root'], con, pointer)


@pytest.mark.parametrize('field,value', [('severe_false_passes',1),('positive_domain_coverage',False),
                                       ('held_out_labels',False),('synthetic',True)])
def test_failed_or_incomplete_real_calibration_cannot_be_qualified(case, field, value):
    profiled(case, qualified=False)
    root = case['root']
    data = json.loads((root/'profile.json').read_text());data[field] = value
    report = write(root, 'bad-profile.json', data)
    q = write(root, 'bad-qualification.json', dict(decision='qualify_output_review485', report=report,
        domain='hand-form',human_source=case['authority'],human_excerpt='SYNTHETIC test authority only'))
    with pytest.raises(ValueError, match='CALIBRATION_NOT_QUALIFIED'):
        o.register_profile(case['c'], report, q, 'bad-profile')


def test_synthetic_runtime_cannot_qualify_production(case):
    case['runtime']['synthetic'] = True
    _, receipt, _ = completed(case)
    assert receipt['qualification'] == 'NOT_QUALIFIED'


def test_receipt_exact_candidate_cycle_contract_and_stored_verdict(case):
    _, receipt, pointer = completed(case)
    result = dict(output_review485=pointer, contract_checks397=[dict(id='grasp', cells=[dict(id='plant', status='PASS')])])
    with closing(case['c'].connect()) as con:
        o.validate_promotion(case['root'], con, case['state'], case['packet']['candidate'], result, {'grasp'})
        for key in ['cycle', 'candidate', 'contract', 'cell', 'digest']:
            state, candidate, bad = copy.deepcopy(case['state']), copy.deepcopy(case['packet']['candidate']), copy.deepcopy(result)
            if key == 'cycle': state['cycle'] += 1
            elif key == 'candidate': candidate['version'] = 'other'
            elif key == 'contract': state['brief']['production_contract397']['criteria'][0]['anchor'] = 'other'
            elif key == 'cell': bad['contract_checks397'][0]['cells'][0]['status'] = 'FAIL'
            else: bad['output_review485']['digest'] = '0' * 64
            with pytest.raises(ValueError): o.validate_promotion(case['root'], con, state, candidate, bad, {'grasp'})
    assert not receipt['production_approved']


@pytest.mark.parametrize('path', ['source.blend', 'ref.png', 'response.json', 'tech.json', 'qualification.json', 'authority.md'])
def test_stale_bound_sources_block_receipt_reuse(case, path):
    _, _, pointer = completed(case)
    (case['root'] / path).write_bytes(b'changed')
    with closing(case['c'].connect()) as con, pytest.raises((ValueError, wf.Blocked)):
        o._receipt(case['root'], con, pointer)


def test_new_same_artifact_evidence_reopens_only_matching_scope(case):
    _, _, pointer = completed(case)
    root, c, packet = case['root'], case['c'], case['packet']
    other = write(root, 'variant.blend', 'DIFFERENT authored version')
    with c.transaction() as con:
        o.expose(root, con, case['state'], [other], ['grasp'], {'image': packet['views'][0]['image']}, 'variant-view')
        o._receipt(root, con, pointer)
        o.expose(root, con, case['state'], [packet['candidate']['artifacts']['native']], ['other'],
                 {'image': packet['views'][0]['image']}, 'other-feature')
        o._receipt(root, con, pointer)
        o.expose(root, con, case['state'], [packet['candidate']['artifacts']['native']], ['grasp'],
                 {'image': packet['views'][0]['image']}, 'same-subject')
        with pytest.raises(ValueError, match='NEW_EVIDENCE_REQUIRES_REVIEW'): o._receipt(root, con, pointer)


def test_external_art_proof_and_same_cycle_prerequisite_need_review(case):
    with closing(case['c'].connect()) as con, pytest.raises(ValueError, match='ART_INPUT_REQUIRES_CURRENT_REVIEW'):
        o.require_art_inputs(case['root'], con, dict(production_contract397=dict(input_proofs=[
            dict(id='missing', kind='target_form', consumer_steps=['fit'])])), 'fit')
    with pytest.raises(ValueError, match='POST_EXECUTION_RECEIPT_REQUIRED'):
        o.require_prerequisite(case['root'], {})


def test_image_step_scope_and_unrelated_legacy_read_paths(case):
    with closing(case['c'].connect()) as con:
        assert o.preflight_render(case['root'], con, case['state'], 'fit', dict(operation='nihang_patch')) is None
        with pytest.raises(ValueError, match='RENDER_EVIDENCE_SCOPE_REQUIRED'):
            o.preflight_render(case['root'], con, case['state'], 'render', dict(operation='nihang_render'))
        case['state']['brief']['output_review485'] = dict(evidence_steps=dict(render=dict(criteria=['grasp'], role='revealing')))
        assert o.preflight_render(case['root'], con, case['state'], 'render', dict(operation='nihang_render'))['role'] == 'revealing'
    o.require_prerequisite(case['root'] / 'absent-legacy-root', {})
    assert not (case['root'] / 'absent-legacy-root').exists()


def test_response_cannot_be_rewritten_before_observation(case):
    request = o.prepare(case['c'], case['packet'], 'prepare')
    prompt, images = o.model_input(case['packet'])
    response = o.run_frozen(case['c'], 'grant', prompt, images, case['root'] / 'neutral',
                            case['root'] / 'response.json', 'call', request=request)
    response['result']['cells'][0]['observation'] = 'helper reinterpretation'
    with pytest.raises(ValueError, match='REVIEW_RESULT_REWRITTEN'):
        o.observe(case['c'], request, response['result'], 'call', 'observe')


def test_call_failures_are_charged_and_cannot_renew_authority_or_reuse_id(case, monkeypatch):
    class Broken:
        def __init__(self, *a, **kw): pass
        def infer(self, request): raise RuntimeError('Synthetic transport failure')
        def close(self): pass
    monkeypatch.setattr(sr, 'CodexProtocol', Broken)
    request = o.prepare(case['c'], case['packet'], 'prepare')
    prompt, images = o.model_input(case['packet'])
    for index in range(2):
        with pytest.raises(RuntimeError):
            o.run_frozen(case['c'], 'grant', prompt, images, case['root'] / str(index),
                          case['root'] / f'response{index}.json', f'call{index}', request=request)
    with pytest.raises(ValueError, match='CALL_LIMIT'):
        o.run_frozen(case['c'], 'grant', prompt, images, case['root'] / 'third',
                      case['root'] / 'third.json', 'call3', request=request)
    with pytest.raises(ValueError, match='CALL_ID_ALREADY_USED'):
        o.run_frozen(case['c'], 'grant', prompt, images, case['root'] / 'reuse',
                      case['root'] / 'reuse.json', 'call0', request=request)
    with pytest.raises(ValueError, match='CALL_AUTHORITY_ALREADY_USED'):
        o.authorize_calls(case['c'], case['authority'], 2, 'production', 'renewed')


def test_actual_controller_final_review_not_just_planning_challenge(setup):
    root, c, brief, _ = setup
    start(setup); attach(root, c, brief)
    c.replan('t', 'STRATEGIZING', 'Synthetic typed contract', 'replan485')
    submit(c, 't', brief, 'plan485'); build(root, c, event='build485')
    o.adopt(c, bind(root, 'authority.md'), 'adopt485')
    with pytest.raises(ValueError, match='POST_EXECUTION_RECEIPT_REQUIRED'):
        submit(c, 't', checks(brief, review(root, c)), 'inline-pass')
    assert c.state('t')['stage'] == 'REVIEWING'


def test_supported_proof_writer_blocks_art_without_boundary_and_retains_history(setup):
    from movie_factory import production_governance as g
    root, c, brief, _ = setup
    start(setup); attach(root, c, brief)
    c.replan('t', 'STRATEGIZING', 'Synthetic typed contract', 'replan485')
    submit(c, 't', brief, 'plan485')
    o.adopt(c, bind(root, 'authority.md'), 'adopt485')
    state = c.state('t')
    proof = dict(id='art', task='t', cycle=state['cycle'], feature='appearance',
        validated_contract=pk.digest(brief['production_contract397']),
        conditions=dict(scope='Synthetic inline PASS'), evidence=dict(source=bind(root, 'candidate.bin')))
    with c.transaction() as con:
        before = g.snapshot(con)
        with pytest.raises(ValueError, match='POST_EXECUTION_RECEIPT_REQUIRED'):
            g.record_proof(root, con, state, 'inline-art', proof)
        assert g.snapshot(con) == before


def test_promotion_and_av_queue_do_not_imply_director_acceptance(case):
    _, _, pointer = completed(case)
    c, root, state = case['c'], case['root'], case['state']
    result = dict(output_review485=pointer)
    state.update(candidate=case['packet']['candidate'], review=result)
    queued = o.queue_handoff(c, state, state['candidate'], result, ['normal-speed Director AV'], 'queue')
    assert queued['status'] == 'AWAITING_DIRECTOR_AV'
    assert not queued['director_approved'] and not queued['production_approved']
    with closing(c.connect()) as con:
        o.validate_state_handoff(root, con, state)
        missing = copy.deepcopy(state); missing['review'] = {}
        with pytest.raises(ValueError, match='POST_EXECUTION_RECEIPT_REQUIRED'):
            o.validate_state_handoff(root, con, missing)
        rb = write(root, 'review.json', dict(candidate=state['candidate'], **result,
            contract_checks397=[dict(id='grasp', cells=[dict(id='plant',status='PASS')])]))
        o.validate_scoped_queue(root, con, state, dict(outcome_review463=rb))
        with pytest.raises(ValueError, match='QUEUE_BOUND_REVIEW_REQUIRED'):
            o.validate_scoped_queue(root, con, state, {})


def test_new_revealing_evidence_invalidates_managed_proof_not_legacy(case):
    from movie_factory import production_governance as g
    _, _, pointer = completed(case)
    root, c, packet = case['root'], case['c'], case['packet']
    # Direct append here deliberately builds historical synthetic fixtures only.
    with c.transaction() as con:
        for ident, conditions in [('managed', {'output_review485':pointer}), ('legacy', {'scope':'historical'})]:
            g.append(con, ident, 'proof', dict(id=ident, task='t', cycle=7, feature='hand',
                validated_contract=packet['contract'], conditions=conditions,
                evidence={'source':packet['candidate']['artifacts']['native']}))
        invalidated = o.expose(root, con, case['state'], [packet['candidate']['artifacts']['native']],
            ['grasp'], {'frame':packet['views'][0]['image']}, 'new-view')
        assert invalidated == ['managed']
        proofs = g.snapshot(con)['proofs']
        assert not proofs['managed']['valid'] and proofs['legacy']['valid']


def test_same_cycle_diagnostic_view_does_not_consume_stale_artistic_authority(case, monkeypatch):
    from movie_factory import native_admission as na
    _, _, pointer = completed(case)
    evidence = {'frame':case['packet']['views'][0]['image']}
    run = dict(id='run', status='RETURNED', handler_digest=na.engine_digest(), artifacts=evidence)
    verdict = dict(verdict='PASS', open_defects=[], run_digest=pk.digest(run), evidence=evidence,
        subproofs397=[dict(proof_kind='target_form')], output_review485=pointer)
    bridge = na.Bridge(case['c'])
    monkeypatch.setattr(bridge, 'review', lambda ident: verdict)
    with case['c'].transaction() as con:
        o.expose(case['root'], con, case['state'], [case['packet']['candidate']['artifacts']['native']],
            ['grasp'], {'frame':case['packet']['views'][0]['image']}, 'new-view')
    with pytest.raises(ValueError, match='NEW_EVIDENCE_REQUIRES_REVIEW'):
        bridge.qualified(run)
    bridge.qualified(run, revealing_only=True)  # Read-only images, never construction/art proof.


def diagnostic_escalation(case, prompt, images):
    from movie_factory import stage_routing as routing
    root, c = case['root'], case['c']
    authority = write(root, 'approved486.md', 'SYNTHETIC one Astra diagnostic only')
    retro = write(root, 'retro486.md', 'SYNTHETIC diagnostic evidence only')
    o.authorize_calls(c, authority, 1, 'calibration', 'diagnostic-grant')
    scope = o.diagnostic_scope(authority, prompt, images, 'diagnostic-call', retro)
    record = dict(id='diagnostic-only', trigger='repeated_missed_defects',
        reason='SYNTHETIC image judgment diagnostic', evidence={retro['path']:retro['sha256']},
        retrospective=retro, assignment=dict(task='diagnostic-call',packet_digest=routing.scope_digest(scope),
            runner_database='.runtime/factory-entry.sqlite3',max_calls=1,
            expected_output='SYNTHETIC image observations',success_test='SYNTHETIC controls'))
    approval = write(root, 'approval486.json', dict(decision='approve_astra_escalation',
        assignment=record, director_reply='SYNTHETIC approved', source=authority))
    return dict(record, director_approval=approval)


def test_approved_astra_diagnostic_is_one_call_and_preserves_sol_default(case, monkeypatch):
    from movie_factory import stage_routing as routing
    prompt = {'intent':'SYNTHETIC neutral judgment'}
    images = [case['packet']['views'][0]['image']]
    escalation = diagnostic_escalation(case, prompt, images)
    calls=[]
    class FakeAstra:
        def __init__(self,cwd,logger,**kwargs):
            assert kwargs == dict(expected_model=routing.ASTRA,expected_effort='high')
            self.cwd=cwd
        def infer(self,request):
            routing.validate_request(request,self.cwd)
            assert not request['runtime_route']['escalation']['assignment']['max_calls'] > 1
            calls.append(request)
            return dict(result={'verdict':'SYNTHETIC FAIL'},runtime=dict(model=routing.ASTRA,
                reasoning_effort='high',new_context=True,thread_id='synthetic-astra-thread'))
        def close(self):pass
    monkeypatch.setattr(sr,'CodexProtocol',FakeAstra)
    output = case['root']/'astra-response.json'
    response = o.run_frozen(case['c'],'diagnostic-grant',prompt,images,case['root']/'astra-cwd',
        output,'diagnostic-call',escalation=escalation)
    assert response['result']['verdict']=='SYNTHETIC FAIL' and len(calls)==1
    assert routing.resolve(routing.policy('general'),'reviewer',case['root'])['model']==routing.SOL
    with pytest.raises(ValueError,match='CALL_LIMIT'):
        o.run_frozen(case['c'],'diagnostic-grant',prompt,images,case['root']/'again',
            case['root']/'again.json','another-call',escalation=escalation)


def test_astra_scope_change_cannot_call_or_consume_production_authority(case):
    prompt={'intent':'SYNTHETIC neutral judgment'};images=[case['packet']['views'][0]['image']]
    escalation=diagnostic_escalation(case,prompt,images)
    with pytest.raises(ValueError,match='ESCALATION_SCOPE_EXPIRED'):
        o.run_frozen(case['c'],'diagnostic-grant',{'intent':'changed'},images,case['root']/'bad',
            case['root']/'bad.json','diagnostic-call',escalation=escalation)
    with pytest.raises(ValueError,match='UNREGISTERED_PRODUCTION_REVIEW'):
        o.run_frozen(case['c'],'grant',prompt,images,case['root']/'production',
            case['root']/'production.json','bad-production',escalation=escalation)
    with closing(case['c'].connect()) as con:
        assert not any(e['kind']=='call_reserved' for e in o.events(con))


def test_escalation_local_copy_cannot_escape_neutral_directory(case):
    prompt={'intent':'SYNTHETIC neutral judgment'};images=[case['packet']['views'][0]['image']]
    escalation=diagnostic_escalation(case,prompt,images)
    root=case['root'];alias='../'+root.name+'/retro486.md'
    escalation['evidence']={alias:pk.file_hash(root/'retro486.md')}
    approval=json.loads((root/'approval486.json').read_text())
    approval['assignment']={k:v for k,v in escalation.items() if k!='director_approval'}
    escalation['director_approval']=write(root,'approval486.json',approval)
    with pytest.raises(ValueError,match='UNSAFE_PATH'):
        o.run_frozen(case['c'],'diagnostic-grant',prompt,images,root/'neutral',
            root/'escape-response.json','diagnostic-call',escalation=escalation)
    assert not (root/root.name).exists()


def test_design_reference_requires_whole_form_and_missing_cell_fails(case):
    packet = case['packet']
    packet['references'][0]['whole_form_authority'] = True
    packet['references'][0]['whole_form_cells'] = ['grasp:overall']
    case['state']['brief']['output_review485'] = {'whole_form_cells': ['grasp:overall']}
    case['state']['brief']['production_contract397']['criteria'][0]['cells'].append('overall')
    packet = o.packet_from_state(case['state'], packet['candidate'], packet['domain'], packet['builder'],
                                 packet['views'], packet['references'])
    for view in packet['views']:
        view['cells'].append('grasp:overall')
    case['packet'] = packet
    prompt, images = o.model_input(packet)
    assert 'whole designed form first' in prompt['instructions']
    assert 'grasp:overall' in prompt['image_order'][1]['cells']
    assert len(images) == 3
    with pytest.raises(ValueError, match='CELL_COVERAGE'):
        observed(case)


@pytest.mark.parametrize('missing,reason', [('authority', 'WHOLE_FORM_REFERENCE_REQUIRED'),
                                           ('cells', 'WHOLE_FORM_CRITICAL_CELLS'),
                                           ('angle', 'WHOLE_FORM_VIEWS')])
def test_design_critic_needs_planned_form_evidence_before_dispatch(case, missing, reason):
    packet = case['packet']
    case['state']['brief']['output_review485'] = {'whole_form_cells': ['grasp:plant']}
    ref = packet['references'][0]
    ref.update(whole_form_authority=True, whole_form_cells=['grasp:plant'])
    if missing == 'authority':
        del ref['whole_form_authority']
    elif missing == 'cells':
        del ref['whole_form_cells']
    else:
        packet['views'] = packet['views'][:1]
    with pytest.raises(ValueError, match=reason):
        o.prepare(case['c'], packet, 'missing-' + missing)


def test_intended_and_revealing_coverage_cannot_be_pooled_across_form_cells(case):
    state, packet = case['state'], case['packet']
    state['brief']['production_contract397']['criteria'][0]['cells'].append('outline')
    cells = ['grasp:plant', 'grasp:outline']
    state['brief']['output_review485'] = {'whole_form_cells': cells}
    packet['references'][0].update(whole_form_authority=True, whole_form_cells=cells)
    packet['views'][1]['cells'] = ['grasp:outline']
    packet = o.packet_from_state(state, packet['candidate'], packet['domain'], packet['builder'],
                                 packet['views'], packet['references'])
    with pytest.raises(ValueError, match='WHOLE_FORM_VIEWS'):
        o.prepare(case['c'], packet, 'split-coverage')


def test_new_visual_mandate_reaches_reviewer_without_changing_frozen_packet(case):
    from movie_factory.blind_form_review import comparison_references, OUTCOME_INSTRUCTIONS
    original = case['packet']
    references = [dict(original['references'][0], whole_form_authority=True)]
    revised = o.packet_from_state(case['state'],original['candidate'],original['domain'],
                                  original['builder'],original['views'],comparison_references(references))
    original_input, original_images = o.model_input(original)
    new_input, new_images = o.model_input(revised)
    assert OUTCOME_INSTRUCTIONS in new_input['image_order'][0]['limits']
    assert OUTCOME_INSTRUCTIONS not in original_input['image_order'][0]['limits']
    assert OUTCOME_INSTRUCTIONS not in references[0]['limits']
    assert new_images == original_images
