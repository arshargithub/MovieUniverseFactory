"""Retain failed read-only type query, with no artistic result or free retry."""
from pathlib import Path
import json
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt,production_governance as gov
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang455-spear-arm';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==377;run=Bridge(C).runs(s)['inspect455'];assert run['status']=='FAILED';bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));note='377read-only source query failed before arm samples because the actual spear shaft is a Curve, not a Mesh. Report retains zero actor/horse/pole restoration errors at333; no pose/mesh/key was authored. This is a representation-assumption implementation error, not an artistic attempt, missing reference, startup failure or reason for escalation. Use type-agnostic object bounds and existing evaluated-geometry conventions;40focused tests pass after correction. Preserve failed run and original385ceiling; ordinary378repair, no reset/refund.'
(D/'FAILURE377.md').write_text('# Failed source query377\n\n'+note+'\n')
with C.connect() as con:r=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='NOT_TESTED',observation=note) for q in s['brief']['requirements']]+[dict(requirement='__worker__',status='FAIL',observation=note)];covered={x['requirement'] for x in obs}
for x in r['interventions'].values():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x and x['key'] not in covered:obs.append(dict(requirement=x['key'],status='NOT_TESTED',observation=note));covered.add(x['key'])
eid='spear455-c377-source-failure';evidence=dict(failure=bind(D/'FAILURE377.md'),run=bind(D/'c377/inspect455-run.json'),native_report=bind(R/'.runtime/factory-native/leader455-c377-arm-inspect455/spear455-inspect.json'));batch=[dict(id=eid,action='outcome',data=dict(role='technical',attempt='spear455-c377',observations=obs,evidence=evidence))];lookup={x['requirement']:x['status'] for x in obs}
for ident,x in r['interventions'].items():
 if x['plan']!=pk.digest(s['brief']) or 'result' in x:continue
 batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='ineffective' if lookup.get(x['key'])=='FAIL' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'TECHNICAL_FAILURE','spear455-c377-source-type-failed')
print('377technical failure preserved; no artistic result or startup recovery.')
