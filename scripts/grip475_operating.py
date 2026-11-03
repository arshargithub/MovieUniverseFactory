"""Import exact native lease observations, explicitly retain gaps/unknown effort."""
import json,datetime
from pathlib import Path
from movie_factory.production_workflow import Controller
from movie_factory.experiment_ledger import Ledger
R=Path.cwd();D=R/'results/grip475-enclosing';C=Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance'
with C.connect() as con:rows=[dict(x) for x in con.execute("SELECT utc,event_id,action FROM events WHERE task=? AND action IN ('job:acquire','job:release') AND event_id LIKE '%grip475%' ORDER BY seq",(T,))]
process=[]
for p in sorted((R/'.runtime/factory-native').glob('grip475-c4*/runner-status.json')):
 if not 420<=int(p.parent.name.split('-c')[1].split('-')[0])<=423:continue
 q=json.loads(p.read_text());process.append(dict(path=str(p.relative_to(R)),elapsed_seconds=q.get('elapsed'),ok=q.get('ok'),exit_code=q.get('exit_code')))
now=datetime.datetime.now(datetime.timezone.utc).isoformat();summary=dict(phase='475grant closure',cycles420through424=5,native_jobs=len(process),native_process_seconds_sum=sum(x['elapsed_seconds'] for x in process if isinstance(x['elapsed_seconds'],(int,float))),process=process,lease_events=rows,coverage='PARTIAL: native runner process durations and canonical lease boundaries only. Total assistant/reasoning/administration effort, render-only duration, tokens and excluded Director idle UNKNOWN. No inferred work interval bridges gaps; planning424ran no native worker.',no_new_provider_calls_observed=True)
(D/'OPERATING.json').write_text(json.dumps(summary,indent=2)+'\n');L=Ledger(R/'.runtime/experiment-ops.sqlite3');base=dict(experiment_id='NIHANG-475',episode_id='closure475',utc=now,phase='closure',task_id=T,evidence_ref='results/grip475-enclosing/OPERATING.json')
for id,typ,fields in [('start','start',dict(reason='Retrospective bookkeeping episode only; not claimed start of production work')),('observed','proxy_observed',dict(name='charged_cycles',count=5,observations=summary)),('close','close',dict(disposition='YELLOW',reason='Static contact retained; moving test blocked pre-native. Five charged slots exhausted; no production approval.'))]:L.append(dict(base,event_id='nihang475-'+id,event_type=typ,**fields))
(D/'OPERATING_LEDGER_EXPORT.json').write_text(json.dumps([e for e in L.events() if e['experiment_id']=='NIHANG-475'],indent=2)+'\n');print('Observed',len(process),'native processes;',len(rows),'lease events; total effort UNKNOWN')
