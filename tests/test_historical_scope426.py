"""Historical meta-note transport: cannot generate an artistic success."""
import copy,json
import pytest
from movie_factory import production_knowledge as pk, retrospective as rt, production_workflow as wf
from test_production_workflow import setup,start,bind

@pytest.mark.parametrize('bad',[None,'current','missing_outcome','wrong_plan','no_trial'])
def test_historical_scope_note_is_evidence_bound_and_only_not_tested(setup,monkeypatch,bad):
 root,c,_,_=setup;start(setup);before=c.state('t');old=copy.deepcopy(before['brief'])
 if bad!='current':old['intent']='Exact older scoped plan'
 (root/'older.json').write_text(json.dumps(old));digest=pk.digest(old)
 trial=dict(key='__requirements__',plan=digest,effect_required=True)
 value=dict(interventions={} if bad=='no_trial' else {'trial':trial})
 event=dict(id='actual',kind='outcome',data=dict(plan='wrong' if bad=='wrong_plan' else digest))
 monkeypatch.setattr(rt,'fresh',lambda *a:value)
 monkeypatch.setattr(rt,'events',lambda *a:[] if bad=='missing_outcome' else [event])
 captured=[];monkeypatch.setattr(rt,'outcome',lambda con,state,ident,data:captured.append((state,data)))
 if bad:
  with pytest.raises(wf.Blocked):c.note_unmeasured_historical_scope('t',bind(root,'older.json'),'actual',{'proof':bind(root,'evidence.jpg')},'note')
  assert not captured
 else:
  after=c.note_unmeasured_historical_scope('t',bind(root,'older.json'),'actual',{'proof':bind(root,'evidence.jpg')},'note')
  assert after==before and c.state('t')==before
  state,data=captured[0];assert pk.digest(state['brief'])==digest
  assert data['role']=='technical' and data['observations'][0]['status']=='NOT_TESTED'
  assert len(data['observations'])==1 and data['observations'][0]['requirement']=='__requirements__'

@pytest.mark.parametrize('bad',[None,'measured','missing_trial','duplicate'])
def test_explicit_historical_effect_keys_never_create_pass_or_replace_measurement(setup,monkeypatch,bad):
 root,c,_,_=setup;start(setup);before=c.state('t');old=copy.deepcopy(before['brief']);old['intent']='Exact prior failed worker plan';(root/'older.json').write_text(json.dumps(old));digest=pk.digest(old);keys=['bridge','director_av'];trials={k:dict(key=k,plan=digest,effect_required=True) for k in keys}
 if bad=='missing_trial':trials.pop('bridge')
 history=[dict(id='actual',kind='outcome',data=dict(plan=digest,observations=[dict(requirement='bridge',status='FAIL')] if bad=='measured' else [dict(requirement='__worker__',status='FAIL')]))];monkeypatch.setattr(rt,'fresh',lambda *a:dict(interventions=trials));monkeypatch.setattr(rt,'events',lambda *a:history);captured=[];monkeypatch.setattr(rt,'outcome',lambda con,state,ident,data:captured.append(data))
 if bad=='duplicate':keys+=['bridge']
 if bad:
  with pytest.raises(wf.Blocked):c.note_unmeasured_historical_scope('t',bind(root,'older.json'),'actual',{'proof':bind(root,'evidence.jpg')},'note',keys=keys)
  assert not captured
 else:
  c.note_unmeasured_historical_scope('t',bind(root,'older.json'),'actual',{'proof':bind(root,'evidence.jpg')},'note',keys=keys)
  assert {o['requirement'] for o in captured[0]['observations']}==set(keys)
  assert all(o['status']=='NOT_TESTED' for o in captured[0]['observations']);assert c.state('t')==before
