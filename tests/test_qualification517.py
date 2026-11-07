"""Protocol/adversarial tests. Synthetic authority is never perceptual gold."""
import copy
import json
from pathlib import Path

import pytest

from movie_factory import qualification517 as q, output_review485 as o
from movie_factory import production_knowledge as pk, staged_runner as sr
from test_output_review485 import case, write, observed, completed


CATALOG=Path(__file__).resolve().parents[1]/'results/workflow517/catalog.json'


def test_fifty_cases_have_balanced_variants_but_no_art_qualification():
    data=json.loads(CATALOG.read_text());r=q.validate_catalog(data)
    assert r['scenarios']==50 and r['modalities']=={'motion':25,'appearance':25}
    assert r['variants']==150 and r['reserved']==20 and not r['perceptual_qualification']
    prompt=q.planner_input(data['scenarios'])
    assert all(set(c)=={'id','brief','context','audience_outcome'} for c in prompt['cases'])
    assert not any(k in json.dumps(prompt) for k in ['expected_mechanisms','oracle_basis','variants','oracle_basis'])


def test_reject_all_set_or_cross_family_leak_cannot_be_called_balanced():
    data=json.loads(CATALOG.read_text());bad=copy.deepcopy(data)
    bad['scenarios'][0]['variants']=bad['scenarios'][0]['variants'][:1]
    with pytest.raises(ValueError,match='BALANCED_VARIANTS'):q.validate_catalog(bad)
    bad=copy.deepcopy(data);bad['scenarios'][1]['split']='reserved'
    with pytest.raises(ValueError,match='FAMILY_SPLIT_LEAK'):q.validate_catalog(bad)
    bad=copy.deepcopy(data);bad['scenarios'][1]['brief']=bad['scenarios'][0]['brief'];bad['scenarios'][1]['context']=bad['scenarios'][0]['context']
    with pytest.raises(ValueError,match='DUPLICATED_ORDINARY_CASES'):q.validate_catalog(bad)


def transfer(root):
    source=write(root,'lesson.md','SYNTHETIC: judge the coupled chain, not a single contact distance.')
    return dict(requirements=[dict(id='step')],reference_readiness={'scope':{'needs':[dict(id='load')]}},
        learning_transfer517=dict(version=1,semantic_status='REQUIRES_ACTUAL_CHALLENGE',principles=[dict(
            id='coupling',source=source,principle='Inspect coupled support.',applies_when='A contact carries load.',
            counterexample='An unloaded foot may rotate freely.',limits='Not a universal ankle angle.')],
            derivations=[dict(id='step',origin='learning',principles=['coupling'],
                applicability='A person steps onto a solid ledge.',mechanism='support transfer',
                observable_target='Loaded boot stays supported on the tread.',failure_probe='Loaded toe floating above tread.',
                limits='Does not certify full-speed fluidity.',influence_regions=['foot','knee','pelvis'],reference_needs=['load'])]))


def test_transfer_links_general_learning_to_new_body_part_without_universal_pose(tmp_path):
    data=transfer(tmp_path);q.transfer_contract(tmp_path,data)
    data['learning_transfer517']['derivations'][0]['origin']='craft_inference'
    data['learning_transfer517']['derivations'][0]['principles']=[]
    q.transfer_contract(tmp_path,data)  # New craft knowledge need not pretend to be a prior incident.
    with pytest.raises(ValueError,match='TRANSFER_CONTRACT_REQUIRED'):
        q.transfer_contract(tmp_path,{},required=True)


@pytest.mark.parametrize('field,value', [('principles',['missing']),('reference_needs',['unknown']),('influence_regions',[])])
def test_derivation_cannot_drop_reference_or_coupled_context(tmp_path,field,value):
    data=transfer(tmp_path);data['learning_transfer517']['derivations'][0][field]=value
    with pytest.raises(ValueError):q.transfer_contract(tmp_path,data)


