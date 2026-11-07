"""Conserve source obligations; remove redundant per-application binding copies."""
from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p,production_governance as g
R=Path.cwd();D=R/'results/grip519-moving-connection';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';bind=lambda x:dict(path=x,sha256=p.file_hash(R/x))
e=dict(scope='557planning transport only; no native reservation/output',actual_bytes=70123,cap=67584,cause='171GROUNDINGuses redundantly repeated bindings already present in mandatory source metadata.',repair='Remove only optional duplicated binding field from new application entries; preserve every ID/disposition/reason/implication and all actual source bindings.',artistic_progress=False)
(D/'TRANSPORT557.json').write_text(json.dumps(e,indent=2)+'\n')
C.replan(T,'GROUNDING','557mandatory sources retained but application metadata duplicates overflow67584cap. Regenerate lean uses without optional duplicate binding; no native candidate or art trial existed.','grip519-transport-replan558')
a=p.read_json(R,'results/grip519-moving-connection/c557/EXCEPTION557.json');a['assignment']['expiry']='End558same read-only owner diagnosis, no automatic renewal.';a['assignment']['evidence']['transport']=bind('results/grip519-moving-connection/TRANSPORT557.json');path='results/grip519-moving-connection/EXCEPTION558.json';(R/path).write_text(json.dumps(a,indent=2)+'\n');C.governance(T,'exception',dict(authority=bind(path),assignment=a['assignment']),'grip519-exact558')
print('Same task558; original source/history preserved; one planning-only slot consumed.')
