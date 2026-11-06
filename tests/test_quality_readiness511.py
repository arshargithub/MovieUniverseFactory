"""Adversarial protocol tests. All fixture media/labels/runtime are synthetic.

Real historical media are indexed separately; no semantic reviewer qualification
is inferred from either these deterministic tests or familiar case replays.
"""
import copy
import json
from contextlib import closing

import pytest
from movie_factory import quality_readiness511 as q, output_review485 as o
from movie_factory import production_knowledge as pk, production_contracts as pc
from test_output_review485 import case, completed, profiled, observed, write
from test_production_workflow import setup, start, build, review, submit, bind
from governance_fixtures397 import attach, checks


@pytest.fixture
def quality(case):
    x = case
    root, b = x['root'], x['state']['brief']
    q.adopt(x['c'], x['authority'], 'quality-policy')
    b['requirements'] = [dict(id=k, director_av=k == 'temporal') for k in ['grasp', 'arm', 'protected', 'temporal']]
    criteria = [dict(id=k, critical=True, anchor='Synthetic ' + k, cells=['plant'],
                     kind='judgment', human_av=k == 'temporal') for k in ['grasp', 'arm', 'protected', 'temporal']]
    b['production_contract397']['criteria'] = criteria
    b['production_contract397']['feature_map'] = {k: [k] for k in ['grasp', 'arm', 'protected', 'temporal']}
    ref = x['packet']['references'][0]['image']
    b['references'] = [dict(id='R', role='directional_design', binding=ref)]
    b['source_bindings'] = {'R': ref}
    need = dict(id='physical', purpose='physical_form', critical=True, question='Synthetic anatomy?', coverage=['front'])
    b['reference_readiness'] = dict(version=1, scope=dict(version=1, id='synthetic', kind='micro_appearance', needs=[need]),
        decisions={'physical': dict(decision='reuse_existing', status='sufficient', reason='Synthetic coverage',
            reopen_when='Changed claim', references=[dict(id='R', origin='director', observation='Synthetic',
            governs='Anatomy', excluded_authority='Not film style', provenance='Synthetic', rights_use='reference_only',
            coverage={'front': 'Synthetic'}, evidence=[ref])])})
    b['reference_mapping'] = {c['id']: ['physical'] for c in criteria}
    b['expert_plan'] = dict(realizations={c['id']: dict(reference_ids=['R']) for c in criteria})
    profiles = [dict(frame=276, view=v['id'], engine='EEVEE', subject='visible hand and support arm', width=24, height=24)
                for v in x['packet']['views']]
    b['quality511'] = dict(version=1, source=x['packet']['candidate']['artifacts']['native'],
        regions=[dict(id='hand', mode='mutable', entities=['wrist'], selectors={'wrist':['wrist']}, criteria=['grasp']),
                 dict(id='arm', mode='mutable', entities=['elbow', 'shoulder'], selectors={'elbow':['elbow'],'shoulder':['shoulder']}, criteria=['arm']),
                 dict(id='accepted', mode='frozen', entities=['horse'], selectors={'horse':['horse']}, criteria=['protected'])],
        dependencies=[['hand', 'arm']], evidence_conditions={k: {'plant': copy.deepcopy(profiles)}
                for k in ['grasp', 'arm', 'protected']})
    for v, profile in zip(x['packet']['views'], profiles):
        v['cells'] = [k + ':plant' for k in ['grasp', 'arm', 'protected']]
        v['conditions511'] = profile
    x['packet'] = o.packet_from_state(x['state'], x['packet']['candidate'], 'hand-form', 'builder-thread',
                                     x['packet']['views'], x['packet']['references'])
    cells = [dict(id=k + ':plant', status='PASS', observation='Synthetic only', reference_comparable=True,
             projection_limits='Synthetic', mismatches=[], closed_defects=[]) for k in ['grasp', 'arm', 'protected']]
    x['result']['cells'] = cells
    x['result']['readiness'] = [dict(id=v['id'], status='clear', visible_cells=v['cells'], observation='Synthetic')
                              for v in x['packet']['views']]
    candidate = x['packet']['candidate']
    before = write(root, 'before-readback.json', {k:0 for k in ['wrist','elbow','shoulder','horse']})
    after = write(root, 'after-readback.json', dict(wrist=1, elbow=0, shoulder=0, horse=0))
    witness = write(root, 'witness.json', dict(synthetic=True, source=b['quality511']['source'],
        native=candidate['artifacts']['native'], before=before, after=after))
    inventory = dict(source=b['quality511']['source'], candidate_digest=pk.digest(candidate),
                     native=candidate['artifacts']['native'], entities=[dict(id=k, changed=k == 'wrist', witness=witness)
                     for k in ['wrist', 'elbow', 'shoulder', 'horse']])
    sample_rows = [dict(id=v['id'], conditions=v['conditions511'], native=candidate['artifacts']['native'], image=v['image'])
                   for v in x['packet']['views']]
    for sample in sample_rows:
        profile = sample['conditions']
        sample['frame_manifest'] = write(root, sample['id'] + '-frames.json', [dict(
            frame=profile['frame'], view=profile['view'], sha256=sample['image']['sha256'],
            engine=profile['engine'], samples=8, camera_matrix=[[int(i==j) for j in range(4)] for i in range(4)])])
        sample['job'] = write(root, sample['id'] + '-job.json', dict(parent_native=candidate['artifacts']['native']['path'],
            recipe=dict(view=profile['view'], frames=[profile['frame']], width=24, height=24, samples=8)))
    result = dict(candidate=candidate, open_visible_defects=[],
        contract_checks397=[dict(id=k, status='NOT_RUN' if k == 'temporal' else 'PASS',
            cells=[dict(id='plant', status='NOT_RUN' if k == 'temporal' else 'PASS', evidence=['V1', 'V2'])])
            for k in ['grasp', 'arm', 'protected', 'temporal']],
        evidence={v['id']: dict(binding=v['image'], candidate_digest=pk.digest(candidate), mode='image')
                  for v in x['packet']['views']},
        quality511=dict(contract_digest=pk.digest(b['quality511']), changes=write(root, 'changes.json', inventory),
            evidence_inventory=write(root, 'samples.json', dict(candidate_digest=pk.digest(candidate), samples=sample_rows)),
            closures=[], outcome=dict(status='PASS', observation='Synthetic scoped result', counterexample='Synthetic arm regression',
                                      evidence=['V1', 'V2'])))
    x.update(final=result, inventory=inventory, samples=sample_rows)
    return x