def test_schema_can_still_accept_a_semantically_wrong_explanation(tmp_path):
    data=transfer(tmp_path)
    data['learning_transfer517']['derivations'][0]['mechanism']='Keep every ankle at a constant angle.'
    q.transfer_contract(tmp_path,data)
    # Retained semantic negative control: linked fields do NOT qualify reasoning.
    assert data['learning_transfer517']['semantic_status']=='REQUIRES_ACTUAL_CHALLENGE'


def broaden(case,status='FAIL'):
    case['state']['brief']['learning_transfer517']={'derivations':[{'influence_regions':['hand','upper_arm']}]}
    case['packet']=o.packet_from_state(case['state'],case['packet']['candidate'],'hand-form','builder-thread',
                                       case['packet']['views'],case['packet']['references'])
    case['result']['outcome_review517']=dict(status=status,observation='SYNTHETIC original-intent check',views=['V1','V2'],
        unlisted_findings=[] if status=='PASS' else [dict(region='upper_arm',observation='SYNTHETIC coupled twist',views=['V2'],severity='blocking')])


def test_local_pass_global_failure_is_retained_in_actual_receipt(case):
    broaden(case)
    request=observed(case)
    o.technical(case['c'],request,[dict(status='PASS',observation='SYNTHETIC source good',evidence=case['authority'])],'tech')
    receipt=o.seal(case['c'],request,'receipt')
    assert receipt['visual_verdict']=='FAIL' and receipt['qualification']=='NOT_QUALIFIED'


def test_unlisted_blocker_cannot_be_marked_pass_or_omitted(case):
    broaden(case,'PASS');case['result']['outcome_review517']['unlisted_findings']=[dict(
        region='upper_arm',observation='SYNTHETIC twist',views=['V2'],severity='blocking')]
    with pytest.raises(ValueError,match='UNLISTED_BLOCKER'):observed(case)


def test_broader_prompt_preserves_original_intent_and_does_not_include_builder_claims(case):
    broaden(case,'PASS');prompt,_=o.model_input(case['packet'])
    assert 'outcome_scope517' in prompt and prompt['intent']=='Credible staff grasp'
    assert 'builder-thread' not in json.dumps(prompt)


def test_unrelated_guard_rejection_is_not_successful_defect_detection():
    a=q.diagnose_control({'status':'FAIL','signal':'loaded_foot_slides'}, {'status':'FAIL','signal':'stale_hash'})
    assert a['verdict_match'] and not a['detected']


def events(values):
    return dict(space='elapsed_seconds',playback_rate=1,source={'test':'SYNTHETIC'},event_method='Test event annotation',events=values)


def test_global_duration_match_cannot_hide_wrong_phase_timing():
    ref=events({'prep':[0,0],'rise':[1,1],'land':[2,2]})
    got=events({'prep':[0,0],'rise':[.1,.1],'land':[2,2]})
    phases=[dict(id='prep',start='prep',end='rise',minimum_ratio=.8,maximum_ratio=1.2,calibration='SYNTHETIC controls'),
            dict(id='descent',start='rise',end='land',minimum_ratio=.8,maximum_ratio=1.2,calibration='SYNTHETIC controls')]
    r=q.compare_events(ref,got,phases)
    assert r['status']=='FAIL' and not r['fluidity_qualified']


def test_uncertain_event_duration_is_not_passed():
    ref=events({'a':[0,0],'b':[1,1]});got=events({'a':[0,.3],'b':[.9,1.1]})
    r=q.compare_events(ref,got,[dict(id='phase',start='a',end='b',minimum_ratio=.8,maximum_ratio=1.2,calibration='SYNTHETIC')])
    assert r['status']=='NOT_RUN'


def test_intervention_must_use_actual_source_values(tmp_path):
    before=write(tmp_path,'before.json',{'owner_check':'FAIL'});after=write(tmp_path,'after.json',{'owner_check':'PASS'})
    data=dict(category='evidence',hypothesis='Wrong owner',prediction='Correct source owner fixes crop',
        counterfactual='Changing material will not fix ownership',signal='owner_check',
        before=dict(evidence=before,selector=['owner_check'],observed='FAIL'),
        after=dict(evidence=after,selector=['owner_check'],observed='PASS'))
    r=q.validate_intervention(tmp_path,data);assert r['signal_changed'] and not r['cause_proven']
    data['after']['observed']='FAIL'
    with pytest.raises(ValueError,match='VALUE_REWRITTEN'):q.validate_intervention(tmp_path,data)


