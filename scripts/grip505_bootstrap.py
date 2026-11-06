"""Reviewed504closure -> same task; no native work or quality promotion."""
from pathlib import Path
import copy,json
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip505-surface';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 s=C.state(T);src=copy.deepcopy(s['direction']['context_sources']);kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));changes=[];allowed={'docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json','results/grip494-native/review/index.html'}
 for path,old in kt['inputs'].items():
  h=p.file_hash(R/path)
  if h!=old:assert path in allowed,('UNREVIEWED',path);changes.append(dict(path=path,before=old,after=h,reason='Reviewed504closure:534continuous wrist, lighter patch remains. Same Sol model; gallery exact bytes verified. No art/motion acceptance.'));kt['inputs'][path]=h
 for row in src:
  path=row['binding']['path'];h=p.file_hash(R/path)
  if h!=row['binding']['sha256']:assert path in allowed,('UNREVIEWED_SOURCE',path);row['binding']['sha256']=h
 kt['id']='grip505-bootstrap';kp='results/grip505-surface/bootstrap-knowledge.json';(R/kp).write_text(json.dumps(kt,indent=2)+'\n');packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];next(x for x in src if x['binding']['path']==s['direction']['knowledge_task'])['binding']=dict(path=kp,sha256=p.file_hash(R/kp));C.reground(T,src,kp,packet['packet_digest'],'Reviewed exact504closure/status/gallery; preserve534geometry and surface FAIL, original history/limits;505approves up to ten surface-only cycles, no motion/spend/calls.','grip505-reground504');(D/'SOURCE_RECONCILIATION.json').write_text(json.dumps(changes,indent=2)+'\n');print(C.state(T)['cycle'],C.state(T)['stage'],C.state(T)['max_corrections'])