def refresh(x, field, value):
    name = 'changes' if field == 'changes' else 'samples'
    x['final']['quality511'][field] = write(x['root'], name + '.json', value)


def promote(x, qualified=True):
    request = observed(x)
    evidence = write(x['root'], 'tech.json', dict(synthetic=True))
    o.technical(x['c'], request, [dict(status='PASS', observation='Synthetic', evidence=evidence)], 'tech')
    profiled(x, qualified=qualified)
    binding = write(x['root'], 'quality-review.json', x['final'])
    receipt = o.seal(x['c'], request, 'receipt', quality_review=binding)
    pointer = dict(id=receipt['id'], digest=pk.digest(receipt))
    x['final']['output_review485'] = pointer
    with closing(x['c'].connect()) as con:
        o.validate_promotion(x['root'], con, x['state'], x['packet']['candidate'], x['final'], {'grasp'})
    return receipt, pointer


def test_complete_positive_uses_actual485_path_and_keeps_human_av_pending(quality):
    x = quality
    receipt, _ = promote(x)
    assert receipt['quality511'] == pk.digest(x['state']['brief']['quality511'])
    result = q.validate_result(x['root'], x['state']['brief'], x['packet']['candidate'], x['final'])
    assert set(result['affected_regions']) == {'hand', 'arm', 'accepted'}
    assert x['final']['contract_checks397'][-1]['status'] == 'NOT_RUN'
    assert not receipt['production_approved']


