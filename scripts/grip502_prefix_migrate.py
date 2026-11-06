"""Reviewed lossless transport repair under502. No authority/quality/counter reset."""
from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p,retrospective as r
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip502-fist';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';b=lambda path:dict(path=path,sha256=p.file_hash(R/path));decision='results/grip502-fist/PREFIX_REPAIR.json'
x=dict(decision='reviewed_lossless_retrospective_transport_repair',human_source=b('results/grip502-fist/DIRECTOR502.md'),scope='Technical blocked-packet repair during authorized grip continuation, not new governance policy. Same60000byte cap. Every ordered trigger, gate digest/status, history and allowance retained. No art qualification or spending.',implementation=b('src/movie_factory/retro_trigger_codec502.py'),integration=b('src/movie_factory/retrospective.py'),tests=b('.runtime/context-hygiene/runs/grip502-prefix-regression2/stdout.log'));(R/decision).write_text(json.dumps(x,indent=2)+'\n')
with scope():
 s=C.state(T)
 with C.connect() as con:before=r.snapshot(con,T)
 (D/'retro-before-prefix-migration.json').write_text(json.dumps(before,sort_keys=True)+'\n')
 C.migrate_retrospective(T,b(decision),dict(evidence=dict(authority=x['human_source'],repair=b(decision),tests=x['tests']),coverage='Encoding/decoder only. No review rule, finding, scoped method stop, task identity or numerical limit changed; protected masters and original task maintained.',unknowns='No artistic/AV review qualification or total-token saving follows from packet compression.',state_digest=p.digest(s)),'grip502-prefix-migration')
 with C.connect() as con:
  state=C.state(T);after=r.snapshot(con,T);packet=r.packet(con,state)
 for key,gate in before['gates'].items():
  if key!='__migration__':assert gate==after['gates'][key],key
 decoded=r.expand_packet_gates(packet)
 for key,gate in after['gates'].items():assert decoded[key]==(dict(status='CLOSED',evaluation=gate['evaluation']) if gate['status']=='CLOSED' else gate),key
 assert before['proofs']==after['proofs'] and before['interventions']==after['interventions']
 y=dict(status='PASS',encoding=packet.get('trigger_encoding386'),packet_bytes=len(json.dumps(packet)),cap=60000,all_gate_digests_and_order_verified=True,all_interventions_preserved=True,cycle=state['cycle'],max_corrections=state['max_corrections'],scope='Exact actual retained history roundtrip; no art, runtime-token or model performance claim.')
 (D/'PREFIX_VERIFIED.json').write_text(json.dumps(y,indent=2)+'\n');print(y)
