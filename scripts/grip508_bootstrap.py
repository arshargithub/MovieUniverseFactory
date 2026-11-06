"""Reconcile the actual505closure into the same task; no native work/reset."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip508-wrist-alignment';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 s=C.state(T);assert s['cycle']==550
 src=copy.deepcopy(s['direction']['context_sources']);kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));allowed={'docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json','results/grip494-native/review/index.html','docs/knowledge/CHARACTER_ASSET_LEARNINGS.md'};changes=[]
 for path,old in kt['inputs'].items():
  actual=p.file_hash(R/path)
  if actual!=old:assert path in allowed,('UNREVIEWED',path);changes.append(dict(path=path,before=old,after=actual,reason='Reviewed506closure:550local relief retained but507withdraws wrist-naturalness statement; alignment remains strained. Source/history preserved; exact508authorizes wrist/arm/shaft coupling.'));kt['inputs'][path]=actual
 for row in src:
  path=row['binding']['path'];actual=p.file_hash(R/path)
  if actual!=row['binding']['sha256']:assert path in allowed,('UNREVIEWED_SOURCE',path);row['binding']['sha256']=actual
 kt['id']='grip508-bootstrap';kp='results/grip508-wrist-alignment/bootstrap-knowledge.json';(R/kp).write_text(json.dumps(kt,indent=2)+'\n');packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];next(x for x in src if x['binding']['path']==s['direction']['knowledge_task'])['binding']=dict(path=kp,sha256=p.file_hash(R/kp))
 C.reground(T,src,kp,packet['packet_digest'],'Actual506closure and507rejection reconciled:550retains only subtle relief improvement; wrist alignment/naturalness not accepted.508approves10total551..560slots; pose allowed to change, enclosing fist/contact preserved. No moving/spend/calls; original history/stops retained.','grip508-reground505');(D/'SOURCE_RECONCILIATION.json').write_text(json.dumps(changes,indent=2)+'\n');print(C.state(T)['cycle'],C.state(T)['stage'])
