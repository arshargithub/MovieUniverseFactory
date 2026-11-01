"""Actual362 multiview source-form proof; explicitly not temporal/actor acceptance."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge,subproof_artifacts
R=Path.cwd();D=R/'results/nihang454-native-resume/support370';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==370
B=Bridge(C);runs=B.runs(s);run=runs['reverse454'];art=subproof_artifacts(s,'reverse454',run,runs);dig=pk.digest(dict(version=run['id'],artifacts=art))
for name,r in runs.items():
 assert r['status']=='RETURNED'
 if name!='reverse454':B.qualified(r)
 assert not pk.read_json(R,r['artifacts']['scripts']['path']).get('known_source_defects')
folder=Path(runs['support454']['artifacts']['native']['path']).parent
g=pk.read_json(R,str(folder/'support454.json'));h=pk.read_json(R,str(folder/'hand433.json'))['right_hand_horse_clearance454']
assert all(x['value']<=x['threshold'] for x in g['guard'].values()) and len(g['frames'])==140
assert all(x['closed_manifold'] and not x['ambiguous_vertices'] and not x['consistent_inside_over_3mm'] for x in h['rows'])
note='Actual370333opposing palm/dorsal/edge, coloured contact and reverse arm/horse context inspected. Four finger pads curl inward from their native MCPorigins; thumb opposes the index with separate pads and a narrow soft-fist cavity. The actual two reins enter lower-finger enclosure and exit under thumb/index. No folded-back fingers or backward thumb observed in these controls. Colour view shows a connected nonkinked wrist/cuff; reverse view exposes a continuously supported upperarm/elbow/forearm and hand outside the horse. Compared with367actual hand/chest merge and369confirmed62.32mmdeep penetration,370evaluated hand has no deep-inside samples at six poses and nearest surface50.20mmat333, zero ambiguity, closed horse mesh, actual cube controls passing. This is bounded vertex sampling, not a universal collision certificate. All140frame preservation checks pass: arm lengths5.47e-7, local hand9.54e-7, pose8.95e-7, frozen/pole/horse/reinprefix zero within original1e-5/exact bounds. One complete static333right rein-grasp target form retained; other finger poses are unqualified until441transfer. No full-speed performance,90degree left elbow, garments/face/whole leader/crowd/production acceptance inferred.'
(D/'STATIC_REVIEW.md').write_text('# Supported right rein-grasp source form370\n\n'+note+'\n')
ev={}
for key,binding in art.items():
 if key=='frame' or key.endswith(':frame'):ev[key]=dict(binding=binding,candidate_digest=dig,mode='image',observation='Actual370333image inspected under its opposing hand, contact or reverse support role; source form only.')
ev['target_patch']=dict(binding=art['support454:patch'],candidate_digest=dig,mode='technical',observation='Actual target derivative and frozen-source patch provenance; bound direct guard/skin files additionally in the review.')
sub=dict(criteria=['rein_grasp441'],feature='leader-grasp-anatomy',proof_kind='target_form',conditions=dict(scope='Only complete static333supported right rein-grasp on370derivative of improved367fist; no motion/whole-leader acceptance.',native=runs['support454']['artifacts']['native'],profile='Actual palm/dorsal/edge/colour/reverse333;140preservation guards and six evaluated clearance controls.',pending=['Existing441finger transfer and phase checks','Director313full-speed AV','Separate90degree spear elbow','Remaining leader finish']),contract_checks397=[dict(id='rein_grasp441',status='PASS',observation=note,cells=[dict(id='scoped',status='PASS',evidence=list(ev))])],evidence=ev)
v=dict(verdict='PASS',observation=note,comparison='Actual370opposing and supported contact versus physical grip/native rest,366thumb cavity and367penetration controls. Static form and preservation only; no animation inference.',open_defects=[],evidence={**run['artifacts'],'guard':dict(path=str(folder/'guard-receipt438.json'),sha256=pk.file_hash(R/folder/'guard-receipt438.json')),'skin':dict(path=str(folder/'hand433.json'),sha256=pk.file_hash(R/folder/'hand433.json'))},run_digest=pk.digest(run),proof_kinds397=['transport','target_form'],subproofs397=[sub],cycle_disposition=dict(category='causal_control_only',observation='Retained complete static source-form proof; future transfer and whole leader remain unqualified.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id'] in {'preservation','rein_grasp441'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,'reverse454',v);(D/'c370-reverse-review.json').write_text(json.dumps(v,indent=2)+'\n')
print('370static supported right source form retained; motion and remaining leader pending.')
