import copy
import json
import sqlite3
from pathlib import Path
import pytest
from movie_factory import failure_recovery438 as f, production_governance as g, production_knowledge as pk
from movie_factory.adapters.blender import nihang_spear436 as spear


def put(root,name,value):
    p=root/name;p.write_text(json.dumps(value));return dict(path=name,sha256=pk.file_hash(p))


@pytest.fixture
def configured(tmp_path):
    root=tmp_path
    for name in ['authority.md','handler.py','writer.py']:(root/name).write_text('synthetic test')
    bind=lambda n:dict(path=n,sha256=pk.file_hash(root/n))
    guard=dict(id='SPEAR436_PRESERVATION',definition=spear.GUARD_DEFINITION,
               handler=bind('handler.py'),writer=bind('writer.py'))
    proof=dict(status='PASS',guard=guard['id'],definition=guard['definition'],
               handler=guard['handler'],writer=guard['writer'],checks={'actual_failure_receipt':True})
    guard['qualification']=put(root,'qualification.json',proof)
    b=dict(intent='natural grasp',protected=['accepted horse'],references=['actual reference'],
           work_unit=dict(allowed_domains=['left grasp'],frozen_domains=['horse','thresholds']),
           production_contract397=dict(criteria=['same target']))
    policy=dict(version=1,scope_digest=f.scope_digest(b),authority=bind('authority.md'),
                purpose='diagnostic',guards=[guard])
    b['production_contract397']['failure_policy438']=policy
    origin=put(root,'origin.json',copy.deepcopy(b))
    evidence=put(root,'failure.json',{'actual':'failed evidence'})
    run=dict(id='original350',task='task',cycle=350,status='FAILED')
    action=dict(origin='original350',purpose='diagnostic',scope_digest=policy['scope_digest'],
                question='which frame/bone failed',evidence=evidence,origin_brief=origin)
    state=dict(task='task',cycle=351,brief=b)
    return root,state,run,action


def test_guard_writes_actual_worst_matrix_before_rejection(tmp_path):
    expected=[[float(i==j) for j in range(4)] for i in range(4)]
    actual=copy.deepcopy(expected);actual[0][3]=.02
    row=f.matrix_error(actual,expected,339,'forearm.L');row.update(threshold=1e-5,space='native matrix')
    v=f.write_guard(tmp_path,{'run':'test'},'preservation','post_bake',{'pose':row})
    assert v['failed']==['pose'] and v['metrics']['pose']['frame']==339
    assert v['metrics']['pose']['entity']=='forearm.L' and v['metrics']['pose']['cell']==[0,3]
    assert (tmp_path/'failure-receipt438.json').is_file() and not v['artifact_qualified']
    assert v['classification']=='UNKNOWN'


def test_write_failure_is_explicit_and_cannot_be_a_receipt(tmp_path,monkeypatch,capsys):
    def broken(*a):raise OSError('synthetic full disk')
    monkeypatch.setattr(f,'atomic_json',broken)
    row=dict(value=1,threshold=0,frame=1,entity='horse',expected='hash1',actual='hash2',space='signature')
    with pytest.raises(f.RecoveryError,match='WRITE_FAILED'):f.write_guard(tmp_path,{},'horse','bake',{'horse':row})
    assert 'diagnostic_write_failed' in capsys.readouterr().err
    assert not (tmp_path/'failure-receipt438.json').exists()


def test_nonfinite_or_missing_metrics_do_not_qualify(tmp_path):
    row=dict(value=float('nan'),threshold=0,frame=1,entity='horse',expected=0,actual=1,space='signature')
    with pytest.raises(f.RecoveryError):f.write_guard(tmp_path,{},'horse','bake',{'horse':row})


def test_historical350_missing_telemetry_is_unknown(configured):
    root,state,run,action=configured
    assert f.classify(root,run,None)['classification']=='UNKNOWN'


def test_permitted_diagnostic_and_duplicate_replay(configured):
    root,state,run,action=configured
    approved=f.admit_action(root,state,run,action,[])
    assert approved['run_cycle']==351
    with pytest.raises(f.RecoveryError,match='ALREADY_USED'):f.admit_action(root,state,run,action,[approved])


def test_unknown_does_not_authorize_implementation_repair(configured):
    root,state,run,action=configured
    action['purpose']=state['brief']['production_contract397']['failure_policy438']['purpose']='implementation_repair'
    with pytest.raises(f.RecoveryError,match='UNKNOWN_DIAGNOSIS'):f.admit_action(root,state,run,action,[])


def test_source_bound_implementation_finding_permits_only_same_target(configured):
    root,state,run,action=configured
    action['purpose']=state['brief']['production_contract397']['failure_policy438']['purpose']='implementation_repair'
    diagnosis=put(root,'diagnosis.json',dict(classification='IMPLEMENTATION_FAULT',origin=run['id'],
        scope_digest=action['scope_digest'],target_unchanged=True,thresholds_unchanged=True,evidence={'actual':action['evidence']}))
    assert f.admit_action(root,state,run,action,[],diagnosis=diagnosis)
    state['brief']['production_contract397']['criteria']=['different accepted target']
    with pytest.raises(f.RecoveryError,match='TARGET_CHANGED'):f.admit_action(root,state,run,action,[],diagnosis=diagnosis)


