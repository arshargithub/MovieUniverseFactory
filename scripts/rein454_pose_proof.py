"""Actual364 phase poses; human continuous AV remains separate."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge,subproof_artifacts
R=Path.cwd();D=R/'results/nihang454-native-resume/transfer371';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==371;B=Bridge(C);runs=B.runs(s);run=runs['phase454'];art=subproof_artifacts(s,'phase454',run,runs);dig=pk.digest(dict(version=run['id'],artifacts=art));P='rein_transfer454'
for name,r in runs.items():
 assert r['status']=='RETURNED'
 if name!='phase454':B.qualified(r)
 assert not pk.read_json(R,r['artifacts']['scripts']['path']).get('known_source_defects')
note='Inspected actual371294/303/314/320/333/343/350/367colour hand/cuff/rein contact,303/320/333/350exposed edge and303/333/350reverse arm support, plus current intended425phase images. Grouped fingers remain inward with a whole opposed thumb and narrow soft-fist cavity; no backward curl, palm-side inversion, detached cuff or acute wrist kink observed in declared controls. The existing corrected370arm remains supported through plant/rise/crest/descent. Six evaluated closed-horse/three-ray hand samples have zero deep-inside vertices and no ambiguity; nearest333surface50.20mm. This bounded sampling does not certify triangle clearance at all frames. Actual441transfer checks incoming333form before bake and all140pose/frozen/pole/horse/prefix guards; maximum pose error5.052e-6, frozen/pole/horse/prefix zero. Close views expose angular bends in the existing short distal rein polyline; these are not a reversed grasp or a claimed cloth/rein-simulation finish. Intended-frame visibility reviewed separately. This retains current moving-grasp sampled pose form only, not fullspeed AV,90degree spear elbow, whole leader/crowd or release acceptance. Horse/rear/tail/camera/music and accepted left hand remain fixed.'
(D/'POSE_REVIEW.md').write_text('# Supported moving rein-grasp poses371\n\n'+note+'\n')
ev={}
for k,v in art.items():
 if k.startswith('frame_') or k in ['frame'] or (k.startswith(('moving_contact454:','moving_edge454:','moving_reverse454:')) and (':frame_' in k or k.endswith(':frame'))):ev[k]=dict(binding=v,candidate_digest=dig,mode='image',observation='Actual current phase/control frame inspected under its declared pose/contact/support role; static samples do not certify AV.')
ev['transfer_patch']=dict(binding=art['transfer454:patch'],candidate_digest=dig,mode='technical',observation='Actual qualified370parent consumed, incoming333form checked and140frame guards persisted; no direct AVinference.')
sub=dict(criteria=[P],feature='leader-grasp-anatomy',proof_kind='pose_form',conditions=dict(scope='Supported right rein-grasp sampled phase/contact poses only on actual371transfer. No90degree spear elbow, whole-leader or AVpass.',native=runs['transfer454']['artifacts']['native'],profile='Actual contact/edge/reverse plus intended phase frames and140preservation guards, six geometry controls.',pending=['Director313actual fullspeed review','90degree spear elbow','Remaining leader finish/crowd']),contract_checks397=[dict(id=P,status='PASS',observation=note,cells=[dict(id='scoped',status='PASS',evidence=list(ev))])],evidence=ev)
bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));folder=Path('.runtime/factory-native/leader454-c371-transfer-transfer454')
v=dict(verdict='PASS',observation=note,comparison='Actual370supported source form, physical/native grasp controls and original accepted action. Actual whole contact/arm and intended phase controls; no direct AV/whole leader pass.',open_defects=[],evidence={**run['artifacts'],'guard':bind(folder/'guard-receipt438.json'),'skin':bind(folder/'hand433.json')},run_digest=pk.digest(run),proof_kinds397=['transport','pose_form'],subproofs397=[sub],cycle_disposition=dict(category='causal_control_only',observation='Retain scoped moving-grasp pose proof; AV still pending, remaining leader untouched.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id'] in {'preservation',P} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,'phase454',v);(D/'c371-phase-review.json').write_text(json.dumps(v,indent=2)+'\n')
eid='rein454-c371-actual-pose-outcome';observations=[dict(requirement=q['id'],status='PASS' if q['id'] in {'preservation',P} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='PASS',observation=note)]
evidence={'phase':run['artifacts']['frames'],'contact':runs['moving_contact454']['artifacts']['frames'],'edge':runs['moving_edge454']['artifacts']['frames'],'arm':runs['moving_reverse454']['artifacts']['frames'],'review':bind('results/nihang454-native-resume/transfer371/POSE_REVIEW.md')}
with C.connect() as con:r=rt.snapshot(con,T)
covered={x['requirement'] for x in observations}
for item in r['interventions'].values():
 if item['plan']==pk.digest(s['brief']) and 'result' not in item and item['key'] not in covered:
  observations.append(dict(requirement=item['key'],status='NOT_TESTED',observation='No current whole-task/procedural outcome is inferred from the scoped pose proof.'));covered.add(item['key'])
batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='rein454-c371',observations=observations,evidence=evidence))];lookup={x['requirement']:x['status'] for x in observations}
for ident,item in r['interventions'].items():
 if item['plan']!=pk.digest(s['brief']) or 'result' in item:continue
 status=lookup.get(item['key'],'NOT_TESTED');batch.append(dict(id=eid+'-'+item['key'],action='evaluate',data=dict(key=item['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if status=='PASS' else 'ineffective' if status=='FAIL' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-batch')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS','rein454-c371-scoped-pose-complete')
print('371scoped moving-grasp pose retained; no full-speed/whole-leader acceptance.')
