"""Synthetic bookkeeping qualification; cannot award art or recover native work."""
import copy,json
import pytest
from movie_factory import production_knowledge as p,production_workflow as w,retrospective as r
from test_production_workflow import setup,start,bind

@pytest.mark.parametrize('bad',[None,'current','native','outcome','no_admission','candidate','no_trial'])
def test_only_unlaunched_admitted_historical_plan_gets_not_tested(setup,monkeypatch,bad):
 root,c,_,_=setup;start(setup)
 with c.connect() as con:s=c._state(con,'t')
 old=copy.deepcopy(s['brief'])
 if bad=='no_admission':old['intent']='A plan never admitted'
 digest=p.digest(old);(root/'old.json').write_text(json.dumps(old));prior=copy.deepcopy(s);prior.update(cycle=0,stage='EXECUTING',brief=old)
 if bad=='candidate':prior['candidate']={'never':'eligible'}
 with c.transaction() as con:
  if bad=='candidate':con.execute('INSERT INTO events(seq,task,event_id,request_hash,utc,action,state,state_hash) VALUES(?,?,?,?,?,?,?,?)',(-1,'t','earlier','0','2020-01-01','synthetic',json.dumps(prior),p.digest(prior)))
  con.execute('CREATE TABLE IF NOT EXISTS native_runs(id TEXT PRIMARY KEY,task TEXT,cycle INTEGER,record TEXT)')
  if bad=='native':con.execute('INSERT INTO native_runs VALUES(?,?,?,?)',('x','t',0,'{}'))
 c.replan('t','GROUNDING','Next synthetic planning cycle','replan')
 value=dict(interventions={} if bad=='no_trial' else {'trial':dict(key='grip',plan=digest,effect_required=True)})
 monkeypatch.setattr(r,'fresh',lambda *a:value);monkeypatch.setattr(r,'events',lambda *a:[dict(kind='outcome',data=dict(plan=digest))] if bad=='outcome' else [])
 captured=[];monkeypatch.setattr(r,'outcome',lambda con,state,ident,data:captured.append((state,data)))
 before=c.state('t')
 if bad:
  with pytest.raises(w.Blocked):c.note_undispatched_historical_plan506('t',bind(root,'old.json'),before['cycle'] if bad=='current' else 0,{'proof':bind(root,'evidence.jpg')},'repair')
  assert not captured
 else:
  after=c.note_undispatched_historical_plan506('t',bind(root,'old.json'),0,{'proof':bind(root,'evidence.jpg')},'repair')
  assert after==before and c.state('t')==before
  state,data=captured[0];assert p.digest(state['brief'])==digest
  assert data['role']=='technical' and all(x['status']=='NOT_TESTED' for x in data['observations'])