@pytest.mark.parametrize('mutation,error', [
    ('arm', 'INFLUENCE_REVIEW'), ('cell', 'CELL_COVERAGE'), ('failure', 'CELL_FAILURE'),
    ('open', 'OPEN_VISIBLE'), ('human', 'HUMAN_AV'), ('outcome', 'ORIGINAL_OUTCOME'),
    ('profile', 'REPORT_CONTRACT'), ('known', 'ORIGINAL_INTENT_OR_CRITERIA_CHANGED')])
def test_readiness_is_not_an_average_or_local_success(quality, mutation, error):
    x = quality
    if mutation == 'arm': x['final']['contract_checks397'] = [r for r in x['final']['contract_checks397'] if r['id'] != 'arm']
    elif mutation == 'cell': x['final']['contract_checks397'][0]['cells'] = []
    elif mutation == 'failure': x['final']['contract_checks397'][1]['cells'][0]['status'] = 'FAIL'
    elif mutation == 'open': x['final']['open_visible_defects'] = ['thumb fused']
    elif mutation == 'human': x['final']['contract_checks397'][-1]['status'] = 'PASS'
    elif mutation == 'outcome': x['final']['quality511']['outcome']['status'] = 'FAIL'
    elif mutation == 'profile': x['final']['quality511']['contract_digest'] = '0' * 64
    else: x['state']['brief']['output_review485'] = dict(blocking_defects=[dict(id='thumb', criterion='grasp', cell='plant')])
    with pytest.raises(ValueError, match=error): promote(x)
    if mutation == 'known':
        with pytest.raises(ValueError, match='DEFECT_CLOSURE'):
            q.validate_result(x['root'], x['state']['brief'], x['packet']['candidate'], x['final'])


@pytest.mark.parametrize('mutation,error', [
    ('frozen', 'FROZEN_REGION'), ('entity', 'CHANGE_INVENTORY'), ('source', 'CHANGE_CANDIDATE'),
    ('native', 'CHANGE_NATIVE'), ('missing', 'CHANGE_WITNESS')])
def test_bound_change_inventory_cannot_omit_or_relabel_blast_zone(quality, mutation, error):
    x = quality
    if mutation == 'frozen':
        x['inventory']['entities'][-1]['changed'] = True
        after = write(x['root'], 'after-readback.json', dict(wrist=1, elbow=0, shoulder=0, horse=1))
        witness = json.loads((x['root'] / 'witness.json').read_text());witness['after'] = after
        wb = write(x['root'], 'witness.json', witness)
        for e in x['inventory']['entities']: e['witness'] = wb
    elif mutation == 'entity': x['inventory']['entities'].pop()
    elif mutation == 'source': x['inventory']['source'] = write(x['root'], 'other.blend', 'other')
    elif mutation == 'native': x['inventory']['native'] = write(x['root'], 'other.blend', 'other')
    else: x['inventory']['entities'][0].pop('witness')
    refresh(x, 'changes', x['inventory'])
    with pytest.raises(ValueError, match=error): promote(x)


@pytest.mark.parametrize('field,value', [('engine', 'CYCLES'), ('subject', 'obsolete hidden bone'),
    ('frame', 339), ('view', 'unreviewed'), ('width', 100)])
def test_actual_evidence_conditions_are_not_intended_profile_declarations(quality, field, value):
    x = quality
    x['samples'][0]['conditions'][field] = value
    refresh(x, 'evidence_inventory', dict(candidate_digest=pk.digest(x['packet']['candidate']), samples=x['samples']))
    with pytest.raises(ValueError, match='WRONG_FRAME_VIEW_SUBJECT_OR_RENDERER'): promote(x)


def test_missing_required_view_or_phase_blocks_even_when_remaining_image_passes(quality):
    x = quality
    for row in x['final']['contract_checks397'][:-1]: row['cells'][0]['evidence'] = ['V1']
    with pytest.raises(ValueError, match='MISSING_REQUIRED_PHASE_OR_VIEW'): promote(x)


def test_outside_review_image_cannot_supply_a_closure(quality):
    x = quality
    x['packet']['views'][0].pop('conditions511')
    with pytest.raises(ValueError, match='UNREVIEWED_SAMPLE'): promote(x)


