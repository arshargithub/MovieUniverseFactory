"""Decisions fixed in advance of enforcement; later outcomes cannot reset a budget."""
import pytest
from movie_factory import progress_checkpoints as cp

def test_counterfactual_horse_and_turban():
    assert cp.outcome(judgeable=False, retained=False)=='technical'
    assert cp.after_window(0,'miss')==(1,'reassess')
    assert cp.after_window(1,'miss')==(2,'retired')
    assert cp.after_window(1,'technical')==(1,'recover')
    assert cp.after_window(1,'retained')==(0,'advance')
    assert cp.outcome(judgeable=True,retained=False)=='miss'

import json
from movie_factory import production_governance as gov, production_workflow as wf
from test_governance397 import ledger, state, fail_cycles
from test_governance397 import bind


def file(root,name,data):
    p=root/name;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data))
    return bind(root,name)


def setup(db,limit=8):
    root,c,a=db
    rule=dict(node='f',feature='chest',defect='horse.frontier',retired=['old'],baseline=a,
          authority=a,ceiling=100,targets={'frame316':['f316'],'frame317':['f317']},protected=['continuity'],
          observations=[{'operation':'verified_display'}],methods={key:dict(limit=limit,recipe={'operation':key}) for key in ['brush','retarget']})
    policy=file(root,cp.REGISTRY,dict(tasks={'t':rule}))
    cp.record(root,c,state(), 'enroll','checkpoint_enroll',dict(policy=policy))
    return root,c,a


def open_window(db,ident='w1',method='brush',limit=2,target='frame316',last=None,cycle=0):
    root,c,_=db
    plan=dict(hypothesis='loading the joint moves the ridge',coverage='frame and both neighbours',
              target=target,protected=['continuity'],falsifier='crease persists in the other angle')
    if last:plan.update(responds_to=last,discriminating_test='measure the opposing contact')
    p=file(root,ident+'.json',plan)
    cp.record(root,c,state(cycle=cycle),ident,'checkpoint_open',dict(method=method,limit=limit,plan=p))


def run(db,i,result='FAIL',window='w1'):
    root,c,_=db;s=state(cycle=i)
    gov.reserve(c,s,root)
    if result is not None:gov.finish_cycle(c,s,result,'finish'+str(i))


def close(db,i,window='w1',proof=None):
    root,c,a=db
    cp.record(root,c,state(cycle=i),'end'+window,'checkpoint_close',dict(window=window,proof=proof,review=a))


def test_budget_and_artistic_evidence_have_different_clocks(ledger):
    root,c,_=ledger
    run(ledger,0,'TECHNICAL_FAILURE');run(ledger,1,None)
    p=gov.task_progress(gov.snapshot(c),'t')
    assert p['spent']==2 and p['remaining']==98 and p['artistic_result_age']['chest']==0
    assert p['unresolved_cycles']==['t:1']
    gov.finish_cycle(c,state(cycle=1),'FAIL','adjudicate')
    assert gov.task_progress(gov.snapshot(c),'t')['artistic_result_age']['chest']==1


def test_deadlines_retire_methods_and_prevent_renewal(ledger):
    root,c,a=setup(ledger)
    open_window(ledger)
    run(ledger,1);run(ledger,2,None)
    with pytest.raises(wf.Blocked,match='UNRESOLVED'):close(ledger,2)
    gov.finish_cycle(c,state(cycle=2),'FAIL','finished')
    with pytest.raises(wf.Blocked,match='REVIEW_DUE'):run(ledger,3)
    close(ledger,2)
    with pytest.raises(wf.Blocked,match='RETRO_REQUIRED'):open_window(ledger,'retry',cycle=2)
    open_window(ledger,'retry',limit=1,last='endw1',cycle=2);run(ledger,3);close(ledger,3,'retry')
    with pytest.raises(wf.Blocked,match='RETIRED_METHOD'):open_window(ledger,'retry2',cycle=3)
    open_window(ledger,'pivot',method='retarget',cycle=3)
    p=gov.task_progress(gov.snapshot(c),'t')
    assert p['spent']==3 and p['checkpoint']['spent_since_investment']==3
    assert gov.snapshot(c,full=True)==gov.snapshot(c)


def test_technical_failure_needs_recovery_but_no_artistic_miss(ledger):
    root,c,a=setup(ledger);open_window(ledger,limit=1)
    run(ledger,1,'TECHNICAL_FAILURE');close(ledger,1)
    p=cp.status(gov.snapshot(c),'t');assert p['methods']['brush']==dict(misses=0,state='recover',last_close='endw1')
    with pytest.raises(wf.Blocked,match='RETRO_REQUIRED'):open_window(ledger,'r',cycle=1)


