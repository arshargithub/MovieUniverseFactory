"""Close the intent-omission failure; retained static improvements are not a pass."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,production_governance as gov,retrospective as rt
from movie_factory.native_admission import Bridge
R=Path.cwd();D=R/'results/workflow463-outcome-review';T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');s=C.state(T);assert s['cycle']==398;B=Bridge(C);runs=B.runs(s);assert set(runs)=={'author463','viewL','viewLB'} and all(x['status']=='RETURNED' for x in runs.values())
for run in runs.values():B.qualified(run)
with C.connect() as con:r=rt.snapshot(con,T)
ev={k:dict(path=str((D/p).relative_to(R)),sha256=pk.file_hash(D/p)) for k,p in [('diagnosis','ANTICIPATION_GAP398.md'),('reference','reference-early-arm.jpg'),('targets','c398/viewL-sheet.jpg'),('reverse','c398/viewLB-sheet.jpg')]};note='398improves later lift/settle targets but misses reference441→456raised-to-low downstroke. Full-intent calibration rejects the incomplete whole-command plan before transfer. Two remainingchainviews andfilm not launched; no poseartproof or Directorpass.';status={q['id']:('FAIL' if q['id']=='leader' else 'PASS' if q['id'] in {'preservation','ownership455'} else 'NOT_TESTED') for q in s['brief']['requirements']};status.update(__worker__='PASS',__requirements__='FAIL',__allowance__='PASS',bridge='PASS',reuse='PASS')
for x in r['interventions'].values():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x:status.setdefault(x['key'],'NOT_TESTED')
obs=[dict(requirement=k,status=v,observation=note) for k,v in status.items()];eid='arms463-c398-rejected-command-plan';batch=[dict(id=eid,action='outcome',data=dict(role='diagnostic',attempt=eid,observations=obs,evidence=ev))]
for ident,x in r['interventions'].items():
 if x['plan']==pk.digest(s['brief']) and 'result' not in x:batch.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=ident,outcome_event=eid,result='effective' if status[x['key']]=='PASS' else 'ineffective' if status[x['key']]=='FAIL' else 'inconclusive',observation=note,evidence=ev))))
C.retrospective_batch(T,batch,eid+'-effects')
with C.transaction() as con:gov.finish_cycle(con,C._state(con,T),'FAIL',eid+'-complete')
(D/'c398/REJECTED.json').write_text(json.dumps(dict(status='FAIL_ORIGINAL_INTENT',observation=note,evidence=ev,qualified_new_art=False,retained='20actualleft/direct/reverse images and improved hoist target;396/397narrow proofs remain.'),indent=2)+'\n');print('398rejected/charged, allworkers released, no new art qualification')
