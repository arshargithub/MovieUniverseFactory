"""Scope/provenance guards only. No claim of autonomous performance judgment."""
import copy,json
import pytest
from movie_factory import outcome_review463 as o,production_knowledge as pk
from test_outcome_review463 import case,write


def phase_case(case):
    r,b,c,v,m=copy.deepcopy(case)
    b['work_unit']=dict(id='phase',phase='loading',primary_outcome='Responsive rein reach',appearance_proof=dict(poses=[303],views=['film']))
    v['contract_checks397'][0]['status']='NOT_RUN';v['contract_checks397'][0]['cells'][0]['status']='NOT_RUN'
    clip=write(r,'preview.mp4','synthetic');v.update(status='AWAITING_DIRECTOR_PHASE_AV',manifest=b['outcome_review463']['manifest'],clip=clip,candidate=c,frames=[303],checked_views=['film'])
    q=dict(status='AWAITING_DIRECTOR_PHASE_AV',phase_scope=dict(unit='phase',phase='loading',outcome='Responsive rein reach',claims=['plant']),candidate=dict(clip=clip),pending_human_judgments=['Does the phase feel fluid?'],open_visible_defects=[],out_of_scope_unaccepted=['All remaining original claims remain unaccepted.'],outcome_review463=write(r,'review.json',v))
    return r,b,c,v,q


def test_phase_queue_keeps_performance_pending(case):
    r,b,c,v,q=phase_case(case);o.phase_handoff(r,b,q)
    with pytest.raises(ValueError,match='NOT_INTEGRATED'):o.handoff(r,b,q)


@pytest.mark.parametrize('where,value', [('claims',['other']),('unit','other'),('phase','other'),('outcome','Weaker new goal')])
def test_scope_cannot_be_changed_at_queue(case,where,value):
    r,b,c,v,q=phase_case(case);q['phase_scope'][where]=value
    with pytest.raises(ValueError,match='SCOPE_MISMATCH'):o.phase_handoff(r,b,q)


def test_motion_pass_cannot_be_smuggled_into_phase_queue(case):
    r,b,c,v,q=phase_case(case);v['contract_checks397'][0]['cells'][0]['status']='PASS';q['outcome_review463']=write(r,'review.json',v)
    with pytest.raises(ValueError,match='UNJUDGED_OR_BLOCKED'):o.phase_handoff(r,b,q)


@pytest.mark.parametrize('key,value',[('mismatch_status','blocking'),('candidate_frame',333),('candidate_sample',None)])
def test_pending_av_still_validates_pair_and_blocker(case,key,value):
    r,b,c,v,q=phase_case(case);v['contract_checks397'][0]['cells'][0]['comparison463'][key]=value;q['outcome_review463']=write(r,'review.json',v)
    with pytest.raises(ValueError):o.phase_handoff(r,b,q)


def test_missing_comparison_and_temporal_coverage_block(case):
    r,b,c,v,q=phase_case(case);v['contract_checks397'][0]['cells'][0].pop('comparison463');q['outcome_review463']=write(r,'review.json',v)
    with pytest.raises(ValueError):o.phase_handoff(r,b,q)
    r,b,c,v,q=phase_case(case);v['frames']=[];q['outcome_review463']=write(r,'review.json',v)
    with pytest.raises(ValueError,match='PHASE_COVERAGE'):o.phase_handoff(r,b,q)


def test_known_in_scope_failure_and_false_full_integration_block(case):
    r,b,c,v,q=phase_case(case);q['open_visible_defects']=['Known arm collision']
    with pytest.raises(ValueError):o.phase_handoff(r,b,q)
    r,b,c,v,q=phase_case(case);b['outcome_review463']['level']='integration'
    with pytest.raises(ValueError,match='NOT_PHASE'):o.phase_handoff(r,b,q)


def test_phase_does_not_waive_a_calibrated_measurement_veto(case):
    r,b,c,v,q=phase_case(case)
    m=pk.read_json(r,b['outcome_review463']['manifest']['path']);m['claims'][0]['measurement_vetoes']=['clearance']
    mb=write(r,'measured.json',m);b['outcome_review463']['manifest']=mb
    b['production_contract397']['criteria'].append(dict(id='clearance',kind='measurement',cells=['distance']))
    v['manifest']=mb;v['contract_checks397'][0]['cells'][0]['comparison463']['manifest']=mb
    v['contract_checks397'].append(dict(id='clearance',status='FAIL',cells=[]))
    q['outcome_review463']=write(r,'review.json',v)
    with pytest.raises(ValueError,match='MEASUREMENT_VETO'):o.phase_handoff(r,b,q)
