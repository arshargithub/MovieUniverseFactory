"""Record externally inspected static343whole-arm source form only."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge,subproof_artifacts
R=Path.cwd();D=R/'results/nihang455-spear-arm';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==380;B=Bridge(C);runs=B.runs(s);run=runs['pose455'];art=subproof_artifacts(s,'pose455',run,runs);dig=pk.digest(dict(version=run['id'],artifacts=art));bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));inspection=json.loads((D/'POSE_ASSESSMENT380.json').read_text());assert inspection['status']=='PASS_SCOPED_POSES' and not inspection['open_blocking_visible_defects'];note=inspection['observation']
for x in inspection['evidence']:assert pk.file_hash(R/x['path'])==x['sha256']
for name,r in runs.items():
 assert r['status']=='RETURNED'
 if name!='pose455':B.qualified(r)
 assert not pk.read_json(R,r['artifacts']['scripts']['path']).get('known_source_defects')
E={k:dict(binding=v,candidate_digest=dig,mode='image',observation='Actual connected-arm direct/reverse/intended phase poses inspected. No directAVorflag-cache qualification.') for k,v in art.items() if k.startswith('frame_') or k=='frame' or (k.startswith(('leftphase455:','reversephase455:')) and (':frame_' in k or k.endswith(':frame')))}
E['target_patch']=dict(binding=art['transfer455:patch'],candidate_digest=dig,mode='technical',observation='Actual same-station140frame transfer guards and exact343source-form preservation; no AV.')
sub=dict(criteria=['leader'],feature='leader-grasp-anatomy',proof_kind='pose_form',conditions=dict(scope='Same constant-station left arm through sampled plant/rear/descent/recovery,140source/poseguards; no cloth-cache, wholeleader or directAVpass.',native=runs['transfer455']['artifacts']['native'],profile='Actual252..391phase controls and140source preservation frames.',pending=['Flag cache refresh','Director313fullspeedAV']),contract_checks397=[dict(id='leader',status='PASS',observation=note,cells=[dict(id='scoped',status='PASS',evidence=list(E))])],evidence=E)
v=dict(verdict='PASS',observation=note,comparison=inspection['comparison'],open_defects=[],evidence={**run['artifacts'],'inspection':bind(D/'POSE_ASSESSMENT380.json')},run_digest=pk.digest(run),proof_kinds397=['transport','pose_form'],subproofs397=[sub],cycle_disposition=dict(category='causal_control_only',observation='Scoped connected phase pose proof; current flag cache still unqualified and AVpending.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id'] in {'preservation','leader'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']});B.record_review(T,'pose455',v);(D/'c380-pose-review.json').write_text(json.dumps(v,indent=2)+'\n')
with C.connect() as con:r=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='PASS' if q['id'] in {'preservation','leader'} else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='PASS',observation=note)];covered={x['requirement'] for x in obs}
for x in r['interventions'].values():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x and x['key'] not in covered:obs.append(dict(requirement=x['key'],status='NOT_TESTED',observation=note));covered.add(x['key'])
eid='spear455-c380-pose-outcome';ev=dict(inspection=bind(D/'POSE_ASSESSMENT380.json'),review=bind(D/'c380-pose-review.json'));batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='spear455-c380',observations=obs,evidence=ev))];lookup={x['requirement']:x['status'] for x in obs}
for ident,x in r['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x:batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if lookup.get(x['key'])=='PASS' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'PASS','spear455-c380-scoped-pose-complete')
print('380scoped arm pose recorded; flag/DirectorAVremain separate.')
