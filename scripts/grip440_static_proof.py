"""Actual362 multiview source-form proof; explicitly not temporal/actor acceptance."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk
from movie_factory.native_admission import Bridge,subproof_artifacts
R=Path.cwd();D=R/'results/nihang440-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==362
B=Bridge(C);runs=B.runs(s);run=runs['chain439'];art=subproof_artifacts(s,'chain439',run,runs);dig=pk.digest(dict(version=run['id'],artifacts=art))
for name,r in runs.items():
 assert r['status']=='RETURNED'
 if name!='chain439':B.qualified(r)
 assert not pk.read_json(R,r['artifacts']['scripts']['path']).get('known_source_defects')
folder=Path(runs['target439']['artifacts']['native']['path']).parent
g=pk.read_json(R,str(folder/'grasp439.json'));h=pk.read_json(R,str(folder/'hand433.json'));digits=next(x for x in h['spear_surface_controls'] if x['frame']==333)['digits']
assert not g['palm_surface']['inside_3mm'] and all(not x['vertices_inside_shaft_3mm'] for x in digits.values())
assert g['horse_exact'] and all(x['value']<=1e-5 for x in g['guard'].values())
note='Actual362contact/palm/dorsal/edge plus wider supported-arm context inspected. Grouped fingers curl inward from knuckles and retain distinct pads; whole thumb opposes the pole without355pointing claw or the old crushed thumb/finger silhouette. Edge exposes a connected C-shaped cavity, dorsal shows knuckle/back-hand continuity, actual colour view places the pole inside the cavity. Wider image shows cuff/wrist/forearm connection without an acute wrist kink. Compared against inspected physical hammer grip, native rest landmarks and rejected355. All five digit regions and palm have zero vertices deeper than unchanged3mmshaft bound: worst digit−1.87mm, palm−1.96mm, thumb+1.16mm. Pose error5.38e−6, frozen bones/pole zero, horse exact at333. This is one complete static spear-hand source-form proof only; not motion, final arm pose, opposite rein hand or whole-leader readiness. Director440ninety-degree elbow target is explicitly pending separate arm work. Existing head/garment/flag and source horse domains are not requalified.'
(D/'STATIC_REVIEW.md').write_text('# Static spear-grip source form362\n\n'+note+'\n')
ev={}
for key,binding in art.items():
 if key=='frame' or key.endswith(':frame'):ev[key]=dict(binding=binding,candidate_digest=dig,mode='image',observation='Actual362 image inspected under its declared geometric/contact/support role; combined evidence only at333.')
ev['target_patch']=dict(binding=art['target439:patch'],candidate_digest=dig,mode='technical',observation='Actual target derivative and frozen-source patch provenance; bound direct guard/skin files additionally in the review.')
sub=dict(criteria=['performance429'],feature='leader-grasp-anatomy',proof_kind='target_form',conditions=dict(scope='Only complete static333left spear-grasp with exact362parameters on original339; supported wrist/cuff, but Director440elbow-angle repair remains later. No temporal/right-hand/whole-leader acceptance.',native=runs['target439']['artifacts']['native'],profile='Actual colour contact, isolated palm/dorsal/edge, wider supported arm at333.',pending=['Motion transfer and actual phase checks','Separate90degree elbow target','Opposite rein grasp','Remaining leader finish','Director AV']),contract_checks397=[dict(id='performance429',status='PASS',observation=note,cells=[dict(id='scoped',status='PASS',evidence=list(ev))])],evidence=ev)
v=dict(verdict='PASS',observation=note,comparison='Actual complete362multiview anatomy/contact versus positive physical power-grip reference and355negative; separate calibrated contact/source guards. No inference of animation from static images.',open_defects=[],evidence={**run['artifacts'],'guard':dict(path=str(folder/'guard-receipt438.json'),sha256=pk.file_hash(R/folder/'guard-receipt438.json')),'skin':dict(path=str(folder/'hand433.json'),sha256=pk.file_hash(R/folder/'hand433.json'))},run_digest=pk.digest(run),proof_kinds397=['transport','target_form'],subproofs397=[sub],cycle_disposition=dict(category='causal_control_only',observation='Retained complete static source-form proof; future transfer and whole leader remain unqualified.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id'] in {'preservation','performance429'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,'chain439',v);(D/'c362-chain-review.json').write_text(json.dumps(v,indent=2)+'\n')
out=dict(observation=note,statuses={'preservation':'PASS','performance429':'PASS'},meta={'__worker__':'PASS','__requirements__':'NOT_TESTED','__allowance__':'NOT_TESTED'},evidence={k:x['binding'] for k,x in ev.items()})
(R/'results/nihang439-grasp/c362-judgment.json').write_text(json.dumps(out,indent=2)+'\n')
print('Static333 source-form proof retained. Motion/right hand/elbow/whole leader pending.')
