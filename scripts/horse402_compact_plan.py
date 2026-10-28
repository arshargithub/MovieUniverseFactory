"""Explicit semantic source-first plan reduction; original evidence remains intact."""
import json,copy
from pathlib import Path
from movie_factory import production_knowledge as pk,expert_planning as ep
r=Path(__file__).resolve().parents[1];o=r/'results/horse402';b=json.loads((o/'revised-brief.json').read_text())
for rid,m in b['expert_plan']['realizations'].items():
 q=next(x for x in b['requirements'] if x['id']==rid)
 m.update(derivation=q['criterion'],method='Fixed-source import; matched neutral clay views before retargeting.',early_proof='Front/side/oblique source anatomy and native ownership.',failure_condition='Bad anatomy or ownership blocks continuation.',reopen_when='New source, pose, contact or finishing condition.',interfaces=['source/rig','forequarter/neck/limbs'])
 m.pop('reopening_trigger',None)
for ref in b['references']:
 b['reference_plan'][ref['id']]['application']=('Physical form only; no source identity or lighting copying.' if ref['id'] not in {'reference_rear','accepted_film'} else 'Faithful action authority, later fullspeed review.' if ref['id']=='reference_rear' else 'Same-film quality floor; clay is not final finish.')
for beat in b['expert_plan']['beats']:
 beat['framing']='Neutral front/side/oblique with whole-horse context.'
 for lens,row in beat['lenses'].items():
  row['why']={'story_performance':'Plausible powerful horse silhouette.', 'camera_editorial':'Reveal chest and both limb roots.', 'animation_physics':'Preserve accepted action for later retarget.', 'anatomy_contact':'Supported connected source form.', 'effects_environment':'Deferred in source qualification.', 'sound_music':'Deferred in source qualification.', 'production_reuse':'Reject unsuitable source before integration.'}[lens]
x=b['expert_plan']['challenge'];x.update(cross_discipline_conflicts='Neutral form does not qualify rearing deformation or rider contact.',omission_probe='Check wholehorse and both limb roots; no flattering occlusion.',scope_tradeoff='Defer coat, contact and continuous AV until source form passes.')
u=b['work_unit'];keep={'flat113','web128'};u['negative_controls']=[x for x in u['negative_controls'] if x['id'] in keep];u['calibration']={k:v for k,v in u['calibration'].items() if k in keep}
for x in u['negative_controls']:x['failure']='Flat bib or triangular limb-root web is rejected.'
for x in u['calibration'].values():x['observation']='Recorded actual rejected form; not a positive anatomy target.'
for x in u['positive_criteria']:x.update(comparison='Physical379references, source native and rejected flat/web controls.',failure='Unsupported/flat/webbed source form fails.')
u['causal_experiment']['failed_alternatives']=['Inherited sculpt/weight/graft campaigns failed; full retained audit.']
b['expert_plan']['challenge']['plan_digest']=ep.plan_digest(b)
(o/'brief-compact.json').write_text(json.dumps(b,indent=2)+'\n')
# Offline control includes the actual previously submitted Grounding/Derivation.
p=json.loads((o/'challenge-overflow-control.json').read_text());p['planning_inputs']['STRATEGIZING']['brief']=b
# Model the new derivation, not stale inherited descriptions.
d=p['planning_inputs']['DERIVING'];d.update(requirements=b['requirements'],beats=b['expert_plan']['beats'],derivations={k:{f:m[f] for f in ['beats','lenses','derivation','origin','priority','reference_ids']} for k,m in b['expert_plan']['realizations'].items()})
from movie_factory import production_contracts as pc
q=pc.compact_packet(p,p['governance397'],source_transport402=True);e=pc.expand_packet402(q)
assert e['planning_inputs']['STRATEGIZING']['brief']==b
(o/'offline-compact-control.json').write_text(json.dumps(dict(passed=True,scope='Actual historical context plus proposed compact source plan at CHALLENGING; exact brief roundtrip, no runtime/native authority.',expanded_bytes=len(json.dumps(p)),compact_bytes=len(json.dumps({k:v for k,v in q.items() if k not in {'source_context','grounding_knowledge'}}))))+'\n')
print('Compact CHALLENGING roundtrip passed')
