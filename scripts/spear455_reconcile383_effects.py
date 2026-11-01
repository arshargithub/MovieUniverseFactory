"""Reconcile actual old383unmeasured effects as NOT_TESTED, never success."""
import json
from pathlib import Path
from movie_factory import production_workflow as wf,production_knowledge as pk,retrospective as rt
R=Path.cwd();D=Path('results/nihang455-spear-arm');T='sikh335-supporting-appearance';C=wf.Controller(R,'.runtime/factory-entry.sqlite3');bind=lambda p:dict(path=str(p),sha256=pk.file_hash(R/p));old=pk.digest(pk.read_json(R,D/'c383-brief.json'))
with C.connect() as con:r=rt.snapshot(con,T)
trials={i:x for i,x in r['interventions'].items() if x['plan']==old and 'result' not in x};keys=sorted({x['key'] for x in trials.values()});assert keys
E=dict(native_failure=bind(D/'c383/profile425382-run.json'),tests=bind('.runtime/context-hygiene/runs/spear455-effect-reconciliation-tests/stdout.log'));eid='spear455-c383-unmeasured-effects-reconciliation';C.note_unmeasured_historical_scope(T,bind(D/'c383-brief.json'),'worker:leader455-c383-arm-profile425382',E,eid,keys=keys)
items=[]
for i,x in trials.items():items.append(dict(id=eid+'-'+x['key'],action='evaluate',data=dict(key=x['key'],evaluation=dict(admission_event=i,outcome_event=eid+':observation',result='inconclusive',observation='383workerpost-validationfailureprovidednoeffectivenessmeasurementforthisgate. HistoricalNOT_TESTEDonly; actualworkerfailure/positive381sourcepreserved. No trial reset or artisticpass.',evidence=E))))
C.retrospective_batch(T,items,eid+'-effects')
(D/'EFFECT_RECONCILIATION383.json').write_text(json.dumps(dict(scope='Actual383pendingeffects, no384nativejoborartistchange.',old_plan=old,keys=keys,outcome='All explicitlyNOT_TESTED/inconclusive; gatehistory retained and reopens for currentplanadmission.',evidence=E),indent=2)+'\n');print(keys)
