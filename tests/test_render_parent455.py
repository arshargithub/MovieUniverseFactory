"""Mock-only same-task canonical source reuse; no native launch/alt execution DB."""
import copy,json,sqlite3
from contextlib import contextmanager
from types import SimpleNamespace
import pytest
from movie_factory.native_admission import Bridge
from movie_factory import production_governance as gov
from test_production_workflow import setup as controller_setup

def setup(monkeypatch):
 parent=dict(path='known/scene.blend',sha256='a'*64);conditions=dict(proof_kind='pose_form',native=parent);proof=dict(task='original',valid=True,conditions=conditions,evidence=dict(native=parent));item=dict(id='canonical:0',kind='pose_form',artifact=parent,consumer_steps=['render'],conditions=conditions);state=dict(task='original',cycle=382,brief=dict(production_contract397=dict(input_proofs=[item])));source=dict(id='old-source',artifacts=dict(native=parent));con=sqlite3.connect(':memory:');con.execute('CREATE TABLE native_runs (task TEXT,cycle INTEGER,record TEXT)');con.execute('INSERT INTO native_runs VALUES (?,?,?)',('original',381,json.dumps(source)));con.commit()
 def connect():return con
 b=object.__new__(Bridge);b.c=SimpleNamespace(connect=connect);seen=[];monkeypatch.setattr(b,'qualified',lambda r:seen.append(r));monkeypatch.setattr(gov,'snapshot',lambda c:dict(proofs={'canonical:0':proof}));return b,state,parent,proof,con,seen

def test_only_valid_same_task_pose_and_reviewed_native(monkeypatch):
 b,s,parent,p,con,seen=setup(monkeypatch);assert b.reviewed_pose_input455(s,'render',parent);assert seen==[dict(id='old-source',artifacts=dict(native=parent))]

@pytest.mark.parametrize('bad',['invalid','proof_task','kind','conditions','native','evidence','consumer','input_artifact','duplicate','other_task','future_source','unreviewed'])
def test_rejects_unqualified_or_wrong_source(monkeypatch,bad):
 b,s,parent,p,con,seen=setup(monkeypatch);i=s['brief']['production_contract397']['input_proofs'][0]
 if bad=='invalid':p['valid']=False
 elif bad=='proof_task':p['task']='other'
 elif bad=='kind':i['kind']='target_form'
 elif bad=='conditions':i['conditions']=dict(i['conditions'],wrong=True)
 elif bad=='native':p['conditions']['native']=dict(parent,sha256='b'*64)
 elif bad=='evidence':p['evidence']={}
 elif bad=='consumer':i['consumer_steps']=[]
 elif bad=='input_artifact':i['artifact']=dict(parent,sha256='c'*64)
 elif bad=='duplicate':s['brief']['production_contract397']['input_proofs'].append(copy.deepcopy(i))
 elif bad=='other_task':con.execute("UPDATE native_runs SET task='other'");con.commit()
 elif bad=='future_source':con.execute('UPDATE native_runs SET cycle=383');con.commit()
 elif bad=='unreviewed':
  def fail(r):raise ValueError('SOURCE_REVIEW_NOT_PASS')
  monkeypatch.setattr(b,'qualified',fail)
  with pytest.raises(ValueError,match='SOURCE_REVIEW_NOT_PASS'):b.reviewed_pose_input455(s,'render',parent)
  return
 assert not b.reviewed_pose_input455(s,'render',parent);assert not seen

def test_renderer_uses_the_admitted_source_on_return(controller_setup,monkeypatch):
 # Complete mocked worker roundtrip: no Blender launch. The resolved source
 # must survive both admission and final snapshot/dependency validation.
 from test_native_handler333 import prepare,run
 from test_task_router332 import step_review
 from movie_factory import native_admission as na
 root,c,b,calls=prepare(controller_setup,monkeypatch)
 saved=run(root,b);step_review(b,saved)
 rendered=run(root,b,'build',saved['artifacts']['native'])
 assert rendered['status']=='RETURNED'
 import inspect
 source=inspect.getsource(na.Bridge.dispatch)
 assert 'source_run=render_source_run' in source
 assert "source_run = next(previous[d]" not in source