@pytest.mark.parametrize('fault',['origin_target','handler','threshold','source_run','same_cycle','fake_proof'])
def test_evidence_scope_and_handler_rejection(configured,fault):
    root,state,run,action=configured;p=state['brief']['production_contract397']['failure_policy438']
    if fault=='origin_target':
        old=json.loads((root/'origin.json').read_text());old['intent']='different target';action['origin_brief']=put(root,'different.json',old)
    if fault=='handler':(root/'handler.py').write_text('changed')
    if fault=='threshold':p['guards'][0]['definition']={'pose':.1}
    if fault=='source_run':run['task']='other task'
    if fault=='same_cycle':state['cycle']=350
    if fault=='fake_proof':(root/'qualification.json').write_text('{}')
    with pytest.raises((f.RecoveryError,KeyError)):f.admit_action(root,state,run,action,[])


def test_handoff_blocks_known_internal_work_and_false_exhaustion():
    p=dict(remaining=5,blocked_features=[],retirement=[])
    with pytest.raises(f.RecoveryError,match='INTERNAL_WORK'):f.handoff('material_decision',p,evidence={'x':1},internal_actions=['diagnose'])
    with pytest.raises(f.RecoveryError,match='ALLOWANCE_REMAINS'):f.handoff('authority_exhausted',p,evidence={'x':1})
    p['remaining']=0;v=f.handoff('authority_exhausted',p,evidence={'x':1})
    assert v['raw_chat_intercepted'] is False and v['manual_semantic_review_required'] is True


def test_scope_projection_preserves_every_charge_and_proof(tmp_path):
    con=sqlite3.connect(':memory:');g.install(con);con.execute('CREATE TABLE heavy_job(id TEXT)')
    a=put(tmp_path,'authority.json',{'human':'approved exact fixture scope'})
    for id,kind,parent in [('r','release',None),('m','milestone','r'),('c','capability','m'),('f','family','c')]:
        g.define_node(tmp_path,con,id,dict(id=id,kind=kind,parent=parent,limit=100,purpose='fixture',authority=a))
    st=dict(task='t',cycle=0,max_corrections=100,mode='offline',stage='EXECUTING')
    g.migrate(tmp_path,con,st,'migrate',dict(task='t',state_digest=pk.digest(st),authority=a,baseline_slots=0,original_limit=100,
        features=['old'],historical_age={'old':50},history_evidence={'source':a},unknowns=['old scope'],profile=g.DEFAULTS,node='f',remaining_allocation=100))
    # Synthetic immutable reservations: do not dispatch construction past the old age stop.
    for n in range(20):
        g.append(con,'cycle'+str(n),'cycle',dict(id='t:'+str(n),task='t',node='f',cycle=n,features=['old']))
        g.finish_cycle(con,dict(st,cycle=n),'FAIL','end'+str(n))
    before=g.snapshot(con);assignment=dict(task='t',governance_digest=pk.digest(before),old_features=['old'],features=['hand'],
        historical_floor={'hand':0},cycle_features={k:['hand'] if v['cycle']>=10 else [] for k,v in before['cycles'].items()},
        cycle_evidence={k:dict(reason='synthetic known scope partition',binding=a) for k in before['cycles']},unknowns=['prior unmeasured history'],
        protected_domains=['old horse'],scope_reason='Independently reviewable hand unit',conservation=dict(original_limit=100,remaining_allocation=100,
        cycles_digest=pk.digest(before['cycles']),proofs_digest=pk.digest(before['proofs']),retirements_digest=pk.digest(before['retirements'])))
    auth=put(tmp_path,'scope.json',dict(decision='approve_feature_scope_reconciliation',assignment=assignment,human_source=a))
    g.reconcile_feature_scope(tmp_path,con,dict(st,cycle=19),'scope',dict(authority=auth,assignment=assignment))
    after=g.snapshot(con);assert after['cycles']==before['cycles'] and after['proofs']==before['proofs']
    p=g.task_progress(after,'t');assert p['spent']==20 and p['feature_age']=={'hand':10}
    assert g.snapshot(con,full=True)==after
    # A renamed method family cannot erase these ten scoped failures.
    assert len(after['tasks']['t']['scope_history438'])==1
    # Explicit retirement survives a scope projection, so native guards still stop.
    g.append(con,'retired','retire',dict(node='f',reason='actual method stop',authority=a))
    with pytest.raises(ValueError,match='RETIRED'):g.guard(con,dict(st,cycle=20))
    bad=copy.deepcopy(assignment);bad['cycle_features'].pop('t:0')
    current=g.snapshot(con);bad['governance_digest']=pk.digest(current);bad['old_features']=['hand']
    bad_auth=put(tmp_path,'bad-scope.json',dict(decision='approve_feature_scope_reconciliation',assignment=bad,human_source=a))
    with pytest.raises(ValueError,match='COMPLETE_HISTORY'):g.reconcile_feature_scope(tmp_path,con,dict(st,cycle=19),'bad',dict(authority=bad_auth,assignment=bad))


