"""Finish read-only transport, withholding AV handoff for transition query."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume/preview373';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==373;B=Bridge(C);runs=B.runs(s);bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));review=pk.read_json(R,str(D.relative_to(R)/'FRAME_IMAGE_REVIEW454.json'));assert review['inspected_frames']==list(range(294,368))
source=pk.read_json(R,'.runtime/factory-native/leader454-c371-transfer-transfer454/snapshot.json')
note='373read-only clip transport complete: actual every294..367frame inspected, selected333snapshot unchanged and74nativeimages encoded at24fpswithout interpolation. Known318..321silhouette overlap remains a geometry question; no complete-contact/AVhandoff or new artist proof until narrow read-only query resolves it. Original371source/pose proof and old372failure preserved.'
for step,r in runs.items():
 assert r['status']=='RETURNED' and pk.read_json(R,r['artifacts']['snapshot']['path'])==source
 assert not pk.read_json(R,r['artifacts']['scripts']['path']).get('known_source_defects')
 if step in {'preview_source454r2','preview454r2_probe'}:B.qualified(r);continue
 v=dict(verdict='PASS',observation=note,comparison='Actual source333snapshots and every native preview image; technical transport only, actual transition-contact uncertainty explicitly withheld.',open_defects=[],evidence={**r['artifacts'],'inspection':bind(D/'FRAME_IMAGE_REVIEW454.json')},run_digest=pk.digest(r),proof_kinds397=['transport'],cycle_disposition=dict(category='causal_control_only',observation='Read-only evidence transport, no complete-contact or artist/AVqualification.'),requirement_outcomes={q['id']:dict(status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']});B.record_review(T,step,v);(D/(step+'-review.json')).write_text(json.dumps(v,indent=2)+'\n')
(D/'NATIVE_REVIEWED_RUNS.json').write_text(json.dumps(runs,indent=2)+'\n')
with C.connect() as con:retro=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='PASS',observation=note)];covered={x['requirement'] for x in obs}
for x in retro['interventions'].values():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x and x['key'] not in covered:obs.append(dict(requirement=x['key'],status='NOT_TESTED',observation=note));covered.add(x['key'])
eid='rein454-c373-transport-only-outcome';ev=dict(inspection=bind(D/'FRAME_IMAGE_REVIEW454.json'),encoding=bind(D/'encoding454.json'));batch=[dict(id=eid,action='outcome',data=dict(role='technical',attempt='rein454-c373-readonly',observations=obs,evidence=ev))];lookup={x['requirement']:x['status'] for x in obs}
for ident,x in retro['interventions'].items():
 if x['plan']!=pk.digest(s['brief']) or 'result' in x:continue
 batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if lookup.get(x['key'])=='PASS' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'UNKNOWN','rein454-c373-transport-finished')
print('373transport retained, no AVhandoff. Resolve318..321geometry in remaining ordinary374cycle before final review.')