def test_unqualified_critic_still_cannot_certify(quality):
    with pytest.raises(ValueError, match='REVIEWER_NOT_QUALIFIED'): promote(quality, qualified=False)


def test_critical_motion_needs_video_not_just_stills(quality):
    x = quality
    x['state']['brief']['reference_readiness']['scope']['needs'][0]['purpose'] = 'motion_mechanics'
    with pytest.raises(ValueError, match='MOTION_VIDEO_REQUIRED'):
        q.contract(x['root'], x['state']['brief'])


def test_generated_reference_still_requires_real_corroboration(quality):
    x = quality
    x['state']['brief']['reference_readiness']['decisions']['physical']['references'][0]['origin'] = 'built_in_image'
    with pytest.raises(ValueError, match='UNCORROBORATED'):
        q.contract(x['root'], x['state']['brief'])


def test_severe_escape_blocks_receipt_and_profile_reuse_but_preserves_history(quality):
    x = quality
    _, pointer = promote(x)
    old = x['c'].state('t')
    q.record_escape(x['c'], pointer, ['grasp'], {'view': x['packet']['views'][0]['image']},
                    x['authority'], 'SYNTHETIC test authority only', 'escape')
    assert x['c'].state('t') == old
    with closing(x['c'].connect()) as con:
        with pytest.raises(ValueError, match='PROFILE_SUSPENDED'): o._receipt(x['root'], con, pointer)
        assert any(e['id'] == 'escape' for e in o.events(con))
    with pytest.raises(ValueError, match='ESCAPE_REASSESSMENT'): profiled(x)


def test_well_formed_but_false_anatomy_observation_is_not_detected_by_software(quality):
    # Deliberate semantic negative control. All-black fixture pixels and invented
    # observations cannot establish a fist. Software acceptance is NOT art proof.
    x = quality
    x['result']['cells'][0]['observation'] = 'FALSE SEMANTIC ASSERTION: this proves natural anatomy'
    receipt, _ = promote(x)
    assert receipt['qualification'] == 'QUALIFIED'  # entirely fabricated qualification fixture
    assert x['runtime']['synthetic'] is False  # metadata alone cannot establish actual evidence truth


def test_actual_controller_final_review_cannot_bypass_new_contract(setup):
    root, c, brief, _ = setup
    start(setup); attach(root, c, brief)
    c.replan('t', 'STRATEGIZING', 'Synthetic typed contract', 'replan511')
    submit(c, 't', brief, 'plan511'); build(root, c, event='build511')
    o.adopt(c, bind(root, 'authority.md'), 'adopt485')
    q.adopt(c, bind(root, 'authority.md'), 'adopt511')
    with pytest.raises(ValueError, match='CONTRACT_REQUIRED'):
        submit(c, 't', checks(brief, review(root, c)), 'inline-pass511')
    assert c.state('t')['stage'] == 'REVIEWING'


def test_new_policy_cannot_consume_old_receipt_without_quality_report(case):
    x = case
    _, _, pointer = completed(x)
    q.adopt(x['c'], x['authority'], 'new-policy')
    with closing(x['c'].connect()) as con, pytest.raises(ValueError, match='SEALED_REVIEW_REQUIRED'):
        o._receipt(x['root'], con, pointer)


def test_sealing_cannot_skip_bound_quality_report(quality):
    x = quality
    request = observed(x)
    o.technical(x['c'], request, [dict(status='PASS', observation='Synthetic',
        evidence=write(x['root'], 'tech.json', {}))], 'tech')
    profiled(x)
    with pytest.raises(ValueError, match='BOUND_INVENTORY_REQUIRED'):
        o.seal(x['c'], request, 'missing-report')


def test_stale_change_evidence_revokes_even_a_previously_valid_receipt(quality):
    x = quality
    _, pointer = promote(x)
    (x['root'] / 'witness.json').write_text('changed')
    with closing(x['c'].connect()) as con, pytest.raises(ValueError):
        o._receipt(x['root'], con, pointer)