def test_bridge_boundary_requires_real_guard_contract_and_records_once(configured):
    import shutil
    root,state,run,action=configured
    con=sqlite3.connect(':memory:');f.install(con)
    con.execute('CREATE TABLE native_runs(id TEXT PRIMARY KEY,record TEXT)')
    con.execute('INSERT INTO native_runs VALUES(?,?)',(run['id'],json.dumps(run)))
    b=state['brief'];b['production_contract397']['operations']=[{'id':'target'}]
    policy=b['production_contract397']['failure_policy438'];policy['action']=action
    recipe=dict(edits=[dict(kind='mounted_spear436_skinfit')])
    with pytest.raises(f.RecoveryError,match='WRONG_GUARD'):f.native_admission(root,con,state,'target',recipe)
    guard=policy['guards'][0]
    for label,path in [('handler','src/movie_factory/adapters/blender/nihang_spear436.py'),('writer','src/movie_factory/failure_recovery438.py')]:
        p=root/path;p.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(Path(__file__).parents[1]/path,p);guard[label]=dict(path=path,sha256=pk.file_hash(p))
    proof=dict(status='PASS',guard=guard['id'],definition=guard['definition'],handler=guard['handler'],writer=guard['writer'],checks={'injected_failure':True})
    guard['qualification']=put(root,'current-proof.json',proof)
    assert f.native_admission(root,con,state,'target',recipe,record_id='run351')
    assert f.native_admission(root,con,state,'target',recipe,record_id='run351')
    assert con.execute('SELECT COUNT(*) FROM recovery_actions438').fetchone()[0]==1
    with pytest.raises(f.RecoveryError,match='ALREADY_USED'):f.native_admission(root,con,state,'target',recipe,record_id='renamed')
    state['brief']['production_contract397'].pop('failure_policy438')
    with pytest.raises(f.RecoveryError,match='CONTRACT_REQUIRED'):f.native_admission(root,con,state,'target',recipe)


def test_native_context_and_receipt_cannot_change_origin_source(tmp_path):
    out=tmp_path/'run';out.mkdir();source=tmp_path/'source.blend';source.write_bytes(b'synthetic source')
    handler=tmp_path/'handler.py';handler.write_text('# trusted synthetic fixture')
    job=dict(parent_native=str(source),recipe={'frame':333})
    (out/'job.json').write_text(json.dumps(job))
    context=f.native_context(out,handler)
    row=dict(value=.02,threshold=1e-5,frame=339,entity='forearm',expected=0,actual=.02,space='native matrix')
    f.write_guard(out,context,'SPEAR436_PRESERVATION','bake',{'pose':row})
    item=dict(path='run/failure-receipt438.json',sha256=pk.file_hash(out/'failure-receipt438.json'))
    run=dict(id='run',status='FAILED',job_digest=pk.digest(job),parent={'sha256':pk.file_hash(source)})
    assert f.classify(tmp_path,run,item)['classification']=='UNKNOWN'
    run['parent']['sha256']='0'*64
    with pytest.raises(f.RecoveryError,match='SOURCE_PROVENANCE'):f.classify(tmp_path,run,item)


from test_production_workflow import setup


def test_unreserved_revision_binding_refresh_does_not_replay_started_cycle(setup,monkeypatch):
    from test_native_handler333 import prepare
    root,c,bridge,calls=prepare(setup,monkeypatch)
    old=c.state('t');b=copy.deepcopy(old['brief']);a=old['authority']
    c.revise('t',b,a,'Synthetic same-target draft','new-revision')
    with c.connect() as con:before=g.snapshot(con)
    draft=c.state('t');assert draft['cycle']==1 and not draft['planning_artifacts']
    v=c.refresh_unstarted_bindings438('t',b,draft['direction']['context_sources'],a,{'authority':a},'refresh')
    assert v['cycle']==1 and not calls
    with c.connect() as con:assert g.snapshot(con)['cycles']==before['cycles']
    bad=copy.deepcopy(b);bad['intent']='new artistic target'
    with pytest.raises(ValueError,match='TARGET_CHANGED'):c.refresh_unstarted_bindings438('t',bad,draft['direction']['context_sources'],a,{'authority':a},'bad-target')
    c.packet('t')  # Actual planning reservation makes this path unavailable.
    with pytest.raises(ValueError,match='ALREADY_RESERVED'):c.refresh_unstarted_bindings438('t',b,draft['direction']['context_sources'],a,{'authority':a},'not-unstarted')