def test_failed_intervention_is_recordable_but_cannot_claim_effectiveness(tmp_path):
    from movie_factory import quality_readiness511 as quality
    before=write(tmp_path,'a.json',{'owner':'FAIL'});after=write(tmp_path,'b.json',{'owner':'FAIL'})
    trial=dict(category='evidence',hypothesis='Wrong owner',prediction='Owner check changes',counterfactual='Texture irrelevant',signal='owner',
        before=dict(evidence=before,selector=['owner'],observed='FAIL'),after=dict(evidence=after,selector=['owner'],observed='FAIL'))
    assert not q.validate_intervention(tmp_path,trial)['signal_changed']
    state={'brief':{'quality511':{},'learning_transfer517':{}}};response={'quality511':{'signal':'owner'}}
    evaluation=dict(result='ineffective',evidence={'after':after},quality511=dict(signal='owner',actual='Still failed',witness=after),intervention517=trial)
    quality.retrospective_effect(tmp_path,state,response,evaluation)
    evaluation['result']='effective'
    with pytest.raises(ValueError,match='NO_OBSERVED_CHANGE'):quality.retrospective_effect(tmp_path,state,response,evaluation)
    evaluation['result']='ineffective';trial['signal']='unrelated'
    with pytest.raises(ValueError,match='SIGNAL_WITNESS'):quality.retrospective_effect(tmp_path,state,response,evaluation)


def test_explicit_text_campaign_uses_planner_without_creating_production_review(case,monkeypatch):
    root=case['root'];authority=write(root,'new-authority.md','SYNTHETIC finite text diagnostic')
    prompt=write(root,'text-prompt.json',{'brief':'Climb one step.'});oracle=write(root,'oracle.json',{'kind':'unscored semantic challenge'})
    data=dict(version=2,authority=authority,maximum_calls=1,purpose='calibration',model='gpt-6.1-sol',effort='high',oracle=oracle,
        calls=[dict(id='text1',domain='planning',repeat_of=None,prompt=prompt,images=[],actor='planner',modality='text')])
    campaign=write(root,'campaign.json',data)
    o.authorize_calls(case['c'],authority,1,'calibration','textgrant',campaign=campaign)
    class Fake:
        def __init__(self,*a,**kw):pass
        def infer(self,request):
            assert request['actor']=='planner' and request['image_paths']==[]
            return dict(result={'cases':[]},runtime=copy.deepcopy(case['runtime']))
        def close(self):pass
    monkeypatch.setattr(sr,'CodexProtocol',Fake)
    r=o.run_frozen(case['c'],'textgrant',{'brief':'Climb one step.'},[],root/'neutral',root/'response.json','text1')
    assert r['result']=={'cases':[]}
    with pytest.raises(ValueError):o.observe(case['c'],'invented-production-request',r['result'],'text1','fake')


def test_evidence_handler_cannot_expand_static_source_to_motion():
    from movie_factory.adapters.blender.nihang_control import validate
    recipe=dict(operation='nihang_evidence517',frame=276,frames=[276],view='grip508_palmar',width=512,height=512,samples=4)
    validate(recipe)
    with pytest.raises(ValueError):validate(dict(recipe,frame=277,frames=[277]))


def test_legacy_agent_receipt_cannot_evade_broader_review_after_adoption(case,monkeypatch):
    _,receipt,pointer=completed(case)
    assert receipt['qualification']=='QUALIFIED'  # Software fixture only.
    monkeypatch.setattr(q,'policy',lambda *a,**kw: {'version':1})
    with case['c'].connect() as con,pytest.raises(ValueError,match='BROADER_SCOPE_REQUIRED'):
        o._receipt(case['root'],con,pointer)
    with case['c'].connect() as con:
        assert o._receipt(case['root'],con,pointer,acceptance_required=False)==receipt