def test_valid_explicit_profile_reassessment_can_restore_only_with_new_qualification(quality):
    x = quality
    _, pointer = promote(x)
    q.record_escape(x['c'], pointer, ['grasp'], {'view': x['packet']['views'][0]['image']},
                    x['authority'], 'SYNTHETIC test authority only', 'escape')
    report = json.loads((x['root'] / 'profile.json').read_text())
    report['addressed_quality_escapes511'] = ['escape']
    rb = write(x['root'], 'new-profile.json', report)
    qb = write(x['root'], 'new-qualification.json', dict(decision='qualify_output_review485', report=rb,
        domain='hand-form', human_source=x['authority'], human_excerpt='SYNTHETIC test authority only'))
    o.register_profile(x['c'], rb, qb, 'new-profile')
    with closing(x['c'].connect()) as con:
        latest = [e for e in o.events(con) if e['kind'] == 'profile'][-1]
        q.check_profile(con, latest)
        with pytest.raises(ValueError, match='CALIBRATION_CHANGED'):
            o._receipt(x['root'], con, pointer)  # renewal never revives the old subject receipt


def test_native_operation_admission_requires_quality_contract_after_adoption(quality):
    x = quality
    state = copy.deepcopy(x['state']);state['brief'].pop('quality511')
    with pytest.raises(ValueError, match='CONTRACT_REQUIRED'):
        pc.native_operation(x['root'], state, 'does-not-run', {}, {}, {})


def test_progress_label_cannot_substitute_for_result_closure(quality):
    x = quality
    x['final']['quality511']['outcome']['status'] = 'PROGRESS'
    with pytest.raises(ValueError, match='ORIGINAL_OUTCOME'): promote(x)


def test_successful_defect_closure_must_match_admitted_cell_and_visible_evidence(quality):
    x = quality
    b = x['state']['brief']
    b['output_review485'] = dict(blocking_defects=[dict(id='thumb', criterion='grasp', cell='plant')])
    x['packet'] = o.packet_from_state(x['state'], x['packet']['candidate'], 'hand-form', 'builder-thread',
                                     x['packet']['views'], x['packet']['references'])
    x['result']['cells'][0]['closed_defects'] = [dict(id='thumb', resolution='fixed', observation='Synthetic closure', views=['V1','V2'])]
    closure = dict(id='thumb', criterion='grasp', cell='plant', resolution='fixed', observation='Synthetic', evidence=['V1','V2'])
    x['final']['quality511']['closures'] = [closure]
    promote(x)
    closure['cell'] = 'wrong phase'
    with pytest.raises(ValueError, match='DEFECT_NOT_CLOSED'):
        q.validate_result(x['root'], b, x['packet']['candidate'], x['final'])


def test_retrospective_requires_this_gate_witness_not_generic_other_failure(quality):
    x = quality
    gate = dict(id='frame-visible-arm', status='OPEN')
    data = dict(evidence={'view': x['packet']['views'][0]['image']}, quality511=dict(
        gate='arm', gate_digest=pk.digest(gate), category='regression', signal='upper-arm twist',
        expected='Twist reduced without wrist drift', counterfactual='Relief-only correction leaves pose unchanged',
        witness=x['packet']['views'][0]['image']))
    q.retrospective(x['root'], x['state'], 'arm', gate, data)
    data['quality511']['gate'] = 'unrelated wrist failure'
    with pytest.raises(ValueError, match='RETRO_GATE_WITNESS'):
        q.retrospective(x['root'], x['state'], 'arm', gate, data)


def test_changed_boolean_cannot_contradict_bound_before_after_values(quality):
    x = quality
    x['inventory']['entities'][0]['changed'] = False
    refresh(x, 'changes', x['inventory'])
    with pytest.raises(ValueError, match='BOOLEAN_CONTRADICTS_READBACK'): promote(x)


