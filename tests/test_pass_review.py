import sqlite3
import pytest
from movie_factory import pass_review as review, output_review485 as frozen


def test_adopted_work_package_cannot_use_builder_alone(tmp_path):
    con=sqlite3.connect(':memory:')
    frozen.install(con)
    frozen.append(con,'adoption','pass_review_policy',{'version':1})
    with pytest.raises(ValueError,match='INDEPENDENT_CRITIC_REQUIRED'):
        review.validate(tmp_path,con,{}, {'internal_review528':{},'status':'AWAITING_DIRECTOR_WORK_PACKAGE'})

@pytest.mark.parametrize('status',['FAIL','NOT_RUN'])
def test_negative_and_unobservable_stay_internal(status):
    with pytest.raises(ValueError,match='CRITIC_OPEN'):
        review.findings({'cells':[{'id':'body','status':status,'observation':'Foot is occluded.'}]})

def test_outcome_outside_named_checks_still_blocks():
    result={'cells':[{'id':'step','status':'PASS','observation':'Boot plants.'}],
            'outcome_review517':{'status':'FAIL','unlisted_findings':[{'severity':'blocking'}]}}
    with pytest.raises(ValueError,match='WIDER_FINDING'):
        review.findings(result)


def test_current_independent_observation_and_same_cut(tmp_path):
    import json
    from movie_factory import production_knowledge as pk
    con=sqlite3.connect(':memory:')
    frozen.install(con)

    def save(name,value):
        p=tmp_path/name
        p.write_text(json.dumps(value))
        return dict(path=name,sha256=pk.file_hash(p))

    clip=save('media.json','first cut')
    other=save('other.json','changed cut')
    original=dict(artifacts=dict(intended=clip))
    ctr=dict(criteria=[dict(id='clear',kind='judgment',human_av=False,cells=['foot'])])
    state=dict(task='crowd',cycle=3,brief=dict(production_contract397=ctr))
    result=dict(cells=[dict(id='clear:foot',status='PASS',observation='The left sole plants before the hip crosses it.',
                            projection_limits='The right toe is partly obscured.',mismatches=[])])
    runtime=dict(new_context=True,thread_id='separate-critic')
    answer=save('critic.json',dict(runtime=runtime,result=result))
    builder=save('builder.json',dict(task='crowd',cycle=3,candidate=original,
                 pass_observations=[dict(criterion='clear',cell='foot',status='PASS',observation='Heel contact at 391.')]))
    packet=dict(purpose='production',task='crowd',cycle=3,contract=pk.digest(ctr),builder='builder',candidate=original)
    for kind,data in [('pass_review_policy',{'version':1}),('request',dict(request='r',packet=packet)),
                      ('call_closed',dict(call='c',status='RETURNED',response=answer)),
                      ('observations',dict(request='r',result=result,call='c',runtime=runtime))]:
        frozen.append(con,kind,kind,data)
    queue=dict(candidate=original,pass_internal_review=builder,independent_critic_request='r')
    proof=review.validate(tmp_path,con,state,queue)
    assert proof['internal']==['Heel contact at 391.']
    assert proof['independent'][0]['criterion']=='clear:foot'
    for verdict in (None, 'HOLD', 'UNKNOWN', 'FAIL', 'NOT_RUN'):
        missing=save('unresolved.json',dict(task='crowd',cycle=3,candidate=original,
                     pass_observations=[dict(criterion='clear',cell='foot',status=verdict,observation='Contact uncertain.')]))
        with pytest.raises(ValueError,match='INTERNAL_OPEN'):
            review.validate(tmp_path,con,state,dict(queue,pass_internal_review=missing))
    with pytest.raises(ValueError,match='WRONG_CUT'):
        review.validate(tmp_path,con,state,dict(queue,candidate=dict(artifacts=dict(intended=other))))
    with pytest.raises(ValueError,match='STALE_CRITIC'):
        review.validate(tmp_path,con,dict(state,cycle=4),queue)
    with pytest.raises(ValueError,match='INTERNAL_REQUIRED'):
        review.validate(tmp_path,con,state,dict(queue,pass_internal_review=None))


def test_stopped_artistic_pass_requires_both_results(tmp_path):
    con=sqlite3.connect(':memory:')
    frozen.install(con)
    frozen.append(con,'adopt','pass_review_policy',{'version':1})
    state={'brief':{'production_contract397':{'criteria':[{'kind':'judgment'}]}}}
    with pytest.raises(ValueError, match='TWO_RESULTS_REQUIRED'):
        review.other_handoff(tmp_path,con,state,'method_stop',{})
    operational=review.other_handoff(tmp_path,con,{},'completed',{})
    assert 'applicable' in operational['independent']


def test_stopped_handoff_keeps_real_builder_and_current_critic_disagreement(tmp_path):
    import json
    from movie_factory import production_knowledge as pk
    con = sqlite3.connect(':memory:')
    frozen.install(con)

    def bind(name, value):
        path = tmp_path / name
        path.write_text(json.dumps(value))
        return {'path': name, 'sha256': pk.file_hash(path)}

    contract = {'criteria': [{'kind': 'judgment', 'id': 'step', 'cells': ['body']}]}
    state = {'task': 'crowd', 'cycle': 89, 'brief': {'production_contract397': contract}}
    candidate = {'artifacts': {'clip': bind('clip', 'numbered frames')}}
    result = {'cells': [{'id': 'step:body', 'status': 'FAIL', 'observation': 'Only the foot reaches.'}]}
    runtime = {'new_context': True, 'thread_id': 'critic-thread'}
    response = bind('critic', {'runtime': runtime, 'result': result})
    packet = dict(task='crowd', cycle=89, purpose='production', builder='build-thread',
                  contract=pk.digest(contract), candidate=candidate)
    for kind, value in [
        ('pass_review_policy', {'version': 1}), ('request', {'request': 'review', 'packet': packet}),
        ('call_closed', dict(call='independent', response=response, status='RETURNED')),
        ('observations', dict(request='review', call='independent', result=result, runtime=runtime))]:
        frozen.append(con, kind, kind, value)
    builder = bind('builder', dict(task='crowd', cycle=89, candidate=candidate,
                   checks=[dict(criterion='step:body', status='PASS', observation='The receiving leg plants.')]))
    report = dict(task='crowd', cycle=89, independent_critic_request='review', candidate=candidate,
                  internal=dict(status='PASS', observation='The receiving leg plants.', report=builder),
                  independent=dict(status='FAIL', observation='Only the foot reaches.', scope='Opening',
                                   response=response, verdicts={'step:body': 'FAIL'}))

    def submit(entry, task_state=state):
        return review.other_handoff(tmp_path, con, task_state, 'method_stop',
                                    {'pass_review_summary': bind('summary', entry)})

    assert submit(report)['production_ready'] is False
    with pytest.raises(ValueError, match='STALE_CRITIC'):
        submit(dict(report, cycle=90, internal=dict(status='PARTIAL', observation='Still unresolved.')),
               dict(state, cycle=90))
    with pytest.raises(ValueError, match='STOPPED_CRITIC_STATUS'):
        submit(dict(report, independent=dict(report['independent'], status='PASS')))
    with pytest.raises(ValueError, match='STOPPED_CRITIC_VERDICTS'):
        submit(dict(report, independent=dict(report['independent'], verdicts={'step:body': 'PASS'})))
    with pytest.raises(ValueError, match='WRONG_CUT'):
        submit(dict(report, candidate={'artifacts': {'clip': bind('new', 'another cut')}},
                    internal=dict(status='PARTIAL', observation='Open differences.')))
