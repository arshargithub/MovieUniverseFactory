import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume/recovery1';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==367;B=Bridge(C);runs=B.runs(s);run=runs['right_chain441']
note='Complete367coupled grasp remains unqualified: actual palmar/dorsal/edge controls confirm grouped inward fingers and smaller thumb cavity with real reins. Actual colour and true right-arm views show the hand meeting the horse chest silhouette; ordinary occlusion versus penetration is not resolved. No aggregate target_form or motion pass. Retain the improved static hand shape; next is a narrow actual geometry clearance diagnostic before changing wrist/arm support. Original375ceiling, four existing367–370slots, accepted left spear/horse/tail/camera/audio and all prior failures preserved.'
(D/'REJECTION367.md').write_text('# Complete rein grasp366 rejected\n\n'+note+'\n')
v=dict(verdict='FAIL',observation=note,comparison='Actual333allfivecontrols versus366negative and physical grip; isolated closure improves, actual hand/horse clearance remains ambiguous.',open_defects=['Actual hand/horse clearance not resolved; integrated grasp cannot pass'],evidence={**run['artifacts'],**{step+':frame':runs[step]['artifacts']['frame'] for step in ['right_contact441','right_palm441','right_dorsal441','right_edge441']}},run_digest=pk.digest(run),proof_kinds397=[],cycle_disposition=dict(category='art_rejected',observation=note),requirement_outcomes={q['id']:dict(status='FAIL',observation=note) for q in s['brief']['requirements']});B.record_review(T,'right_chain441',v);(D/'c367-final-review.json').write_text(json.dumps(v,indent=2)+'\n')
bind=lambda p:dict(path=str(Path(p).relative_to(R)),sha256=pk.file_hash(R/p));ev=dict(review=bind(D/'c367-final-review.json'),failure=bind(D/'REJECTION367.md'))
obs=[dict(requirement=q['id'],status='FAIL' if q['id']=='rein_grasp441' else 'PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']];obs.append(dict(requirement='__worker__',status='PASS',observation='Six366jobs returned; wrong evidence framing and thumb form are not native startup failures.'))
with C.connect() as con:retro=rt.snapshot(con,T)
covered={x['requirement'] for x in obs}
for item in retro['interventions'].values():
 if item['plan']==pk.digest(s['brief']) and 'result' not in item and item['key'] not in covered:obs.append(dict(requirement=item['key'],status='NOT_TESTED',observation=note));covered.add(item['key'])
eid='rein441-c367-outcome';batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='rein441-c367',observations=obs,evidence=ev))];lookup={x['requirement']:x['status'] for x in obs}
for ident,item in retro['interventions'].items():
 if item['plan']!=pk.digest(s['brief']) or 'result' in item:continue
 status=lookup.get(item['key'],'NOT_TESTED');batch.append(dict(id=eid+'-'+item['key'],action='evaluate',data=dict(key=item['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if status=='PASS' else 'ineffective' if status=='FAIL' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-batch')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'FAIL','rein441-c367-closed')
print('367isolated grip improvement retained; integrated clearance not qualified. Continue diagnostic within remaining package.')