def test_complete_readback_cannot_drop_an_unmapped_changed_entity(quality):
    x = quality
    after = write(x['root'], 'after-readback.json', dict(wrist=1, elbow=0, shoulder=0, horse=0, unlisted_prop=1))
    witness = json.loads((x['root'] / 'witness.json').read_text());witness['after'] = after
    wb = write(x['root'], 'witness.json', witness)
    for e in x['inventory']['entities']: e['witness'] = wb
    refresh(x, 'changes', x['inventory'])
    with pytest.raises(ValueError, match='UNMAPPED_READBACK_ENTITY'): promote(x)


def test_worker_manifest_cannot_be_replaced_by_a_summary_of_intended_settings(quality):
    x = quality
    manifest = json.loads((x['root'] / 'V1-frames.json').read_text());manifest[0]['engine'] = 'CYCLES'
    x['samples'][0]['frame_manifest'] = write(x['root'], 'V1-frames.json', manifest)
    refresh(x, 'evidence_inventory', dict(candidate_digest=pk.digest(x['packet']['candidate']), samples=x['samples']))
    with pytest.raises(ValueError, match='WORKER_IMAGE_OR_ENGINE'): promote(x)


def test_worker_job_native_owner_is_checked(quality):
    x = quality
    job = json.loads((x['root'] / 'V1-job.json').read_text());job['parent_native'] = 'unrelated.blend'
    x['samples'][0]['job'] = write(x['root'], 'V1-job.json', job)
    refresh(x, 'evidence_inventory', dict(candidate_digest=pk.digest(x['packet']['candidate']), samples=x['samples']))
    with pytest.raises(ValueError, match='WORKER_NATIVE_OWNER'): promote(x)


def test_subset_receipt_cannot_hide_a_coupled_critical_claim(quality):
    x = quality
    for view in x['packet']['views']: view['cells'] = ['grasp:plant']
    x['packet'] = o.packet_from_state(x['state'], x['packet']['candidate'], 'hand-form', 'builder-thread',
                                     x['packet']['views'], x['packet']['references'], subset={'grasp'})
    x['result']['cells'] = x['result']['cells'][:1]
    for row in x['result']['readiness']: row['visible_cells'] = ['grasp:plant']
    with pytest.raises(ValueError, match='UNREVIEWED_SAMPLE|SEAL_SCOPE'):
        promote(x)


def test_retrospective_effect_must_test_the_admitted_prediction(quality):
    x = quality
    witness = x['packet']['views'][0]['image']
    response = dict(quality511=dict(signal='upper-arm twist'))
    evaluation = dict(evidence={'view':witness}, quality511=dict(signal='upper-arm twist', actual='Synthetic observed delta', witness=witness))
    q.retrospective_effect(x['root'], x['state'], response, evaluation)
    evaluation['quality511']['signal'] = 'unrelated texture improvement'
    with pytest.raises(ValueError, match='RETRO_EFFECT_SIGNAL'):
        q.retrospective_effect(x['root'], x['state'], response, evaluation)


