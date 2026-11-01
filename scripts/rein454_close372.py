"""Complete actual read-only clearance proof, without qualifying the grasp."""
from pathlib import Path
import json
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt,production_governance as gov
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/nihang454-native-resume/preview372';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);B=Bridge(C);runs=B.runs(s);r=runs['preview454_0'];assert r['status']=='FAILED' and 'NATIVE_SELECTED_STATE_DRIFT' in r.get('error','');bind=lambda p:dict(path=str(p.relative_to(R)),sha256=pk.file_hash(p));note='372read-only preview rejected by actual selected-state guard: batch requested252while qualified native is saved333. Worker completed and rendered16frames but these remain unqualified. No hand/horse pose correction failed or changed. Existing440/365alreadydocumented correct333selection; this is an avoidable application/preflight miss, not missing reference or artistic limit. Retain failed372and335.29secondsworker, no retry/reset/startup recovery.373ordinaryreplan selects333andincludes333in everybatch,2frameprobe first, then74critical rearing frames matching earlier accepted grip-review scope.'
(D/'CONTROL_FAILURE.md').write_text('#372preview selected-state failure\n\n'+note+'\n')
with C.connect() as con:retro=rt.snapshot(con,T)
obs=[dict(requirement=q['id'],status='PASS' if False else 'NOT_TESTED',observation=note) for q in s['brief']['requirements']];obs.append(dict(requirement='__worker__',status='FAIL',observation=note))
covered={x['requirement'] for x in obs}
for i,x in retro['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x and x['key'] not in covered:obs.append(dict(requirement=x['key'],status='NOT_TESTED',observation=note));covered.add(x['key'])
eid='native454-c372-technical-outcome';evidence={'failure':bind(D/'CONTROL_FAILURE.md'),'run':bind(D/'c372/preview454_0-run.json')};batch=[dict(id=eid,action='outcome',data=dict(role='technical',attempt='native454-c372-preview',observations=obs,evidence=evidence))];lookup={x['requirement']:x['status'] for x in obs}
for i,x in retro['interventions'].items():
 if x['plan']!=pk.digest(s['brief']) or 'result' in x:continue
 status=lookup.get(x['key'],'NOT_TESTED');batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=i,outcome_event=eid,result='ineffective' if status=='FAIL' else 'inconclusive',observation=note,evidence=evidence))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'TECHNICAL_FAILURE','native454-c372-preview-rejected')
print('372technical preview failure retained; original371native untouched. Ordinary373replan, no startup recovery/allowance reset.')
