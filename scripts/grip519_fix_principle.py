"""Correct a source-library identifier before native dispatch, preserving history."""
from pathlib import Path
import copy,json
from movie_factory import production_workflow as w,production_knowledge as p,qualification517 as q
R=Path.cwd();D=R/'results/grip519-moving-connection';C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';s=C.state(T);assert s['cycle']==558 and s['planning_step']=='CHALLENGING';b=copy.deepcopy(s['planning_artifacts']['STRATEGIZING']['brief']);bind=lambda x:dict(path=x,sha256=p.file_hash(R/x))
principle=next(x for x in q.context(R)['principles'] if x['id']=='evidence_owner');b['learning_transfer517']['principles']=[principle]
for row in b['learning_transfer517']['derivations']:row['principles']=['evidence_owner']
b=w.ep.seal_planner_response(b) if hasattr(w,'ep') else b
from movie_factory import expert_planning as ep
b=ep.seal_planner_response(b);folder=D/'c559';folder.mkdir(exist_ok=True);(folder/'brief.json').write_text(json.dumps(b,indent=2)+'\n')
C.revise(T,b,bind('results/grip519-moving-connection/DIRECTOR519.md'),'558source inspection plan used noncanonical learning ID actual_owner. Replace with actual bound catalog principle evidence_owner; semantic target/source/limits unchanged, no native attempt or art output existed.','grip519-principle559')
a=p.read_json(R,'results/grip519-moving-connection/EXCEPTION558.json');a['assignment']['expiry']='End559exact read-only ownership probe; no renewal.';path='results/grip519-moving-connection/EXCEPTION559.json';(R/path).write_text(json.dumps(a,indent=2)+'\n');C.governance(T,'exception',dict(authority=bind(path),assignment=a['assignment']),'grip519-exact559')
print('559same scope; catalog ID reconciled before native use.')
