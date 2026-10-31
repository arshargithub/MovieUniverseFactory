"""Actual364 phase poses; human continuous AV remains separate."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge,subproof_artifacts
R=Path.cwd();D=R/'results/nihang440-grip';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==364;B=Bridge(C);runs=B.runs(s);run=runs['phase440'];art=subproof_artifacts(s,'phase440',run,runs);dig=pk.digest(dict(version=run['id'],artifacts=art));P='grip_transfer440'
for name,r in runs.items():
 assert r['status']=='RETURNED'
 if name!='phase440':B.qualified(r)
 assert not pk.read_json(R,r['artifacts']['scripts']['path']).get('known_source_defects')
note='Inspected actual364303/333/350/367colour contact,303/333/350edge,303/333/350/367wider supported arm and294/303/314/320/333/343/350/367intended phase frames. Qualified362hand shape remains grouped inward around shaft with whole-thumb opposition and connected cuff/wrist through plant, lift/crest, descent and recovery. No new hand reversal, visible shaft breakthrough or unsupported wrist is observed. Source persistence now passes at333.363original-action transfer guards cover140frames252..391:6.74e−6maximum reconstruction error, frozen/pole zero, horse exact. Six sampled skin controls have no deeper-than3mmdigit penetration;333palm also within bound. These are actual sampled moving-grasp pose checks, not full-speed fluidity or whole leader acceptance. Head/garment/right rein and Director440ninety-degree elbow remain unqualified/deferred; elbow333/350/367currently119.62degrees,30386.66degrees. No inference that other hand or costume is fixed. Accepted horse/tail/camera/music remain unchanged.'
(D/'POSE_REVIEW.md').write_text('# Scoped moving spear-grip poses364\n\n'+note+'\n')
ev={}
for k,v in art.items():
 if k.startswith('frame_') or k in ['frame'] or (k.startswith(('contact440:','edge440:','chain440:')) and (':frame_' in k or k.endswith(':frame'))):ev[k]=dict(binding=v,candidate_digest=dig,mode='image',observation='Actual current phase/control frame inspected under its declared pose/contact/support role; static samples do not certify AV.')
ev['source_snapshot']=dict(binding=art['source440:snapshot'],candidate_digest=dig,mode='technical',observation='No-edit source snapshot equals retained363transfer at333; original transfer/source guards separately bound in review.')
sub=dict(criteria=[P],feature='leader-grasp-anatomy',proof_kind='pose_form',conditions=dict(scope='Left spear-grip sampled phase pose/contact only on actual363transfer, no elbow-angle/right-hand/whole-leader/AV pass.',native=runs['source440']['artifacts']['native'],profile='Current contact/edge/arm controls and eight intended frames;140native bone/pole/horse guards, six skin controls.',pending=['Actual full-speed grip playback','Elbow90degree requirement','Opposite rein hand','Remaining leader appearance/performance']),contract_checks397=[dict(id=P,status='PASS',observation=note,cells=[dict(id='scoped',status='PASS',evidence=list(ev))])],evidence=ev)
bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));folder=Path('.runtime/factory-native/leader429-c363-transfer440')
v=dict(verdict='PASS',observation=note,comparison='Actual362positive whole-hand source form, physical power-grip anatomy and original339phase roles. Full-region contact and supporting arm inspected; no full leader pass.',open_defects=[],evidence={**run['artifacts'],'guard':bind(folder/'guard-receipt438.json'),'form_guard':bind(folder/'grasp440-form-guard.json'),'skin':bind(folder/'hand433.json')},run_digest=pk.digest(run),proof_kinds397=['transport','pose_form'],subproofs397=[sub],cycle_disposition=dict(category='causal_control_only',observation='Retain scoped moving-grasp pose proof; AV still pending, remaining leader untouched.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id'] in {'preservation',P} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']})
B.record_review(T,'phase440',v);(D/'c364-phase-review.json').write_text(json.dumps(v,indent=2)+'\n')
eid='grip440-c364-actual-pose-outcome';observations=[dict(requirement=q['id'],status='PASS' if q['id'] in {'preservation',P} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='PASS',observation=note)]
evidence={'phase':run['artifacts']['frames'],'contact':runs['contact440']['artifacts']['frames'],'edge':runs['edge440']['artifacts']['frames'],'arm':runs['chain440']['artifacts']['frames'],'review':bind('results/nihang440-grip/POSE_REVIEW.md')}
with C.connect() as con:r=rt.snapshot(con,T)
covered={x['requirement'] for x in observations}
for item in r['interventions'].values():
 if item['plan']==pk.digest(s['brief']) and 'result' not in item and item['key'] not in covered:
  observations.append(dict(requirement=item['key'],status='NOT_TESTED',observation='No current whole-task/procedural outcome is inferred from the scoped pose proof.'));covered.add(item['key'])
batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='grip440-c364',observations=observations,evidence=evidence))];lookup={x['requirement']:x['status'] for x in observations}
for ident,item in r['interventions'].items():
 if item['plan']!=pk.digest(s['brief']) or 'result' in item:continue
 status=lookup.get(item['key'],'NOT_TESTED');batch.append(dict(id=eid+'-'+item['key'],action='evaluate',data=dict(key=item['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if status=='PASS' else 'ineffective' if status=='FAIL' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-batch')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS','grip440-c364-scoped-pose-complete')
print('364scoped moving-grasp pose retained; no full-speed/whole-leader acceptance.')
