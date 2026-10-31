import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang441-rein';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==366;B=Bridge(C);runs=B.runs(s);run=runs['right_chain441']
note='FAIL complete right grasp: actual exposed edge333retains a conspicuous thumb-to-finger cavity from the spear-sized template; rein fist should close more softly under the thumb. Actual palmar/dorsal controls do establish inward MCPdirection compared with431negative. Coloured contact is horse-occluded; leader_contact camera actually shows the left spear chain, not the right supporting arm. These are evidence/planning gaps, not right-arm passes. Preserve366as a candidate/directional improvement but no target_form, temporal or whole-leader qualification. Next static correction changes complete thumb directions and adds explicit unobstructed rein/palm/opposite/edge and actual Rarm views; original375limits, frozen accepted spear/horse/tail/camera/music intact.'
(D/'REJECTION366.md').write_text('# Complete rein grasp366 rejected\n\n'+note+'\n')
v=dict(verdict='FAIL',observation=note,comparison='Actual333right edge/palm/dorsal versus physical grip and riding instruction; required unoccluded prop/Rchain evidence missing. Left-only generic camera is not right-arm proof.',open_defects=['Thumb aperture too open','Rein cavity and right supporting chain not visibly qualified'],evidence={**run['artifacts'],**{step+':frame':runs[step]['artifacts']['frame'] for step in ['right_contact441','right_palm441','right_dorsal441','right_edge441']}},run_digest=pk.digest(run),proof_kinds397=[],cycle_disposition=dict(category='art_rejected',observation=note),requirement_outcomes={q['id']:dict(status='FAIL',observation=note) for q in s['brief']['requirements']});B.record_review(T,'right_chain441',v);(D/'c366-final-review.json').write_text(json.dumps(v,indent=2)+'\n')
bind=lambda p:dict(path=str(Path(p).relative_to(R)),sha256=pk.file_hash(R/p));ev=dict(review=bind(D/'c366-final-review.json'),failure=bind(D/'REJECTION366.md'))
obs=[dict(requirement=q['id'],status='FAIL' if q['id']=='rein_grasp441' else 'PASS' if q['id']=='preservation' else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']];obs.append(dict(requirement='__worker__',status='PASS',observation='Six366jobs returned; wrong evidence framing and thumb form are not native startup failures.'))
with C.connect() as con:retro=rt.snapshot(con,T)
covered={x['requirement'] for x in obs}
for item in retro['interventions'].values():
 if item['plan']==pk.digest(s['brief']) and 'result' not in item and item['key'] not in covered:obs.append(dict(requirement=item['key'],status='NOT_TESTED',observation=note));covered.add(item['key'])
eid='rein441-c366-outcome';batch=[dict(id=eid,action='outcome',data=dict(role='production',attempt='rein441-c366',observations=obs,evidence=ev))];lookup={x['requirement']:x['status'] for x in obs}
for ident,item in retro['interventions'].items():
 if item['plan']!=pk.digest(s['brief']) or 'result' in item:continue
 status=lookup.get(item['key'],'NOT_TESTED');batch.append(dict(id=eid+'-'+item['key'],action='evaluate',data=dict(key=item['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if status=='PASS' else 'ineffective' if status=='FAIL' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-batch')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'FAIL','rein441-c366-closed')
print('366retained direction improvement; complete grasp rejected, no source-form proof.')