def test_adopted_context_verifies_excerpts_and_explicit_exclusions(case):
    root=case['root'];source=write(root,'causal.md','Contact and support differ.\nCheck the coupled chain.')
    def row(ident,line):return dict(id=ident,source=source,principle='Scoped causal lesson',applies_when='Support matters',
        counterexample='An unloaded contact',limits='Not anatomical qualification',source_excerpt=dict(start_line=line,end_line=line,
            text=(root/'causal.md').read_text().splitlines()[line-1]))
    pack=write(root,'principles.json',dict(principles=[row('contact',1),row('coupling',2)]))
    q.adopt(case['c'],case['authority'],'adopt517',principles=pack)
    got=q.context(root,['coupling']);assert [p['id'] for p in got['principles']]==['coupling'] and got['excluded_ids']==['contact']
    with pytest.raises(ValueError,match='UNKNOWN_PRINCIPLE'):q.context(root,['invented'])
    (root/'causal.md').write_text('Changed source')
    with pytest.raises(ValueError):q.context(root)


def test_protocol_fact_correction_preserves_authority_and_requires_a_verified_chain(case):
    root=case['root'];old=write(root,'protocol-old.md','SYNTHETIC initial protocol')
    new=write(root,'protocol-new.md','SYNTHETIC corrected fact, identical authority')
    initial=q.adopt(case['c'],case['authority'],'adopt517-protocol',protocol=old)
    q.amend_protocol(case['c'],new,'Correct a fact using bound evidence.',[old,new],'protocol-correction')
    active=q.policy(root)
    assert active==dict(initial,protocol=new) and (root/'protocol-old.md').read_text()=='SYNTHETIC initial protocol'
    with case['c'].transaction() as con:
        o.append(con,'invalid-protocol-chain','qualification_protocol517_amendment',dict(before='wrong-prior-state',protocol=old,evidence=[old]))
    with pytest.raises(ValueError,match='AMENDMENT_CHAIN'):q.policy(root)


def test_text_repeat_cannot_be_graded_by_an_image_cell_oracle(case):
    root=case['root'];prompt=write(root,'text.json',{'brief':'Climb a step'});oracle=write(root,'oracle517.json',{})
    call=dict(id='t1',domain='transfer',repeat_of=None,prompt=prompt,images=[],actor='planner',modality='text')
    manifest=dict(version=2,authority=case['authority'],maximum_calls=2,purpose='calibration',model='gpt-6.1-sol',effort='high',oracle=oracle,
        calls=[call,dict(call,id='t2',repeat_of='t1')])
    with pytest.raises(ValueError,match='TEXT_REPEAT_UNSUPPORTED'):o._campaign517(root,case['authority'],manifest)


@pytest.mark.parametrize('mutation',[None,'art','target'])
def test_closed_native_evidence_render_is_only_technical_transport(case,mutation):
    c=dict(id='ownership',kind='evidence',human_av=False)
    op=dict(id='probe',requires=['transport'],produces=['transport'],**{'class':'control'})
    state={'brief':{'production_contract397':{'criteria':[c],'operations':[op]}}}
    if mutation=='art':c['kind']='judgment'
    if mutation=='target':op['produces']=['target_form']
    with case['c'].connect() as con:
        if mutation:
            with pytest.raises(ValueError):o.preflight_render(case['root'],con,state,'probe',{'operation':'nihang_evidence517'})
        else:
            r=o.preflight_render(case['root'],con,state,'probe',{'operation':'nihang_evidence517'})
            assert r==dict(criteria=['ownership'],role='progress',technical_only517=True)


@pytest.mark.parametrize('filename',['qualification517.py','qualification_support517.py','quality_readiness511.py','output_review485.py'])
def test_planning_engine_pins_transitive_enforcement(monkeypatch,filename):
    from movie_factory import planning_pipeline as pp
    before=pp.engine_digest();real=pk.file_hash
    monkeypatch.setattr(pk,'file_hash',lambda path:'changed-enforcement' if Path(path).name==filename else real(path))
    assert pp.engine_digest()!=before
