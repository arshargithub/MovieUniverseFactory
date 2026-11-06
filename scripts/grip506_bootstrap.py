"""Reconcile the actual505closure into the same task; no native work/reset."""
import copy,json
from pathlib import Path
from movie_factory import production_workflow as w,production_knowledge as p
from movie_factory.hash_validation479 import scope
R=Path.cwd();D=R/'results/grip506-wrist-form';T='sikh335-supporting-appearance';C=w.Controller(R,'.runtime/factory-entry.sqlite3')
with scope():
 s=C.state(T);assert s['cycle']==542
 src=copy.deepcopy(s['direction']['context_sources']);kt=copy.deepcopy(p.read_json(R,s['direction']['knowledge_task']));allowed={'docs/planning/RELEASE_01_STATUS.json','docs/engineering-intelligence/events.json','results/grip494-native/review/index.html','docs/knowledge/CHARACTER_ASSET_LEARNINGS.md'};changes=[]
 for path,old in kt['inputs'].items():
  actual=p.file_hash(R/path)
  if actual!=old:assert path in allowed,('UNREVIEWED',path);changes.append(dict(path=path,before=old,after=actual,reason='Reviewed505closure:542removes hard shading band but is static/unaccepted. New Director concern is stretched/sinewy wrist shape. Source/rig/history preserved.'));kt['inputs'][path]=actual
 for row in src:
  path=row['binding']['path'];actual=p.file_hash(R/path)
  if actual!=row['binding']['sha256']:assert path in allowed,('UNREVIEWED_SOURCE',path);row['binding']['sha256']=actual
 kt['id']='grip506-bootstrap';kp='results/grip506-wrist-form/bootstrap-knowledge.json';(R/kp).write_text(json.dumps(kt,indent=2)+'\n');packet=p.task_packet(R,kt);assert packet['dispatch_ready'],packet['blockers'];next(x for x in src if x['binding']['path']==s['direction']['knowledge_task'])['binding']=dict(path=kp,sha256=p.file_hash(R/kp))
 C.reground(T,src,kp,packet['packet_digest'],'Actual505closure manually reconciled:542static surface retained, no art acceptance. Director506approves10diagnostic/correction slots for wrist readability, fist/contact frozen; no moving work/spend/calls. Preserve original counters and stopped methods.','grip506-reground505');(D/'SOURCE_RECONCILIATION.json').write_text(json.dumps(changes,indent=2)+'\n');print(C.state(T)['cycle'],C.state(T)['stage'])
