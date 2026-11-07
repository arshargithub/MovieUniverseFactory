"""Actual Controller handoff escape regression; no perceptual qualification."""
import json
import pytest
from movie_factory.production_workflow import Controller
from movie_factory import production_knowledge as p,reference_staging527 as s

def test_actual_controller_rejects_routine_acceptance_as_material(tmp_path,monkeypatch):
 c=Controller(tmp_path,'.runtime/factory-entry.sqlite3');auth=tmp_path/'authority.md';auth.write_text('Synthetic explicit policy authority for software test only.');b=dict(path=auth.name,sha256=p.file_hash(auth));s.adopt(c,b,'policy');assert s.policy(tmp_path)['authority']==b
 state=dict(task='T',cycle=1,stage='EXECUTING',fingerprint='0'*64,planning_artifacts={})
 monkeypatch.setattr(c,'state',lambda task:state);monkeypatch.setattr(c,'governance_status',lambda task:dict(remaining=0,blocked_features=[],retirement=[]))
 q=tmp_path/'proposal.json';q.write_text(json.dumps(dict(owner='director',consequence='Accept or reject candidate',alternatives=['accept','reject'],recommendation='accept')))
 with pytest.raises(ValueError,match='CANDIDATE_ACCEPTANCE_REQUIRES_REVIEW'):c.handoff438('T','material_decision',dict(proposal=dict(path=q.name,sha256=p.file_hash(q))),'bad-handoff')

def test_registration_cannot_disappear_between_stages():
 before=dict(reference_staging527=dict(references=[dict(id='R')],body_frame=dict(support='seat')))
 with pytest.raises(ValueError,match='REGISTRATION_LOST'):s.derivation(before,{})
 value=dict(reference_staging527=before['reference_staging527']|dict(targets=[dict(id='pose')]))
 s.derivation(before,value)
 with pytest.raises(ValueError,match='STRATEGY_REGISTRATION_LOST'):s.strategy(value,dict(brief={}))
