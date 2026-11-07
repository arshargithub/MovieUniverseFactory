"""Authored contract regressions, not perception/independent reviewer tests."""
import copy,json
from pathlib import Path
import pytest
from movie_factory import reference_staging527 as s,production_knowledge as p

def brief():
 return dict(references=[dict(id='R',role='faithful_motion')],production_contract397=dict(criteria=[dict(id='pose',cells=['carry','plant'])]),reference_staging527=dict(version=1,references=[dict(id='R',mirrored_for_analysis=True,physical_hands='Keep native spear/rein hands.',camera_comparison='Match body angle and use revealing view.',body_scale='Shoulder to belt.',projection_limits='2D does not establish3Dangle.',role_limits='Motion only.',phase_frames=dict(carry=[438,444],plant=[462]))],body_frame={k:'Synthetic declared frame, not a visual finding.' for k in ['support','torso_shoulders','gesture_plane','attention_target','camera_vs_attention','contacts','frozen_domains']},targets=[dict(id=k,criterion='pose',cell=k,reference='R',positive_target=v,veto='Visible mismatch fails.',observation_method='Paired frames.',uncertainty='Projection disclosed.') for k,v in [('carry','Steep raised forearm beside chest.'),('plant','Near-extended arm beside hip.')]],progress_axes=dict(carry='Actual raised pose comparison.',plant='Actual near-extension comparison.',contact_integrity='Separate seam/contact result.'),staging=dict(stage='establish',first_proof='Mounted frame before arm.',next_dependency='Correct only after paired checkpoint.')))

def test_positive_contract_and_legacy():
 assert s.contract(None,brief(),required=True)
 assert s.contract(None,{},required=False) is None
 with pytest.raises(ValueError,match='REGISTRATION_REQUIRED'):s.contract(None,brief()|{'reference_staging527':None},required=True)

@pytest.mark.parametrize('mutate,message',[
 (lambda x:x['references'][0].pop('physical_hands'),'REFERENCE_PHYSICAL_HANDS'),
 (lambda x:x['body_frame'].pop('camera_vs_attention'),'BODY_CAMERA_VS_ATTENTION'),
 (lambda x:x['targets'][1].update(positive_target=x['targets'][0]['positive_target']),'GENERIC_PHASE_TARGET'),
 (lambda x:x['progress_axes'].pop('plant'),'PROGRESS_AXES'),
 (lambda x:x['staging'].update(stage='correction'),'CHECKPOINT_REQUIRED'),
])
def test_missing_and_weakened_contracts_fail(mutate,message):
 b=brief();mutate(b['reference_staging527'])
 with pytest.raises(ValueError,match=message):s.contract(None,b,required=True)

def test_material_acceptance_escape_is_blocked(monkeypatch):
 monkeypatch.setattr(s,'policy',lambda *args:dict(version=1))
 # Same owner/options shell as588does not establish a material choice.
 bad=dict(owner='director',consequence='Accept initial drop?',alternatives=['accept','reject'])
 with pytest.raises(ValueError,match='CANDIDATE_ACCEPTANCE'):s.handoff(None,None,{},'material_decision',[bad])
 good=bad|dict(handoff527=dict(purpose='resource_authority',candidate_ready=False,specific_decision='Finite extension or stop; visible failures retained.'))
 s.handoff(None,None,{},'material_decision',[good])
 good['handoff527']['purpose']='creative_tradeoff'
 with pytest.raises(ValueError,match='EXPLICIT_TRADEOFF'):s.handoff(None,None,{},'material_decision',[good])


def test_known_rejected_pair_cannot_pass_by_contact_only():
 # Director525label, not a new inferred independent visual classification.
 registration=brief()['reference_staging527']
 with pytest.raises(ValueError,match='COMPARISON_COVERAGE'):s.comparisons(None,registration,[])
 rows=[dict(id=k,status='FAIL' if k=='plant' else 'PASS') for k in ['carry','plant']]
 with pytest.raises(ValueError):s.comparisons(None,registration,rows)


def test_comparison_evidence_and_checkpoint_bound(tmp_path):
 def bind(name):
  q=tmp_path/name;q.write_text('synthetic image bytes; no perception claim');return dict(path=name,sha256=p.file_hash(q))
 image=bind('image.png');registration=brief()['reference_staging527'];rows=[dict(id=k,status='PASS',reference_observation='Synthetic',candidate_observation='Synthetic',largest_mismatch='Synthetic none',projection_limits='Synthetic fixture',reference_images=[image],intended_images=[image],revealing_images=[image]) for k in ['carry','plant']]
 data=dict(status='METHOD_CHECKPOINT_PASS',artistic_acceptance=False,registration_digest=p.digest({k:v for k,v in registration.items() if k!='staging'}),comparisons=rows,blast_radius='Synthetic frozen check',open_visible_defects=[])
 q=tmp_path/'checkpoint.json';q.write_text(json.dumps(data));binding=dict(path=q.name,sha256=p.file_hash(q));assert s.checkpoint(tmp_path,registration,binding)
 registration['body_frame']['support']='changed'
 with pytest.raises(ValueError,match='DRIFT'):s.checkpoint(tmp_path,registration,binding)