def test_scoped_proof_and_regression(ledger):
    root,c,a=setup(ledger);open_window(ledger,limit=1);run(ledger,1,'PASS')
    def proof(i,claims):
        gov.append(c,i,'proof',dict(id=i,task='t',cycle=1,feature='chest',conditions={'criteria485':claims},evidence={'native':a}))
    proof('partial',['f316'])
    with pytest.raises(wf.Blocked,match='MISSING_GUARD'):close(ledger,1,proof='partial')
    proof('good',['f316','continuity']);close(ledger,1,proof='good')
    with pytest.raises(wf.Blocked,match='ALREADY_RETAINED'):open_window(ledger,'same',cycle=1)
    gov.append(c,'dropped','invalidate',dict(proof='good'))
    assert cp.status(gov.snapshot(c),'t')['action']=='reassess_regression'


def test_wrong_recipe_and_stopped_legacy_path_cannot_borrow_new_window(ledger):
    root,c,a=ledger;fail_cycles(c,0,20)
    setup(ledger)
    open_window(ledger,cycle=20)
    st=state(cycle=21);st['brief']={'checkpoint569':'w1'}
    f=file(root,'recipe.json',dict(operation='old'))
    with pytest.raises(wf.Blocked,match='WRONG_RECIPE'):
        gov.guard(c,st,root=root,recipe_digest=gov.pk.digest({'operation':'old'}),recipe_binding=f)
    with pytest.raises(wf.Blocked,match='UNBOUND_BRIEF'):gov.guard(c,{**st,'brief':{'checkpoint569':'invented'}},root=root)
    gov.reserve(c,st,root)
    assert gov.snapshot(c)['cycles']['t:21']['checkpoint_window']=='w1'
    gov.append(c,'stopfamily','retire',dict(node='f',reason='outside charter',authority=a))
    with pytest.raises(wf.Blocked,match='RETIRED_FOR_PRODUCTION'):gov.guard(c,st,root=root)


def test_twenty_spent_forces_investment_even_across_methods(ledger):
    root,c,a=setup(ledger,limit=25);open_window(ledger,limit=25)
    for i in range(1,21):run(ledger,i,'TECHNICAL_FAILURE')
    with pytest.raises(wf.Blocked,match='REVIEW_DUE'):run(ledger,21)
    review=file(root,'investment.json',dict(remaining_work='both tips',observed_rate='zero',alternative='retarget',opportunity_cost='next shot delayed'))
    cp.record(root,c,state(cycle=20),'invest','checkpoint_investment',dict(method='brush',decision='pivot',review=review))
    assert cp.status(gov.snapshot(c),'t')['methods']['brush']['state']=='retired'
    assert gov.task_progress(gov.snapshot(c),'t')['spent']==20


def test_unjudged_output_uses_runway_and_method_cannot_renew_past_total(ledger):
    root,c,a=setup(ledger)
    open_window(ledger,limit=1)
    run(ledger,1,'UNKNOWN')
    close(ledger,1)
    assert cp.status(gov.snapshot(c),'t')['methods']['brush']['misses']==1
    with pytest.raises(wf.Blocked,match='RUNWAY'):
        open_window(ledger,'oversized',limit=9,last='endw1',cycle=1)


def test_investment_without_evidence_and_exhausted_methods(ledger):
    root,c,a=setup(ledger)
    for cycle,method in enumerate(('brush','brush','retarget','retarget'),1):
        window=f'w{cycle}'
        open_window(ledger,window,method,limit=1,cycle=cycle-1,last=f'endw{cycle-1}' if cycle%2==0 else None)
        run(ledger,cycle)
        close(ledger,cycle,window)
    p=gov.task_progress(gov.snapshot(c),'t')
    assert p['checkpoint']['action']=='reallocate' and p['decision']=='STOP_AND_REALLOCATE'
    with pytest.raises(wf.Blocked):open_window(ledger,'newname','brush',cycle=4)


def test_method_stop_handoff_cannot_use_stale_broad_stop(ledger):
    root,c,a=ledger
    fail_cycles(c,0,20)
    setup(ledger)
    open_window(ledger,cycle=20)
    p=gov.task_progress(gov.snapshot(c),'t')
    assert p['blocked_features'] and p['decision']=='CONTINUE_WITHIN_AUTHORITY'
    with pytest.raises(wf.Blocked,match='CHECKPOINT_WORK_REMAINS'):
        cp.before_handoff(p,'method_stop')