def test_real_controller_plan_build_review_and_delivery_with511_and_pending_av(setup, monkeypatch):
    """Full controller stages, mocked inference/media; no scene or AV qualification."""
    from PIL import Image
    from movie_factory import production_workflow as wf, staged_runner as sr
    from test_reference_readiness378 import physical
    from reference_fixtures378 import application, review as reference_review
    import expert_fixtures as ef
    root, _, brief, fresh = setup
    c = wf.Controller(root, '.runtime/factory-entry.sqlite3')
    start((root, c, brief, fresh));attach(root, c, brief);physical(root, brief)
    Image.new('RGB', (24,24), (20,30,40)).save(root/'evidence.jpg')
    image, native = bind(root,'evidence.jpg'), bind(root,'candidate.bin')
    profiles=[dict(frame=276,view=v,engine='EEVEE',subject='synthetic actor',width=24,height=24) for v in ['V1','V2']]
    brief['quality511']=dict(version=1,source=native,regions=[dict(id='actor',mode='mutable',entities=['actor'],selectors={'actor':['actor']},criteria=['appearance'])],dependencies=[],evidence_conditions={'appearance':{'front':profiles}})
    authority=bind(root,'authority.md');o.adopt(c,authority,'adopt485');q.adopt(c,authority,'adopt511')
    c.replan('t','STRATEGIZING','Synthetic quality contract','replan511full')
    submit(c,'t',brief,'plan511full')
    packet=c.packet('t');candidate=dict(version='synthetic-full511',artifacts=dict(native=native,image=image))
    built=dict(fingerprint=packet['fingerprint'],requirement_uses=ef.uses(packet['brief']),candidate=candidate,
        reference_uses={r['id']:dict(reference_digest=pk.digest(r),application='Synthetic reference use') for r in brief['references']},reference_application=application(brief['reference_readiness']))
    submit(c,'t',built,'build511full')
    result=checks(brief,review(root,c));result['candidate']=candidate
    result['reference_readiness_review']=reference_review(brief['reference_readiness'])
    result['evidence']['frame2']=dict(result['evidence']['frame'])
    result['contract_checks397'][0]['cells'][0]['evidence']=['frame','frame2']
    before=write(root,'full-before.json',dict(actor=0));after=write(root,'full-after.json',dict(actor=1))
    witness=write(root,'full-witness.json',dict(source=native,native=native,before=before,after=after))
    changes=write(root,'full-changes.json',dict(source=native,native=native,candidate_digest=pk.digest(candidate),entities=[dict(id='actor',changed=True,witness=witness)]))
    samples=[]
    for ident,profile in zip(['frame','frame2'],profiles):
        fm=write(root,ident+'-frames.json',[dict(frame=276,view=profile['view'],sha256=image['sha256'],engine='EEVEE',samples=8,camera_matrix=[[int(i==j) for j in range(4)] for i in range(4)])])
        job=write(root,ident+'-job.json',dict(parent_native=native['path'],recipe=dict(view=profile['view'],frames=[276],width=24,height=24,samples=8)))
        samples.append(dict(id=ident,native=native,image=image,conditions=profile,frame_manifest=fm,job=job))
    result['quality511']=dict(contract_digest=pk.digest(brief['quality511']),changes=changes,
        evidence_inventory=write(root,'full-samples.json',dict(candidate_digest=pk.digest(candidate),samples=samples)),closures=[],outcome=dict(status='PASS',observation='Synthetic integration',counterexample='Unlisted defect remains possible',evidence=['frame','frame2']))
    state=c.state('t');views=[dict(id=p['view'],role=role,cells=['appearance:front'],image=image,conditions511=p) for p,role in zip(profiles,['revealing','intended'])]
    frozen=o.packet_from_state(state,candidate,'synthetic-film-actor','builder',views,[dict(id='R',image=image,role='synthetic',limits='Not physical evidence')])
    obs=dict(readiness=[dict(id=v['id'],status='clear',visible_cells=v['cells'],observation='Synthetic') for v in views],cells=[dict(id='appearance:front',status='PASS',observation='Synthetic',reference_comparable=True,projection_limits='No physical claim',mismatches=[],closed_defects=[])])
    runtime=dict(model='gpt-6.1-sol',reasoning_effort='high',new_context=True,thread_id='mock-fresh',synthetic=False)
    class Fake:
        def __init__(self,*args,**kwargs):pass
        def infer(self,request):return dict(result=obs,runtime=runtime)
        def close(self):pass
    monkeypatch.setattr(sr,'CodexProtocol',Fake)
    o.authorize_calls(c,authority,1,'production','grant-full')
    request=o.prepare(c,frozen,'request-full');prompt,images=o.model_input(frozen)
    response=o.run_frozen(c,'grant-full',prompt,images,root/'mock-neutral',root/'mock-response.json','call-full',request=request)
    o.observe(c,request,response['result'],'call-full','observe-full')
    o.technical(c,request,[dict(status='PASS',observation='Synthetic',evidence=changes)],'tech-full')
    report=write(root,'full-profile.json',dict(domain='synthetic-film-actor',model='gpt-6.1-sol',criteria_digest=pk.digest(frozen['criteria']),real_image_review=True,positive_domain_coverage=True,held_out_labels=True,severe_false_passes=0,false_rejections=0,synthetic=False))
    qualification=write(root,'full-qualification.json',dict(decision='qualify_output_review485',report=report,domain='synthetic-film-actor',human_source=authority,human_excerpt='SYNTHETIC'))
    o.register_profile(c,report,qualification,'profile-full')
    receipt=o.seal(c,request,'receipt-full',quality_review=write(root,'full-quality-review.json',result))
    result['output_review485']=dict(id=receipt['id'],digest=pk.digest(receipt))
    state=submit(c,'t',result,'review-full')
    assert state['stage']=='READY_FOR_DIRECTOR_AV'
    delivered=c.deliver('t','deliver-full')
    assert not delivered['receipt']['production_approved'] and not delivered['receipt']['director_approved']


