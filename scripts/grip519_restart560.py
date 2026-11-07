from pathlib import Path
import json
from movie_factory import production_workflow as w,production_knowledge as p
R=Path.cwd();C=w.Controller(R,'.runtime/factory-entry.sqlite3');T='sikh335-supporting-appearance';b=lambda x:dict(path=x,sha256=p.file_hash(R/x));s=C.state(T);assert s['cycle']==559
C.replan(T,'GROUNDING','559packet repeats each full knowledge obligation in its application sentence although full source text and per-requirement mappings remain mandatory. Deduplicate only this application sentence; preserve all source IDs/rules/mappings and original67584cap. No native job/candidate existed.','grip519-knowledge-dedupe560')
a=p.read_json(R,'results/grip519-moving-connection/EXCEPTION559.json');a['assignment']['expiry']='End560read-only source probe, no renewal.';path='results/grip519-moving-connection/EXCEPTION560.json';(R/path).write_text(json.dumps(a,indent=2)+'\n');C.governance(T,'exception',dict(authority=b(path),assignment=a['assignment']),'grip519-exact560')
d=R/'results/grip519-moving-connection/c560';d.mkdir(exist_ok=True);(d/'brief.json').write_text(json.dumps(s['planning_artifacts']['STRATEGIZING']['brief'],indent=2)+'\n')