def test_explicit_parent_topup_preserves_active_window_and_method_limits(ledger):
    root, con, authority = setup(ledger)
    open_window(ledger)
    run(ledger, 1)
    before = cp.eligible(gov.snapshot(con), 't')
    with pytest.raises(wf.Blocked, match='EXTENSION_SCOPE'):
        cp.extend_parent(con, 't', 100, 50, 99, authority, 'wrong')
    cp.extend_parent(con, 't', 100, 50, 100, authority, 'topup')
    after = cp.eligible(gov.snapshot(con), 't')
    assert after['rule']['ceiling'] == 150
    assert after['rule']['methods']['brush']['total_limit'] == 100
    assert after['window'] == before['window']
    assert after['methods'] == before['methods']
    assert after['spent_since_review'] == before['spent_since_review']
    assert gov.snapshot(con, full=True) == gov.snapshot(con)


def test_task_topup_counts_already_planned_but_unused_first_slot(ledger):
    root, con, authority = ledger
    fail_cycles(con, 0, 1)
    task = state(cycle=2, limit=3)
    task.update(stage='BRIEFING', planning_step='GROUNDING', planning_artifacts={},
                allowance_history=[dict(prior_stage='BRIEFING', prior_cycle=2,
                                        prior_max_corrections=2, additional_corrections=1)])
    decision=file(root, 'untouched.json', dict(decision='approve_task_allocation', task='t',
                  old_allocation=100, new_allocation=3, human_source=authority))
    gov.amend_task_allocation(root, con, task, 'untouched-grant',
                              dict(task='t', allocation=3, authority=decision))
    assert gov.task_progress(gov.snapshot(con), 't')['remaining'] == 2


def test_ordered_advance_needs_actual_clearance(ledger,monkeypatch):
    from movie_factory import ordered_units555
    root,con,_=setup(ledger)
    open_window(ledger)
    run(ledger,1,None)
    monkeypatch.setattr(ordered_units555,'registered_package',lambda *args:None)
    with pytest.raises(wf.Blocked,match='ORDERED_SUCCESSOR'):
        cp.record(root,con,state(cycle=1),'advance','checkpoint_advance_unit',dict(window='w1'))
    assert not gov.snapshot(con)['cycles']['t:1']['completed']


def test_advancing_an_ordered_unit_keeps_proofs_and_prior_misses(ledger):
    _,con,_=setup(ledger)
    open_window(ledger)
    snapshot=gov.snapshot(con)
    entry=cp.eligible(snapshot,'t')
    entry['methods']['brush']['misses']=1
    cp.replay(snapshot,'checkpoint_advance_unit',dict(task='t',from_method='brush',id='done',method='scarf',plan={'path':'bound-plan'},receipt={'id':'verified'},next_unit='scarf',configuration=dict(limit=2,recipe={'operation':'scarf'})))
    assert entry['retained']==[] and entry['window'] is None
    assert entry['methods']['brush']==dict(misses=1,state='unit_complete',last_close='done')
    assert 'brush' not in cp.status(snapshot,'t')['available_methods']


@pytest.mark.parametrize('matching_window,stale,allowed', [(True,False,True),(False,False,False),(True,True,False)])
def test_alternative_parent_requires_same_window_and_live_predecessor(ledger,monkeypatch,matching_window,stale,allowed):
    from movie_factory import ordered_units555 as units, output_review485 as eyes
    root,con,authority=setup(ledger)
    open_window(ledger)
    snapshot=gov.snapshot(con)
    entry=cp.eligible(snapshot,'t')
    con.execute('CREATE TABLE native_runs (task TEXT, cycle INTEGER, record TEXT)')
    parent=file(root,'coat.json',{'mesh':'verified coat'})
    handoff=file(root,'handoff.json',{'parent':parent})
    entry['ordered_handoffs']={'former method':dict(next_unit='cotton',receipt='coat-review',plan=handoff)}
    monkeypatch.setattr(gov,'snapshot',lambda db:snapshot)
    monkeypatch.setattr(cp,'admission',lambda *a:None)
    package=('order',{'units':[{'name':'coat'},{'name':'cotton'}]},[{'native':parent,'receipt':'coat-review'}])
    monkeypatch.setattr(units,'registered_package',lambda *a:package)
    monkeypatch.setattr(eyes,'events',lambda db:[{'kind':'ordered555_alternative','data':
        dict(task='t',definition='order',unit='cotton',window='w1' if matching_window else 'old')}])
    monkeypatch.setattr(eyes,'_receipt',lambda *a,**kw:{'visual_verdict':'PASS','stale_by_new_evidence':stale})
    s=state(cycle=2)
    if allowed:
        cp.native_parent(root,con,s,parent,{'operation':'brush'})
    else:
        with pytest.raises(wf.Blocked,match='STALE_UNIT_CLEARANCE|UNREVIEWED_PARENT'):
            cp.native_parent(root,con,s,parent,{'operation':'brush'})