def test_a_still_or_invalid_file_renamed_mov_is_not_a_motion_reference(quality, monkeypatch):
    import subprocess
    x = quality
    video = write(x['root'],'renamed.mov','not a video')
    monkeypatch.setattr('shutil.which',lambda name:'/synthetic/ffprobe')
    def invalid(*a,**kw):raise subprocess.CalledProcessError(1,a[0])
    monkeypatch.setattr(subprocess,'run',invalid)
    with pytest.raises(ValueError,match='INVALID_VIDEO_REFERENCE'):q.video_reference(x['root'],video)


def test_reference_motion_phases_cannot_be_replaced_by_one_global_speed_check(quality):
    x = quality;b=x['state']['brief'];quality_contract=copy.deepcopy(b['quality511'])
    needs={'rear':dict(critical=True,purpose='motion_mechanics',coverage=['brace','rise','land'])}
    with pytest.raises(ValueError,match='MOTION_TIMING_COVERAGE'):
        q.motion_timing_contract(b,quality_contract,needs)
    b['production_contract397']['criteria'].append(dict(id='phase_clock',kind='measurement',critical=True,human_av=False,
        cells=['brace','rise','land'],coordinate_space='elapsed_seconds'))
    quality_contract['motion_timing']={'rear':{phase:dict(criterion='phase_clock',cell=phase) for phase in needs['rear']['coverage']}}
    q.motion_timing_contract(b,quality_contract,needs)
    quality_contract['motion_timing']['rear']['rise']['cell']='brace'
    with pytest.raises(ValueError,match='MOTION_CLOCK_CRITERION'):
        q.motion_timing_contract(b,quality_contract,needs)


def test_qualitative_success_cannot_override_a_calibrated_numeric_failure(quality):
    x=quality;b=x['state']['brief'];candidate=x['packet']['candidate']
    c=next(v for v in b['production_contract397']['criteria'] if v['id']=='arm')
    c.update(kind='measurement',coordinate_space='native_matrix',profile='synthetic',metric_key='joint_error',comparator='lte',threshold=.01)
    for name,value in [('calibration',0.0),('negative_control',1.0)]:
        measurement=write(x['root'],name+'-raw.json',dict(joint_error=value,cell='plant',candidate_digest=pk.digest(candidate),coordinate_space='native_matrix',profile='synthetic'))
        c[name]=write(x['root'],name+'.json',dict(schema=1,purpose=name,conditions=pc.metric_conditions(c),applicability='Synthetic control',control=dict(candidate=candidate,cell='plant',measurement=measurement)))
    actual=write(x['root'],'actual-numeric-failure.json',dict(joint_error=1.0,cell='plant',candidate_digest=pk.digest(candidate),coordinate_space='native_matrix',profile='synthetic'))
    next(v for v in b['requirements'] if v['id']=='arm')['modes']=['technical']
    x['final']['evidence']['numeric']=dict(binding=actual,mode='technical',candidate_digest=pk.digest(candidate))
    check=next(v for v in x['final']['contract_checks397'] if v['id']=='arm')
    check.update(observation='Synthetic favorable observation despite failing value')
    check['cells'][0]['evidence']=['numeric']
    with pytest.raises(ValueError,match='MEASUREMENT_VERDICT_CONTRADICTION'):
        q.validate_result(x['root'],b,candidate,x['final'])
