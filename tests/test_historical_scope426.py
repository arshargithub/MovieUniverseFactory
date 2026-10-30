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
